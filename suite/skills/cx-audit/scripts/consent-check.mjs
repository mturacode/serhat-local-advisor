#!/usr/bin/env node
/**
 * cx-audit / consent-check.mjs — measured cookie-panel check against the KVKK cookie guide (R4).
 *
 * Usage:
 *   node consent-check.mjs <outDir> <url> [--banner <css>] [--width 1280] [--offline]
 *                          [--write <03-audit/findings.json> --journey "<journey>"] [--brief brief.json | --locale tr-TR]
 *
 * Opens the page in a fresh context (no stored consent), records every request until load + 1.5 s without clicking,
 * finds the panel (or --banner) in the page, its open shadow roots and its frames (looking twice: a panel may mount
 * late), and measures the accept, reject and preferences buttons (computed colour, font,
 * size), then opens preferences and reads the consent checkboxes/switches. --offline aborts third-party requests
 * after recording them (tests, no network). Writes <outDir>/consent.json, CONSENT.md and panel.png; --write merges
 * the GAP checks into findings.json as method "measured" rows (earlier consent-check rows are replaced).
 * Output is "the guide's page N, measured difference"; it is never a legal conformity statement.
 */
import { isMain } from '../../../scripts/lib/is-main.mjs';
import { writeFileSync, readFileSync, mkdirSync, existsSync } from 'node:fs';
import { join, dirname, resolve, relative } from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { localeOptions } from '../../../scripts/lib/locale.mjs';
import { classify, judge, thirdParty, toFindings, merge, site, GUIDE, GUIDE_URL, STATUS } from './lib/consent.mjs';

/**
 * Runs in the page (or one of its frames): find the panel, its buttons and toggles. Self-contained.
 * Looks inside open shadow roots too (Efilli, Usercentrics mount there). A panel is a known consent container
 * (OneTrust, Cookiebot, Didomi…: ids and classes with cookie/consent/çerez), or a dialog or fixed/sticky box whose
 * text talks of cookies. Its buttons may be plain <div>s ("Ayarlar · Reddet · Kabul Et"): a short label in a
 * clickable-looking box counts as a button.
 */
export function measurePanel(sel) {
  const roots = [document];
  for (let i = 0; i < roots.length && i < 50; i++) for (const e of roots[i].querySelectorAll('*')) if (e.shadowRoot) roots.push(e.shadowRoot);
  const all = (q) => roots.flatMap(r => [...r.querySelectorAll(q)]);
  const up = (e) => e.parentElement || (e.getRootNode && e.getRootNode().host) || null;
  const vis = (el) => {
    for (let e = el; e && e.nodeType === 1; e = e.parentElement) {
      const cs = getComputedStyle(e);
      if (cs.display === 'none' || cs.visibility === 'hidden' || Number(cs.opacity) === 0) return false;
    }
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0;
  };
  const contains = (a, b) => { for (let e = b; e; e = up(e)) if (e === a) return true; return false; };
  const KEY = /cookie|consent|cerez|çerez|gdpr|kvkk|cmp|onetrust|cookiebot|didomi|usercentrics|efilli/i;
  const TALK = /çerez|cerez|cookie/i;
  const LABEL = /kabul|redd|ayar|tercih|y[öo]net|[öo]zelle[şs]tir|izin ver|onayla|zorunlu|gerekli|accept|reject|decline|deny|settings|preferences|customi[sz]e|manage|allow|agree|necessary/i;
  const CLICK = 'button,[role=button],a,input[type=button],input[type=submit]';
  const text = (e) => (e.innerText || e.textContent || '').replace(/\s+/g, ' ').trim();
  let banner = sel ? all(sel)[0] || null : null;
  if (!banner) {
    const cands = all('[role=dialog],[role=alertdialog],[aria-modal=true],dialog,aside,section,div,form').filter(e => {
      const named = KEY.test(e.id) || KEY.test(e.className && String(e.className)) || KEY.test(e.getAttribute('aria-label') || '');
      const role = e.getAttribute('role') || e.tagName.toLowerCase();
      const pos = getComputedStyle(e).position;
      const boxed = /dialog/.test(role) || e.getAttribute('aria-modal') === 'true' || pos === 'fixed' || pos === 'sticky';
      return (named || boxed) && TALK.test(text(e).slice(0, 3000)) &&
        (e.querySelector(CLICK) || [...e.querySelectorAll('*')].some(x => text(x).length <= 40 && LABEL.test(text(x))));
    });
    const shown = cands.filter(vis);
    const pool = shown.length ? shown : cands;
    banner = pool.find(e => !pool.some(o => o !== e && contains(o, e))) || pool[0] || null;
  }
  if (!banner) return { banner: false, buttons: [], toggles: [] };
  const label = (el) => (el.innerText || el.value || el.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim();
  const real = [...banner.querySelectorAll(CLICK)];
  // a <div> button: the outermost box holding just a short label, not inside a real control and not a row of them
  const boxes = [...banner.querySelectorAll('div,span,li,p')].filter(e => {
    const t = text(e);
    if (!t || t.length > 40 || !LABEL.test(t) || real.some(r => r.contains(e) || e.contains(r))) return false;
    const p = e.parentElement;
    return !(p && p !== banner && text(p) === t);
  });
  const divs = boxes.filter(e => !boxes.some(o => o !== e && e.contains(o)));
  const buttons = [...real, ...divs].map(el => {
    const cs = getComputedStyle(el), r = el.getBoundingClientRect();
    return { text: label(el), visible: vis(el), bg: cs.backgroundColor, color: cs.color, fontSize: parseFloat(cs.fontSize),
      fontWeight: cs.fontWeight, w: Math.round(r.width), h: Math.round(r.height) };
  });
  return { banner: true, visible: vis(banner), buttons, toggles: [] };
}

/** Runs in the page: consent toggles visible anywhere (first layer or the opened preferences), open shadow roots included. */
export function measureToggles() {
  const roots = [document];
  for (let i = 0; i < roots.length && i < 50; i++) for (const e of roots[i].querySelectorAll('*')) if (e.shadowRoot) roots.push(e.shadowRoot);
  const out = [];
  for (const root of roots) for (const el of root.querySelectorAll('input[type=checkbox],[role=switch],[role=checkbox]')) {
    const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
    const lab = el.closest('label') || (el.id && root.querySelector(`label[for="${el.id}"]`));
    const shown = (r.width > 0 && r.height > 0 && cs.visibility !== 'hidden') || (lab && lab.getBoundingClientRect().width > 0);
    if (!shown) continue;
    const checked = el.matches('input') ? el.checked : el.getAttribute('aria-checked') === 'true';
    const disabled = el.disabled || el.getAttribute('aria-disabled') === 'true';
    out.push({ label: ((lab && lab.innerText) || el.getAttribute('aria-label') || el.name || '').replace(/\s+/g, ' ').trim(), checked, disabled });
  }
  return out;
}

export function report(url, r) {
  const rows = r.checks.map(c => `| ${c.id} | s. ${c.page} | ${c.rule} | ${c.status} | ${c.detail} |`);
  return `# Çerez paneli ölçümü\n\n${url}\n\nKaynak: [${GUIDE}](${GUIDE_URL}). Ölçülen fark yazılır; hukuki uygunluk beyanı değildir.\n\n` +
    `| Kontrol | Rehber | Madde | Durum | Ölçülen |\n|---|---|---|---|---|\n${rows.join('\n')}\n`;
}

async function main(argv) {
  const flag = (n, d = null) => (argv.includes('--' + n) ? argv[argv.indexOf('--' + n) + 1] : d);
  const out = resolve(argv[0] || 'consent');
  const url = argv.slice(1).find(a => /^(https?|file):\/\//.test(a));
  if (!url) { console.error('Usage: node consent-check.mjs <outDir> <url> [--banner css] [--offline] [--write findings.json --journey j]'); return 1; }
  const here = dirname(fileURLToPath(import.meta.url));
  const req = [join(here, '../../../package.json'), join(process.cwd(), 'package.json')].map(p => createRequire(p));
  let pw = null; for (const r of req) { try { pw = r('playwright'); break; } catch {} }
  if (!pw) { console.error('Needs playwright: run <plugin>/scripts/setup.sh'); return 1; }
  mkdirSync(out, { recursive: true });
  const width = Number(flag('width', 1280));
  // a local visitor: --locale, else the brief's language and market (tr → tr-TR), else tr-TR
  const loc = localeOptions({ locale: flag('locale'), brief: flag('brief'), fallback: 'tr-TR' });
  const browser = await pw.chromium.launch();
  let m, cookies;
  try {
    const ctx = await browser.newContext({ viewport: { width, height: 900 }, ...loc });
    const page = await ctx.newPage();
    const requests = [];
    const own = (() => { try { return site(new URL(url).hostname); } catch { return ''; } })();
    await page.route('**/*', (route) => {
      const u = route.request().url();
      requests.push(u);
      if (argv.includes('--offline') && thirdParty([u], url).length) return route.abort();
      return route.continue();
    });
    await page.goto(url, { waitUntil: 'load', timeout: 45000 });
    await page.waitForTimeout(1500);
    const before = [...requests];
    cookies = (await ctx.cookies()).map(c => ({ name: c.name, domain: c.domain, firstParty: !!own && site(c.domain.replace(/^\./, '')) === own }));
    const find = async () => {
      for (const f of page.frames()) { const r = await f.evaluate(measurePanel, flag('banner')).catch(() => null); if (r?.banner) return { r, f }; }
      return null;
    };
    let hit = await find();
    if (!hit) { await page.waitForTimeout(2500); hit = await find(); }
    const frame = hit?.f || page.mainFrame();
    m = hit?.r || { banner: false, buttons: [], toggles: [] };
    if (hit && frame !== page.mainFrame()) m.frame = frame.url();
    m.buttons = m.buttons.map(b => ({ ...b, role: classify(b.text) })).filter(b => b.role);
    m.toggles = await frame.evaluate(measureToggles);
    if (m.banner) await page.screenshot({ path: join(out, 'panel.png') });
    const prefs = m.buttons.find(b => b.role === 'prefs' && b.visible);
    if (prefs && !m.toggles.length) {
      await frame.getByText(prefs.text, { exact: true }).first().click({ timeout: 5000 }).catch(() => {});
      await page.waitForTimeout(300);
      m.toggles = await frame.evaluate(measureToggles);
      m.prefsOpened = true;
    }
    m.requests = before; m.pageUrl = url;
    await ctx.close();
  } finally { await browser.close(); }
  const r = judge(m);
  const result = { url, guide: { title: GUIDE, url: GUIDE_URL }, date: new Date().toISOString(), width, locale: loc.locale, measured: { banner: m.banner, ...(m.frame ? { frame: m.frame } : {}), buttons: m.buttons, toggles: m.toggles, prefsOpened: !!m.prefsOpened, requestsBeforeConsent: m.requests.length, cookiesBeforeConsent: cookies }, ...r };
  writeFileSync(join(out, 'consent.json'), JSON.stringify(result, null, 2) + '\n');
  writeFileSync(join(out, 'CONSENT.md'), report(url, r));
  const target = flag('write');
  if (target) {
    const existing = existsSync(target) ? JSON.parse(readFileSync(target, 'utf-8')) : [];
    const ev = relative(dirname(resolve(target)), join(out, 'consent.json')).split('\\').join('/');
    const rows = toFindings(r, { ids: [], journey: flag('journey') || undefined, evidence: ev, url });
    const merged = merge(existing, rows);
    if (JSON.stringify(merged) !== JSON.stringify(existing)) writeFileSync(target, JSON.stringify(merged, null, 2) + '\n');
    console.log(`findings: ${rows.length} measured row(s) → ${target}`);
  }
  for (const c of r.checks) console.log(`${c.status.padEnd(12)} ${c.id} s.${c.page}\t${c.detail}`);
  return r.checks.some(c => c.status === STATUS.GAP) ? 2 : 0;
}

const invoked = isMain(import.meta.url);
if (invoked) process.exit(await main(process.argv.slice(2)));
