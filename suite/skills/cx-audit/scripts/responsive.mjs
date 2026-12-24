#!/usr/bin/env node
/**
 * cx-audit / responsive.mjs — measured responsive check per route × width (from manupriv cx-responsive-design-review).
 *
 * Usage:
 *   node responsive.mjs <outDir> <url> [<url> …] [--widths 375,768,1280,1920] [--height 900] [--brief brief.json | --locale tr-TR]
 *
 * Writes:
 *   <outDir>/responsive.json   per url × width: scrollWidth, overflowPx, overflowing elements, small targets, verdict
 *   <outDir>/RESPONSIVE.md     route × width matrix (paste into CX_AUDIT.md)
 *   <outDir>/<slug>-<w>.png    full-page capture at each width
 *
 * Measured defects only: horizontal overflow (document wider than the viewport), elements whose box runs past
 * the right edge, and tap targets under 24×24 CSS px (WCAG 2.2 SC 2.5.8). Hierarchy, cropping and wrapping are
 * still judged by eye from the captures. Test widths are not device coverage.
 */
import { isMain } from '../../../scripts/lib/is-main.mjs';
import { writeFileSync, mkdirSync } from 'node:fs';
import { join, dirname, resolve } from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { localeOptions } from '../../../scripts/lib/locale.mjs';

export const DEFAULT_WIDTHS = [375, 768, 1280, 1920];
export const MIN_TARGET = 24;

/** Runs in the page. Returns raw measurements; keep it self-contained. */
export function measure(minTarget = 24) {
  const vw = document.documentElement.clientWidth;
  const sw = Math.max(document.documentElement.scrollWidth, document.body ? document.body.scrollWidth : 0);
  const path = (el) => {
    const parts = [];
    for (let e = el; e && e.nodeType === 1 && parts.length < 4; e = e.parentElement) {
      let s = e.tagName.toLowerCase();
      if (e.id) { parts.unshift(`${s}#${e.id}`); break; }
      if (e.classList.length) s += '.' + [...e.classList].slice(0, 2).join('.');
      parts.unshift(s);
    }
    return parts.join(' > ');
  };
  const over = [];
  for (const el of document.querySelectorAll('body *')) {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || cs.position === 'fixed') continue;
    const r = el.getBoundingClientRect();
    if (r.width && r.right > vw + 1) over.push({ el: path(el), right: Math.round(r.right), width: Math.round(r.width) });
  }
  // keep the outermost offenders: drop elements whose ancestor is already listed
  const top = over.filter(o => !over.some(p => p !== o && o.el.startsWith(p.el + ' > ')));
  const small = [];
  for (const el of document.querySelectorAll('a[href], button, input:not([type=hidden]), select, textarea, [role=button], [tabindex]:not([tabindex="-1"])')) {
    const r = el.getBoundingClientRect();
    if (!r.width || !r.height) continue;
    const inline = el.tagName === 'A' && getComputedStyle(el).display === 'inline' && el.closest('p, li');
    if (!inline && (r.width < minTarget || r.height < minTarget)) small.push({ el: path(el), w: Math.round(r.width), h: Math.round(r.height) });
  }
  return { viewportWidth: vw, scrollWidth: sw, overflowing: top.slice(0, 10), smallTargets: small.slice(0, 15), smallTargetCount: small.length };
}

/** Pure: turn raw measurements into a verdict. */
export function judge(m) {
  const overflowPx = Math.max(0, m.scrollWidth - m.viewportWidth);
  const issues = [];
  if (overflowPx > 0) issues.push(`horizontal overflow ${overflowPx}px (scrollWidth ${m.scrollWidth} at ${m.viewportWidth})` + (m.overflowing[0] ? `; widest offender ${m.overflowing[0].el}` : ''));
  if (m.smallTargetCount) issues.push(`${m.smallTargetCount} tap target(s) under ${MIN_TARGET}×${MIN_TARGET}px`);
  return { overflowPx, status: overflowPx > 0 ? 'FAIL' : m.smallTargetCount ? 'WARN' : 'PASS', issues };
}

export function matrix(rows) {
  const out = ['| Route | Width | scrollWidth | Overflow | Small targets | Status | Capture |', '|---|---:|---:|---:|---:|---|---|'];
  for (const r of rows) out.push(`| ${r.url} | ${r.width} | ${r.scrollWidth} | ${r.overflowPx}px | ${r.smallTargetCount} | ${r.status} | ${r.capture} |`);
  return out.join('\n');
}

const slug = (u) => u.replace(/^https?:\/\//, '').replace(/[^\w]+/g, '-').replace(/^-|-$/g, '').slice(0, 60) || 'page';

async function main(argv) {
  const flag = (n, d = null) => (argv.includes('--' + n) ? argv[argv.indexOf('--' + n) + 1] : d);
  const out = resolve(argv[0] || 'responsive');
  const urls = argv.slice(1).filter(a => /^(https?|file):\/\//.test(a));
  if (!urls.length) { console.error('Usage: node responsive.mjs <outDir> <url…> [--widths 375,768,1280,1920]'); return 1; }
  const widths = String(flag('widths', DEFAULT_WIDTHS.join(','))).split(',').map(Number).filter(Boolean);
  const height = Number(flag('height', 900));
  const here = dirname(fileURLToPath(import.meta.url));
  const req = [join(here, '../../../package.json'), join(process.cwd(), 'package.json')].map(p => createRequire(p));
  let pw = null; for (const r of req) { try { pw = r('playwright'); break; } catch {} }
  if (!pw) { console.error('Needs playwright: run <plugin>/scripts/setup.sh'); return 1; }
  mkdirSync(out, { recursive: true });
  const browser = await pw.chromium.launch();
  const rows = [];
  try {
    for (const url of urls) for (const width of widths) {
      const ctx = await browser.newContext({ viewport: { width, height }, deviceScaleFactor: 1, ...localeOptions({ locale: flag('locale'), brief: flag('brief'), fallback: 'tr-TR' }), isMobile: width < 600, hasTouch: width < 600 });
      const page = await ctx.newPage();
      await page.goto(url, { waitUntil: 'networkidle', timeout: 45000 }).catch(() => page.waitForLoadState('load'));
      await page.evaluate(() => document.fonts && document.fonts.ready);
      const m = await page.evaluate(measure, MIN_TARGET);
      const capture = `${slug(url)}-${width}.png`;
      await page.screenshot({ path: join(out, capture), fullPage: true });
      rows.push({ url, width, ...m, ...judge(m), capture });
      await ctx.close();
    }
  } finally { await browser.close(); }
  const meta = { browser: `chromium ${browser.version?.() ?? ''}`.trim(), deviceScaleFactor: 1, height, date: new Date().toISOString() };
  writeFileSync(join(out, 'responsive.json'), JSON.stringify({ meta, rows }, null, 2));
  writeFileSync(join(out, 'RESPONSIVE.md'), `# Responsive check\n\nWidths ${widths.join(', ')} CSS px, DPR 1, height ${height}. Measured defects only; judge hierarchy and crops from the captures.\n\n${matrix(rows)}\n\n${rows.filter(r => r.issues.length).map(r => `- ${r.url} @ ${r.width}: ${r.issues.join('; ')}`).join('\n') || '- No measured defects.'}\n`);
  for (const r of rows) console.log(`${r.status.padEnd(4)} ${r.width}\t${r.url}\t${r.issues.join('; ')}`);
  return rows.some(r => r.status === 'FAIL') ? 2 : 0;
}

const invoked = isMain(import.meta.url);
if (invoked) process.exit(await main(process.argv.slice(2)));
