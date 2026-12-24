#!/usr/bin/env node
/**
 * cx-audit / a11y-scan.mjs — automated WCAG 2.2 A/AA scan with axe-core, desktop + mobile.
 *
 * Usage:
 *   node a11y-scan.mjs <outDir> <url> [<url> …] [--urls-from inventory.json --max 12] [--keyboard] [--dom] [--brief brief.json | --locale tr-TR]
 *
 * Writes:
 *   <outDir>/a11y.json       per page × viewport: violations (id, impact, wcag tags, nodes, help URL)
 *   <outDir>/A11Y.md         summary table by rule and impact, ready to paste into CX_AUDIT.md §4
 *   <outDir>/focus/*.png     with --keyboard: screenshots after 1, 5, 10 Tab presses (focus visibility evidence)
 *   with --dom each result carries a structural signature (depth:tag[role]) so a11y-retest.mjs can measure
 *   how much a repair changed the DOM
 *
 * Automated checks find roughly a third of WCAG issues. The agent still does the manual pass
 * (keyboard, reflow, target size, meaning of alt text). Never present this as a certification.
 */
import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { join, dirname, resolve } from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { domTokensInPage } from './lib/retest.mjs';
import { localeOptions } from '../../../scripts/lib/locale.mjs';

const here = dirname(fileURLToPath(import.meta.url));
const argv = process.argv.slice(2);
const flag = (n, d = null) => (argv.includes('--' + n) ? argv[argv.indexOf('--' + n) + 1] : d);
const out = resolve(argv[0] || 'a11y');
let urls = argv.slice(1).filter((a, i, arr) => /^https?:\/\//.test(a) && !['--urls-from', '--max'].includes(arr[i - 1]));
if (flag('urls-from')) {
  const inv = JSON.parse(readFileSync(flag('urls-from'), 'utf-8'));
  const rows = (Array.isArray(inv) ? inv : inv.pages || []).filter(r => !r.status || r.status === 200);
  // one URL per template/section so the sample covers page types, not just the homepage
  const seen = new Set(); const pick = [];
  for (const r of rows) { const k = r.template || r.section || r.url; if (!seen.has(k)) { seen.add(k); pick.push(r.url); } }
  urls = [...new Set([...urls, ...pick])];
}
urls = urls.slice(0, Number(flag('max', 12)));
if (!urls.length) { console.error('Usage: node a11y-scan.mjs <outDir> <url…> [--urls-from inventory.json]'); process.exit(1); }

const req = [join(here, '../../../package.json'), join(process.cwd(), 'package.json')].map(p => createRequire(p));
const load = (m) => { for (const r of req) { try { return { mod: r(m), path: r.resolve(m) }; } catch {} } return null; };
const pw = load('playwright'); const axe = load('axe-core');
if (!pw || !axe) { console.error('Needs playwright and axe-core: run <plugin>/scripts/setup.sh'); process.exit(1); }
const axeSrc = readFileSync(join(dirname(axe.path), 'axe.min.js'), 'utf-8');

mkdirSync(out, { recursive: true });
const browser = await pw.mod.chromium.launch();
const viewports = [{ name: 'desktop', width: 1440, height: 900 }, { name: 'mobile', width: 390, height: 844, isMobile: true, deviceScaleFactor: 2 }];
const results = [];
for (const url of urls) for (const vp of viewports) {
  const ctx = await browser.newContext({ viewport: { width: vp.width, height: vp.height }, isMobile: !!vp.isMobile, deviceScaleFactor: vp.deviceScaleFactor || 1, ...localeOptions({ locale: flag('locale'), brief: flag('brief'), fallback: 'tr-TR' }) });
  const page = await ctx.newPage();
  const rec = { url, viewport: vp.name, violations: [], incomplete: 0, passes: 0 };
  try {
    await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 });
    await page.waitForTimeout(2500);
    await page.addScriptTag({ content: axeSrc });
    const r = await page.evaluate(async () => await window.axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] }, resultTypes: ['violations', 'incomplete'] }));
    rec.violations = r.violations.map(v => ({ id: v.id, impact: v.impact, help: v.help, helpUrl: v.helpUrl, wcag: v.tags.filter(t => /^wcag\d/.test(t)), nodes: v.nodes.length, targets: v.nodes.slice(0, 50).map(n => n.target.join(' ')), sample: v.nodes.slice(0, 3).map(n => ({ target: n.target.join(' '), html: n.html.slice(0, 160), summary: (n.failureSummary || '').slice(0, 200) })) }));
    rec.incomplete = r.incomplete.length; rec.passes = r.passes?.length || 0;
    if (argv.includes('--dom')) rec.dom = await page.evaluate(domTokensInPage);
    if (argv.includes('--keyboard') && vp.name === 'desktop') {
      mkdirSync(join(out, 'focus'), { recursive: true });
      const slug = new URL(url).pathname.replace(/[^a-z0-9]+/gi, '-').replace(/^-|-$/g, '') || 'home';
      let n = 0;
      for (const stop of [1, 5, 10]) {
        while (n < stop) { await page.keyboard.press('Tab'); n++; }
        const info = await page.evaluate(() => { const a = document.activeElement; if (!a || a === document.body) return null; const cs = getComputedStyle(a); return { tag: a.tagName, text: (a.innerText || a.getAttribute('aria-label') || '').trim().slice(0, 40), outline: cs.outlineStyle + ' ' + cs.outlineWidth, boxShadow: cs.boxShadow !== 'none' }; });
        await page.screenshot({ path: join(out, 'focus', `${slug}-tab${stop}.png`) });
        (rec.focus ||= []).push({ tab: stop, ...info, visibleIndicator: info ? (info.outline !== 'none 0px' || info.boxShadow) : false });
      }
    }
  } catch (e) { rec.error = String(e.message || e).slice(0, 200); }
  results.push(rec); await ctx.close();
  console.log(`[a11y] ${vp.name.padEnd(7)} ${url} → ${rec.error ? 'ERROR ' + rec.error : rec.violations.length + ' rule violations'}`);
}
await browser.close();

writeFileSync(join(out, 'a11y.json'), JSON.stringify({ at: new Date().toISOString(), engine: 'axe-core', urls, results }, null, 2));
const byRule = {};
for (const r of results) for (const v of r.violations) { const k = v.id; byRule[k] ||= { ...v, pages: new Set(), nodesTotal: 0 }; byRule[k].pages.add(`${r.viewport}:${r.url}`); byRule[k].nodesTotal += v.nodes; }
const order = { critical: 0, serious: 1, moderate: 2, minor: 3 };
const rows = Object.values(byRule).sort((a, b) => (order[a.impact] ?? 9) - (order[b.impact] ?? 9) || b.nodesTotal - a.nodesTotal);
const md = `# Automated accessibility scan (axe-core)

Scanned ${urls.length} URL(s) × desktop/mobile on ${new Date().toISOString().slice(0, 10)}. Automated rules catch only part of WCAG;
combine with the manual pass in cx-audit/references/audit-checklist.md.

| Rule | Impact | WCAG | Pages | Elements | What to fix |
|---|---|---|---|---|---|
${rows.map(r => `| [${r.id}](${r.helpUrl}) | ${r.impact} | ${r.wcag.join(', ') || 'best practice'} | ${r.pages.size} | ${r.nodesTotal} | ${r.help} |`).join('\n') || '| none | | | | | |'}

${results.some(r => r.focus) ? `## Keyboard focus sample\n\n| Page | Tab | Element | Visible indicator |\n|---|---|---|---|\n${results.filter(r => r.focus).flatMap(r => r.focus.map(f => `| ${r.url} | ${f.tab} | ${f.tag || '—'} ${f.text || ''} | ${f.visibleIndicator ? 'yes' : '**no**'} |`)).join('\n')}\n` : ''}
Errors: ${results.filter(r => r.error).length}
`;
writeFileSync(join(out, 'A11Y.md'), md);
console.log(`[a11y] ${rows.length} distinct rules violated → ${join(out, 'A11Y.md')}`);
