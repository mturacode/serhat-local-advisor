#!/usr/bin/env node
/**
 * cx-audit / journey-race.mjs — the same task, raced on the client and its competitors, with no script to write.
 *
 *   node journey-race.mjs --task "kasko teklifi al" --brief <00-brief/brief.json> --out <03-audit/race>
 *   node journey-race.mjs --task "get a quote" --site "Client=https://…" --site "Rival=https://…" --out <dir>
 *     [--max-steps 7] [--viewport mobile|desktop] [--wpm 200] [--stop "Satın al,Öde"] [--targets targets.json] [--locale tr-TR]
 *
 * For each site it opens the start URL like a first-time visitor and, step by step, follows the link or button that
 * best matches the task (scored by race-core.mjs: task words, quote vocabulary, prominence; footer, login, cookie and
 * legal links excluded). It never types into a field and never submits a form. It stops at the first of:
 *   VALUE      a price is visible in the viewport
 *   DATA_WALL  a visible field asks for personal data (TCKN, phone, e-mail, name, birth date, plate, ruhsat, address, card)
 *   DEAD_END   no candidate is left · MAX_STEPS · BLOCKED (bot wall, 4xx/5xx) · ERROR
 * Per step it records: screenshot (viewport, so sites are comparable), URL, h1, what was clicked and why (score), the
 * number of clickable choices in view, words in view, every visible field with its personal-data class, prices, and
 * whether a cookie banner covered the first screen (it prefers "reject" or "necessary only" when it closes one).
 *
 * Writes <out>/race.json, RACE.md, race.html (self-contained replay: press play and the sites run side by side),
 * race-findings.draft.json (measured facts phrased as draft findings; status "draft" until a person reviews them),
 * and <out>/<site>/NN.png. Timings depend on network and machine: compare them only within one run.
 * --targets: promises from proposal-scope (e.g. "price in ≤ 3 clicks, no personal data first"). Each is checked against
 * this run and written to race.json `verdicts` as PASS, FAIL or NOT_RUN (blocked or missing: never assumed kept).
 * Exit: 0 · 1 nothing could be raced · 2 usage · 3 a target FAILed.
 */
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { join, dirname, resolve, relative } from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { classifyField, findPrices, intentWords, pickNext, summarize, rank, draftFindings, checkTargets, OUTCOMES } from './lib/race-core.mjs';
import { renderHtml, renderMd } from './lib/race-report.mjs';
import { localeOptions } from '../../../scripts/lib/locale.mjs';

const here = dirname(fileURLToPath(import.meta.url));
const argv = process.argv.slice(2);
const opt = (k, d) => (argv.includes(k) ? argv[argv.indexOf(k) + 1] : d);
const many = k => argv.flatMap((a, i) => (a === k ? [argv[i + 1]] : []));
const task = opt('--task'); const outDir = opt('--out') && resolve(opt('--out'));
const sites = many('--site').map(s => { const i = s.indexOf('='); return i > 0 ? { name: s.slice(0, i).trim(), url: s.slice(i + 1).trim() } : { name: new URL(s).hostname.replace(/^www\./, ''), url: s }; });
let clientName = opt('--client');
let brief = null;
if (opt('--brief')) {
  const b = brief = JSON.parse(readFileSync(resolve(opt('--brief')), 'utf-8'));
  if (b.sites?.client) { sites.unshift({ name: b.client?.name || 'Müşteri', url: b.sites.client }); clientName ||= b.client?.name || 'Müşteri'; }
  for (const c of b.sites?.competitors || []) sites.push({ name: c.name, url: c.url });
  if (argv.includes('--with-inspiration')) for (const c of b.sites?.inspiration || []) sites.push({ name: c.name, url: c.url });
}
clientName ||= sites[0]?.name;
if (!task || !outDir || !sites.length) { console.error('usage: journey-race.mjs --task "<task>" (--brief brief.json | --site Name=url …) --out <dir>'); process.exit(2); }
const maxSteps = +opt('--max-steps', 7), wpm = +opt('--wpm', 200), vpName = opt('--viewport', 'mobile');
const STOPW = (opt('--stop') ? opt('--stop').split(',') : ['Satın al', 'Öde', 'Ödeme yap', 'Gönder', 'Onayla', 'Buy', 'Pay', 'Submit', 'Place order', 'Checkout']);
const STOP = new RegExp(STOPW.map(s => s.trim().replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|'), 'i');
const words = intentWords(task);
const VIEW = { desktop: { viewport: { width: 1440, height: 900 } }, mobile: { viewport: { width: 390, height: 844 }, isMobile: true, deviceScaleFactor: 2, hasTouch: true,
  userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1' } };

let chromium;
for (const b of [join(here, '../../../package.json'), join(process.cwd(), 'package.json')]) { try { ({ chromium } = createRequire(b)('playwright')); break; } catch {} }
if (!chromium) { console.error('Playwright not found. Run <plugin>/scripts/setup.sh'); process.exit(1); }

// In-page probe: tags candidates with data-race-i so the chosen one can be clicked by index.
const PROBE = () => {
  const vw = innerWidth, vh = innerHeight;
  const vis = e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return r.width > 2 && r.height > 2 && cs.visibility !== 'hidden' && cs.display !== 'none' && +cs.opacity !== 0; };
  const inView = r => r.bottom > 0 && r.right > 0 && r.top < vh && r.left < vw;
  const txt = e => (e.innerText || e.value || e.getAttribute('aria-label') || e.title || '').replace(/\s+/g, ' ').trim();
  document.querySelectorAll('[data-race-i]').forEach(e => e.removeAttribute('data-race-i'));
  const clickables = [...document.querySelectorAll('a[href], button, [role=button], [role=link], input[type=button], input[type=submit]')].filter(vis);
  const cands = clickables.slice(0, 600).map((e, i) => {
    e.setAttribute('data-race-i', String(i)); const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
    const bg = cs.backgroundColor; const primary = !!bg && !/rgba?\(\s*0,\s*0,\s*0,\s*0\s*\)|transparent/.test(bg) && r.height >= 32;
    return { i, text: txt(e).slice(0, 120), href: e.href || '', ariaLabel: e.getAttribute('aria-label') || '', primary,
      inViewport: inView(r), area: Math.round(r.width * r.height), inFooter: !!e.closest('footer,[role=contentinfo]'), inNav: !!e.closest('nav,header,[role=navigation]'),
      menuToggle: /men[uü]|hamburger|navigation|toggle/i.test((e.getAttribute('aria-label') || '') + ' ' + (e.className || '')) && !e.href };
  });
  const labelOf = f => { const l = f.labels && f.labels[0] ? txt(f.labels[0]) : ''; const lb = f.getAttribute('aria-labelledby'); return l || (lb ? lb.split(/\s+/).map(id => document.getElementById(id)).filter(Boolean).map(txt).join(' ') : ''); };
  const fields = [...document.querySelectorAll('input:not([type=hidden]):not([type=submit]):not([type=button]):not([type=checkbox]):not([type=radio]), select, textarea')].filter(vis)
    .filter(f => inView(f.getBoundingClientRect())).map(f => ({ label: labelOf(f).slice(0, 80), name: f.name || '', id: f.id || '', placeholder: f.placeholder || '', autocomplete: f.autocomplete || '',
      type: f.type || f.tagName.toLowerCase(), ariaLabel: f.getAttribute('aria-label') || '', required: f.required || f.getAttribute('aria-required') === 'true', unlabeled: !labelOf(f) && !f.getAttribute('aria-label') }));
  // words in view: text nodes whose box intersects the viewport
  let viewText = ''; const w = document.createTreeWalker(document.body || document.documentElement, NodeFilter.SHOW_TEXT);
  for (let n = w.nextNode(), k = 0; n && k < 20000; n = w.nextNode(), k++) {
    const p = n.parentElement; if (!p || !n.textContent.trim() || /^(SCRIPT|STYLE|NOSCRIPT)$/.test(p.tagName) || !vis(p)) continue;
    const rg = document.createRange(); rg.selectNodeContents(n); const r = rg.getBoundingClientRect(); if (r.width && inView(r)) viewText += ' ' + n.textContent;
  }
  const fixed = [...document.querySelectorAll('body *')].filter(e => { const cs = getComputedStyle(e); return (cs.position === 'fixed' || cs.position === 'sticky') && vis(e); });
  const cookieEl = fixed.find(e => /çerez|cerez|cookie|kvkk/i.test(e.innerText || '') && e.getBoundingClientRect().height > 60);
  const cr = cookieEl && cookieEl.getBoundingClientRect();
  const bodyText = (document.body?.innerText || '').slice(0, 4000);
  return { url: location.href, title: document.title, h1: txt(document.querySelector('h1') || document.createElement('i')).slice(0, 120), cands, fields,
    choices: cands.filter(c => c.inViewport).length, viewText: viewText.replace(/\s+/g, ' ').trim(),
    cookie: cookieEl ? { seen: true, coverPct: Math.round(100 * Math.min(cr.height, vh) * Math.min(cr.width, vw) / (vw * vh)) } : { seen: false },
    blockedHint: /access denied|attention required|captcha|are you a robot|bot detection|erişim engellendi|request blocked|cf-chl/i.test(document.title + ' ' + bodyText.slice(0, 800)) };
};

async function closeCookie(page) {
  for (const re of [/tümünü reddet|reddet|sadece (zorunlu|gerekli)|yalnızca (zorunlu|gerekli)|reject all|reject|decline|necessary only|only necessary/i, /tümünü kabul|kabul et|accept all|accept|anladım|tamam|izin ver|allow all/i]) {
    const loc = page.getByRole('button', { name: re });
    const n = await loc.count().catch(() => 0);
    for (let i = 0; i < Math.min(n, 4); i++) { const b = loc.nth(i); if (await b.isVisible().catch(() => false)) { const t = (await b.innerText().catch(() => '')).trim(); await b.click({ timeout: 3000 }).catch(() => {}); await page.waitForTimeout(500); return t || String(re); } }
  }
  return null;
}

const slug = s => String(s).toLocaleLowerCase('tr-TR').replace(/ı/g, 'i').normalize('NFKD').replace(/[\u0300-\u036f]/g, '').replace(/[^\w]+/g, '-').replace(/^-|-$/g, '').slice(0, 40) || 'site';
const browser = await chromium.launch({ headless: !argv.includes('--headed') });
const results = [];
for (const site of sites) {
  const dir = join(outDir, slug(site.name)); mkdirSync(dir, { recursive: true });
  // a local visitor: --locale, else the brief's language and market (tr → tr-TR), else tr-TR
  const ctx = await browser.newContext({ ...VIEW[vpName], ...localeOptions({ locale: opt('--locale'), brief, fallback: 'tr-TR' }), timezoneId: 'Europe/Istanbul' });
  let page = await ctx.newPage();
  const steps = []; const visited = new Set(); let outcome = null; let cookieClosed = null; let menuTried = false;
  const t0 = Date.now();
  const resp = await page.goto(site.url, { waitUntil: 'domcontentloaded', timeout: 45000 }).catch(e => ({ error: e }));
  if (resp?.error) outcome = 'ERROR';
  else if (resp && resp.status && resp.status() >= 400) outcome = 'BLOCKED';
  let pending = null; // what was clicked to arrive here
  for (let n = 1; !outcome || steps.length === 0; n++) {
    await page.waitForLoadState('networkidle', { timeout: 6000 }).catch(() => {});
    await page.waitForTimeout(800);
    const p = await page.evaluate(PROBE).catch(e => ({ error: e.message }));
    const shot = join(dir, `${String(n).padStart(2, '0')}.png`);
    await page.screenshot({ path: shot }).catch(() => {});
    const fields = (p.fields || []).map(f => ({ label: f.label || f.placeholder || f.ariaLabel || f.name, type: f.type, required: f.required, personal: classifyField(f) }));
    const prices = findPrices(p.viewText);
    const rec = { n, url: p.url, title: p.title, h1: p.h1, atMs: Date.now() - t0, screenshot: relative(outDir, shot), clicked: pending,
      choices: p.choices || 0, viewportWords: (p.viewText || '').split(/\s+/).filter(Boolean).length, fields, prices,
      unlabeled: (p.fields || []).filter(f => f.unlabeled).length, cookie: n === 1 ? p.cookie : undefined };
    steps.push(rec);
    if (outcome) break; // ERROR/BLOCKED on load: one record with whatever rendered
    if (p.error || /^chrome-error:|^about:neterror/.test(p.url || '')) { outcome = 'ERROR'; break; }
    if (p.blockedHint) { outcome = 'BLOCKED'; break; }
    if (prices.length) { outcome = 'VALUE'; break; }
    if (fields.some(f => f.personal)) { outcome = 'DATA_WALL'; break; }
    if (n >= maxSteps) { outcome = 'MAX_STEPS'; break; }
    if (n === 1 && p.cookie?.seen && !cookieClosed) { cookieClosed = await closeCookie(page); }
    let p2 = cookieClosed && n === 1 ? await page.evaluate(PROBE).catch(() => p) : p;
    let next = pickNext(p2.cands || [], words, STOP, visited);
    if (!next && !menuTried) { // mobile: the task link may sit behind the menu button
      const tog = (p2.cands || []).find(c => c.menuToggle && c.inViewport);
      if (tog) { menuTried = true; await page.locator(`[data-race-i="${tog.i}"]`).first().click({ timeout: 4000 }).catch(() => {}); await page.waitForTimeout(700); p2 = await page.evaluate(PROBE).catch(() => p2); next = pickNext(p2.cands || [], words, STOP, visited); }
    }
    if (!next) { outcome = 'DEAD_END'; break; }
    visited.add(next.key); visited.add((p.url || '').replace(/#.*$/, ''));
    pending = { text: next.c.text || next.c.ariaLabel || next.c.href, href: next.c.href, score: next.score };
    const popup = ctx.waitForEvent('page', { timeout: 4000 }).catch(() => null);
    await page.locator(`[data-race-i="${next.c.i}"]`).first().click({ timeout: 6000 }).catch(async () => { if (next.c.href) await page.goto(next.c.href, { waitUntil: 'domcontentloaded', timeout: 30000 }).catch(() => {}); });
    const np = await Promise.race([popup, new Promise(r => setTimeout(() => r(null), 1500))]);
    if (np) { page = np; await page.waitForLoadState('domcontentloaded').catch(() => {}); pending.newTab = true; }
  }
  const summary = summarize(steps, outcome, { wpm });
  if (cookieClosed) summary.cookieClosedWith = cookieClosed;
  results.push({ name: site.name, url: site.url, client: site.name === clientName, steps, summary });
  console.log(`[race] ${site.name}: ${OUTCOMES[outcome]} · ${summary.clicks} tık · ${summary.fieldsSeen} alan (${summary.personalAsked.join(', ') || 'kişisel veri yok'}) · ${summary.wordsInView} kelime${summary.price ? ' · ' + summary.price : ''}`);
  await ctx.close();
}
await browser.close();

const ranked = rank(results);
const race = { task, viewport: vpName, at: new Date().toISOString(), client: clientName, words, maxSteps, wpm,
  status: 'LOCALLY_TESTED', note: 'Ölçümler bu makinede, bu ağda, bu tarihte alındı. Süreler yalnızca aynı koşu içinde karşılaştırılabilir.', sites: results, ranking: ranked.map(s => s.name) };
const findings = draftFindings(results, clientName);
if (opt('--targets')) {
  const tf = JSON.parse(readFileSync(resolve(opt('--targets')), 'utf-8'));
  race.verdicts = checkTargets(race, tf.targets || tf);
  for (const v of race.verdicts) console.log(`[race] hedef ${v.id} (${v.site}): ${v.status}${v.checks.length ? ' · ' + v.checks.map(c => `${c.what} ${c.got} (${c.want})`).join(', ') : ''}`);
}
writeFileSync(join(outDir, 'race.json'), JSON.stringify(race, null, 2));
writeFileSync(join(outDir, 'race-findings.draft.json'), JSON.stringify({ status: 'draft', reviewedBy: null, findings }, null, 2));
writeFileSync(join(outDir, 'race.html'), renderHtml(race, findings));
writeFileSync(join(outDir, 'RACE.md'), renderMd(race, findings));
console.log(`[race] → ${join(outDir, 'race.html')} · ${findings.length} taslak bulgu`);
process.exit(results.every(r => ['ERROR', 'BLOCKED'].includes(r.summary.outcome)) ? 1 : (race.verdicts || []).some(v => v.status === 'FAIL') ? 3 : 0);
