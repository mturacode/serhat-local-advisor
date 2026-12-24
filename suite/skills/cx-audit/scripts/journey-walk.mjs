#!/usr/bin/env node
/**
 * cx-audit / journey-walk.mjs — reproducible journey walkthrough with objective friction metrics.
 *
 * Usage: node journey-walk.mjs <journey.json> <outDir> [--viewports desktop,mobile] [--headed] [--brief brief.json | --locale tr-TR]
 *
 * journey.json:
 * { "journey": "Teklif al → satın al", "start": "https://example.com",
 *   "steps": [
 *     { "name": "Ana sayfa" },                                         // screenshot only
 *     { "name": "Kasko teklifi", "click": { "text": "Kasko" } },       // or { "selector": "a[href*=kasko]" } / { "role": "button", "name": "Teklif al" }
 *     { "name": "Plaka", "fill": [{ "label": "Plaka", "value": "34ABC123" }] },
 *     { "name": "Devam", "click": { "role": "button", "name": "Devam" }, "wait": 1500 }
 *   ],
 *   "stopBefore": ["Satın al", "Öde", "Gönder"] }                     // safety: never click these
 *
 * Writes <outDir>/<viewport>/NN-<step>.png and <outDir>/journey.json with, per step: url, title, time to settle,
 * visible form fields, required fields, primary-looking CTAs, error messages shown, and h1.
 * Never submits payment or final forms: any click whose label matches stopBefore is refused.
 */
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { join, dirname, resolve } from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { localeOptions } from '../../../scripts/lib/locale.mjs';

const here = dirname(fileURLToPath(import.meta.url));
const argv = process.argv.slice(2);
if (argv.length < 2 || argv[1].startsWith('--')) { console.error('Usage: node journey-walk.mjs <journey.json> <outDir> [--viewports desktop,mobile] [--headed]'); process.exit(2); }
const J = JSON.parse(readFileSync(argv[0], 'utf-8'));
const out = resolve(argv[1]);
const vps = (argv.includes('--viewports') ? argv[argv.indexOf('--viewports') + 1] ?? '' : 'desktop,mobile').split(',');
const VIEW = { desktop: { viewport: { width: 1440, height: 900 } }, mobile: { viewport: { width: 390, height: 844 }, isMobile: true, deviceScaleFactor: 2, hasTouch: true } };
const badVp = vps.find(v => !Object.hasOwn(VIEW, v));
if (badVp !== undefined) { console.error(`[journey] unknown viewport "${badVp}" (${Object.keys(VIEW).join(', ')})`); process.exit(2); }
let chromium;
for (const b of [join(here, '../../../package.json'), join(process.cwd(), 'package.json')]) { try { ({ chromium } = createRequire(b)('playwright')); break; } catch {} }
if (!chromium) { console.error('Playwright not found. Run <plugin>/scripts/setup.sh'); process.exit(1); }
const STOP_TERMS = J.stopBefore || ['Satın al', 'Öde', 'Ödeme yap', 'Gönder', 'Onayla', 'Buy', 'Pay', 'Submit', 'Place order'];
// Case folds both ways (Turkish: SATIN AL → satın al; English: SUBMIT → submit); a term starts a word: Öde stops Ödeyin.
const folds = (s) => [...new Set([s.toLocaleLowerCase('tr'), s.toLowerCase()])];
const STOP_RE = STOP_TERMS.length ? new RegExp(`(?<![\\p{L}\\p{N}\\p{M}])(?:${STOP_TERMS.flatMap(folds).map(s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/[iıİI]/g, '[iıİI]').replace(/['’]/g, "['’]")).join('|')})`, 'u') : null;
const STOP = STOP_RE && { test: (name) => folds(name).some((f) => STOP_RE.test(f)) || STOP_NAME.test(name) };
// The same terms for Playwright's role matcher, which compares the full computed accessible name (no snapshot quoting
// or length limit). The 'i' flag folds neither Turkish ı/İ nor ß/SS: each term is listed in its case variants
// (KAUF ABSCHLIESSEN is "Kauf abschließen"), i/ı/I/İ are one letter and ' matches ’ ("İzmir’e gönder" is "izmir'e gönder").
const variants = (s) => [...new Set([s, ...folds(s), s.toLocaleUpperCase('tr'), s.toUpperCase()])];
const loose = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/[iıİI]/g, '[iıİI]').replace(/['’]/g, "['’]");
const STOP_NAME = STOP_TERMS.length ? new RegExp(`(?<![\\p{L}\\p{N}\\p{M}])(?:${STOP_TERMS.flatMap(variants).map(loose).join('|')})`, 'iu') : null;
const ROLES = ['button', 'link', 'menuitem', 'menuitemcheckbox', 'menuitemradio', 'tab', 'option', 'switch'];
const slug = (s) => String(s).toLowerCase().normalize('NFKD').replace(/[^\w]+/g, '-').replace(/^-|-$/g, '').slice(0, 40);

const argOf = (k) => (argv.includes(k) ? argv[argv.indexOf(k) + 1] : null);
// a local visitor: --locale, else the brief's language and market (tr → tr-TR), else tr-TR
const ctxLocale = localeOptions({ locale: argOf('--locale'), brief: argOf('--brief'), fallback: 'tr-TR' });
const browser = await chromium.launch({ headless: !argv.includes('--headed') });
const report = { journey: J.journey, start: J.start, at: new Date().toISOString(), viewports: {} };
for (const v of vps) {
  const ctx = await browser.newContext({ ...VIEW[v], ...ctxLocale });
  const page = await ctx.newPage();
  const dir = join(out, v); mkdirSync(dir, { recursive: true });
  const steps = [];
  await page.goto(J.start, { waitUntil: 'domcontentloaded', timeout: 45000 }).catch(e => steps.push({ error: e.message }));
  for (const [i, s] of J.steps.entries()) {
    const rec = { n: i + 1, name: s.name };
    const t0 = Date.now();
    try {
      for (const f of s.fill || []) {
        const loc = f.label ? page.getByLabel(f.label, { exact: false }) : f.placeholder ? page.getByPlaceholder(f.placeholder) : page.locator(f.selector);
        await loc.first().fill(String(f.value), { timeout: 8000 });
      }
      if (s.click) {
        const c = s.click;
        const loc = c.role ? page.getByRole(c.role, { name: c.name, exact: false }) : c.text ? page.getByText(c.text, { exact: false }) : page.locator(c.selector);
        // Wait until the control is actionable (enabled, stable) without clicking: a "Loading…" button becomes "Pay" first.
        await loc.first().click({ trial: true, timeout: 8000 }); // a control that never becomes actionable fails the step; it is not clicked
        // Names are read from the control the click lands on (a <span> inside a button is that button) and from the target:
        // the accessible name comes from the browser's accessibility tree (aria-labelledby, alt, hidden content resolved
        // by the spec, not by hand); the visible text and an <input>'s value are read beside it. Each name is tested on its
        // own: joining "Place" and "order" would invent a "Place order" no one reads.
        // a menu item, tab or option is a control too, and so is any element with an inline click handler
        const CONTROL = `xpath=ancestor-or-self::*[self::button or self::a[@href] or ${ROLES.map((r) => `@role="${r}"`).join(' or ')} or @onclick or (self::input and (@type="submit" or @type="button" or @type="image"))][1]`;
        const target = loc.first(), ctl = target.locator(CONTROL);
        const accName = (l) => l.ariaSnapshot({ timeout: 8000 }).then((t) => ((t.match(/"((?:[^"\\]|\\.)*)"/) || [])[1] || '').replace(/\\(.)/g, '$1')).catch(() => '');
        const visible = (l) => l.evaluate((e) => [e.innerText, e.tagName === 'INPUT' ? e.value : '', e.getAttribute('title')].filter((x) => typeof x === 'string' && x.trim()), null, { timeout: 8000 }).catch(() => []);
        const hasCtl = (await ctl.count().catch(() => 0)) > 0;
        const shown = [...await visible(target), ...(hasCtl ? await visible(ctl.first()) : [])];
        const announced = [await accName(target), ...(hasCtl ? [await accName(ctl.first())] : [])].filter(Boolean).join('\n');
        const names = [...shown, ...announced.split('\n'), ...(shown.length || announced ? [] : [c.name || c.text || ''])].map((x) => x.trim()).filter(Boolean);
        let hit = STOP && names.find((x) => STOP.test(x));
        // the accessible name itself, matched by role: catches what a snapshot quotes or drops (l'achat, 900+ characters)
        for (const role of STOP_NAME && !hit ? ROLES : []) {
          const m = (hasCtl ? ctl.first() : target).and(page.getByRole(role, { name: STOP_NAME }));
          if ((await m.count().catch(() => 0)) > 0) { hit = `${role} named ${STOP_NAME.exec(await m.first().getAttribute('aria-label').catch(() => '') || '')?.[0] || 'a stop term'}`; break; }
        }
        if (hit) { rec.refused = `stopBefore matched "${hit}"`; }
        else await loc.first().click({ timeout: 8000 });
      }
      await page.waitForLoadState('domcontentloaded').catch(() => {});
      await page.waitForTimeout(s.wait || 1200);
    } catch (e) { rec.error = e.message.split('\n')[0].slice(0, 160); }
    rec.settleMs = Date.now() - t0;
    Object.assign(rec, await page.evaluate(() => {
      const vis = (e) => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none'; };
      const fields = [...document.querySelectorAll('input:not([type=hidden]):not([type=submit]):not([type=button]), select, textarea')].filter(vis);
      const btns = [...document.querySelectorAll('button, a[role=button], input[type=submit], a')].filter(vis);
      const primary = btns.filter(b => { const cs = getComputedStyle(b); const bg = cs.backgroundColor; return bg && !/rgba?\(0, 0, 0, 0\)|transparent/.test(bg) && b.getBoundingClientRect().height >= 32; });
      const errors = [...document.querySelectorAll('[role=alert], [aria-invalid=true], .error, .invalid-feedback, [class*=error]')].filter(vis).map(e => (e.innerText || '').trim()).filter(Boolean).slice(0, 5);
      const unlabeled = fields.filter(f => !(f.labels && f.labels.length) && !f.getAttribute('aria-label') && !f.getAttribute('aria-labelledby')).length;
      return { url: location.href, title: document.title, h1: (document.querySelector('h1')?.innerText || '').trim().slice(0, 80),
        fields: fields.length, required: fields.filter(f => f.required || f.getAttribute('aria-required') === 'true').length, unlabeledFields: unlabeled,
        primaryCtas: primary.slice(0, 6).map(b => (b.innerText || b.value || '').trim().slice(0, 30)).filter(Boolean), errorsShown: errors };
    }).catch(() => ({})));
    const shot = join(dir, `${String(i + 1).padStart(2, '0')}-${slug(s.name)}.png`);
    await page.screenshot({ path: shot, fullPage: v === 'desktop' ? false : true }).catch(() => {});
    rec.screenshot = shot.replace(out + '/', '');
    steps.push(rec);
    console.log(`[journey] ${v} ${rec.n}. ${s.name} → ${rec.error ? 'ERROR ' + rec.error : rec.refused ? 'REFUSED (' + rec.refused + ')' : `${rec.fields} fields, ${rec.primaryCtas?.length || 0} CTAs`}`);
    if (rec.refused) break;
  }
  report.viewports[v] = { steps, totals: { steps: steps.length, fields: steps.reduce((a, s) => a + (s.fields || 0), 0), unlabeledFields: steps.reduce((a, s) => a + (s.unlabeledFields || 0), 0), errors: steps.filter(s => s.error).length, competingCtaSteps: steps.filter(s => (s.primaryCtas || []).length > 2).length } };
  await ctx.close();
}
await browser.close();
writeFileSync(join(out, 'journey.json'), JSON.stringify(report, null, 2));
console.log('[journey] →', join(out, 'journey.json'));
