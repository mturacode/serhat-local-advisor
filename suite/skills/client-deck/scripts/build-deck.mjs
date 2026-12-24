#!/usr/bin/env node
/**
 * client-deck / build-deck.mjs
 *
 * In a project (reads manifest.json for the route, 00-brief/brief.json for job.type, the upstream stage folders):
 *   node build-deck.mjs --project cx-projects/<slug>            scaffold 09-deck/deck/index.html and DECK_NOTES.md (once)
 *   node build-deck.mjs --project cx-projects/<slug> --shoot    screenshot every slide → 09-deck/shots/NN.png + shots.json
 *   node build-deck.mjs --project cx-projects/<slug> --pdf      print → 09-deck/deck.pdf
 *   node build-deck.mjs --project cx-projects/<slug> --check    idea and route slides, IDEA-NN citation, image sources, and the
 *                                                               --shoot measurements (empty area, route scale, work scale); exit 1 on an error
 * Standalone (no manifest, no project folder):
 *   node build-deck.mjs --brief <brief.json> --out <folder> [--board <storyboard.json>] [--figure <image>]… [--agency <agency.json>]
 *   node build-deck.mjs --out <folder> --shoot | --pdf          the same checks on a standalone deck
 * Either way:
 *   --type site|film|campaign|service|packaging   choose the storyline (default: brief job.type, then the route)
 *   --bg/--fg/--accent/--muted/--paper <css color>  override agency.json deck colors for this deck
 *   --force            overwrite an existing index.html with a fresh scaffold (DECK_NOTES.md is never overwritten)
 *   --scale <n>        --shoot at a device scale factor (0.5 → 960×540 copies of the 1920×1080 layout)
 *   --storyline <type> print the slides of a storyline and the files that feed each one, then exit
 *
 * The scaffold is the storyline of the job type (assets/storylines.json): upstream facts verbatim, a {{WRITE_…}} token
 * where a person must write, a visible line where a stage the slide leans on was not run. Brief and agency text is
 * HTML-escaped; upstream visuals are copied into deck/assets/ (board-*, journey-*, blueprint-*, <route>-<screen>, system-<shot>).
 * Exit: 0 · 1 Playwright missing for --shoot/--pdf · 2 usage (no project or brief, unknown type, brief against route)
 */
import { readFileSync, writeFileSync, mkdirSync, existsSync, copyFileSync, statSync, readdirSync } from 'node:fs';
import { join, resolve, dirname } from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { TYPES, context, resolveType, scaffold, notes, describe, esc } from './lib/storyline.mjs';
import { staticQa, shotQa } from './lib/deck-qa.mjs';

const here = dirname(fileURLToPath(import.meta.url));
const argv = process.argv.slice(2);
const flag = (n) => (argv.includes('--' + n) ? argv[argv.indexOf('--' + n) + 1] : null);
const flags = (n) => argv.flatMap((a, i) => (a === '--' + n && argv[i + 1] ? [argv[i + 1]] : []));
const USAGE = 'usage: build-deck.mjs --project <project dir> | --brief <brief.json> --out <folder> [--board <storyboard.json>] [--figure <image>] [--type <job type>] [--shoot] [--pdf] [--force]';
const die = (m) => { console.error(m); process.exit(2); };
const isDir = (p) => p && existsSync(p) && statSync(p).isDirectory();
const isFile = (p) => p && existsSync(p) && statSync(p).isFile();

if (argv.includes('--storyline')) {
  const t = flag('storyline');
  if (!TYPES.includes(t)) die(`[deck] unknown job type "${t}". Types: ${TYPES.join(', ')}`);
  console.log(describe(t)); process.exit(0);
}
const act = argv.includes('--shoot') || argv.includes('--pdf');
const checking = argv.includes('--check');
const standalone = !flag('project');
if (standalone ? !flag('out') : !isDir(flag('project'))) die(USAGE);
const proj = standalone ? null : resolve(flag('project'));
const root = standalone ? resolve(flag('out')) : join(proj, '09-deck');
const deckDir = join(root, 'deck');
const index = join(deckDir, 'index.html');
const generate = !existsSync(index) || argv.includes('--force');
if (checking && !existsSync(index)) die(`[deck] no deck at ${index}: build it first`);
if (standalone && generate && !checking && !flag('brief')) die(act ? `[deck] no deck at ${index}: build it first (--brief <brief.json> --out <folder>)` : USAGE);
for (const [n, vs] of [['brief', flags('brief')], ['board', flags('board')], ['figure', flags('figure')], ['agency', flags('agency')]]) for (const v of vs) if (!isFile(v)) die(`[deck] --${n} is not a file: ${v}`);

const ctx = context({ proj, briefPath: flag('brief') && resolve(flag('brief')), boardPath: flag('board') && resolve(flag('board')), figures: flags('figure').map(f => resolve(f)), agencyPath: flag('agency') && resolve(flag('agency')) });
// brief.schema allows an assumption as a string or { text, confirmedBy, how, by }: the deck shows its text.
if (Array.isArray(ctx.brief?.assumptions)) ctx.brief.assumptions = ctx.brief.assumptions.map(a => (a && typeof a === 'object' ? a.text ?? '' : a));
const deckType = () => (/<!-- (\w+) · /.exec(existsSync(index) ? readFileSync(index, 'utf-8') : '') || [])[1] || resolveType(ctx, flag('type')).type || 'site';
const qaInputs = () => ({ routes: [...new Set(ctx.conceptScreens().map(c => c.route))], idea: ctx.idea, type: deckType() });
if (generate && !checking) {
  const r = resolveType(ctx, flag('type'));
  if (r.error) die(`[deck] ${r.error}`);
  ctx.type = r.type;
  // Colors and fonts land inside <style>, where entities are not decoded. A color is one value (no ';'); a font list may
  // hold ';' only inside a quoted family name. Checked only when the scaffold is written: an existing deck is untouched.
  const d = { ...(ctx.agency.deck || {}) };
  for (const [k, f] of [['colorBg', 'bg'], ['colorFg', 'fg'], ['colorAccent', 'accent'], ['colorMuted', 'muted'], ['colorPaper', 'paper']]) if (flag(f)) d[k] = flag(f);
  const unquoted = (v) => String(v).replace(/"[^"]*"|'[^']*'/g, '');
  for (const k of ['colorBg', 'colorFg', 'colorAccent', 'colorMuted', 'colorPaper', 'fontDisplay', 'fontBody'])
    if (d[k] != null && (/[<>{}]/.test(String(d[k])) || /;/.test(k.startsWith('font') ? unquoted(d[k]) : String(d[k])))) die(`[deck] agency.json deck.${k} is not a plain CSS value: ${d[k]}`);
  const built = scaffold(ctx);
  mkdirSync(join(deckDir, 'assets'), { recursive: true });
  const map = {
    LANG: ctx.lang, TITLE: `${ctx.clientName} · ${ctx.agencyName || (ctx.lang === 'tr' ? 'Sunum' : 'Deck')}`,
    BG: d.colorBg || '#0B0B0C', FG: d.colorFg || '#F5F5F4', ACCENT: d.colorAccent || '#FF5A1F', MUTED: d.colorMuted || '#8A8A86', PAPER: d.colorPaper || '#FFFFFF',
    FONT_DISPLAY: d.fontDisplay || 'Inter, system-ui, sans-serif', FONT_BODY: d.fontBody || 'Inter, system-ui, sans-serif',
  };
  let html = readFileSync(join(here, '../assets/deck-template.html'), 'utf-8');
  const CSS = new Set(['BG', 'FG', 'ACCENT', 'MUTED', 'PAPER', 'FONT_DISPLAY', 'FONT_BODY']); // checked above, not escaped
  for (const [k, v] of Object.entries(map)) {
    const value = CSS.has(k) ? String(v) : esc(v);
    html = html.replaceAll(`{{${k}}}`, () => value); // a function: "$'" in a client name is text, not a replacement pattern
  }
  writeFileSync(index, html.replace('{{SLIDES}}', () => built.slides));
  for (const c of built.copies) copyFileSync(c.from, join(deckDir, 'assets', c.to));
  console.log(`[deck] ${ctx.type} storyline (${built.spine}) · ${built.rows.length} slides →`, index);
  console.log(`[deck] how to write each slide: ${built.reference}`);
  for (const w of built.warnings) console.log('[deck] ⚠', w);
  const notesFile = join(root, 'DECK_NOTES.md');
  if (!existsSync(notesFile)) { writeFileSync(notesFile, notes(readFileSync(join(here, '../assets/templates/DECK_NOTES.md'), 'utf-8'), ctx, built)); console.log('[deck] storyline table started →', notesFile); }
}
// Site decks: every concept screen is on hand in deck/assets/, as before the storylines existed.
// Storybook screens from the system stage (06-system/shots, storybook-builder) are on hand too, as system-<file>.
if (proj) {
  mkdirSync(join(deckDir, 'assets'), { recursive: true }); for (const c of ctx.conceptScreens()) copyFileSync(c.from, join(deckDir, 'assets', c.to));
  const sys = join(proj, ctx.dirOf('system'), 'shots');
  if (isDir(sys)) for (const f of readdirSync(sys).filter(f => /\.(png|jpe?g|webp)$/i.test(f)).sort()) copyFileSync(join(sys, f), join(deckDir, 'assets', `system-${f}`));
}

if (act) {
  let chromium;
  for (const base of [join(here, '../../../package.json'), join(process.cwd(), 'package.json')]) { try { ({ chromium } = createRequire(base)('playwright')); break; } catch {} }
  if (!chromium) { console.error('Playwright not found. Run <plugin>/scripts/setup.sh'); process.exit(1); }
  const scale = Number(flag('scale')) > 0 ? Number(flag('scale')) : 1;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: scale });
  const url = pathToFileURL(index).href;
  if (argv.includes('--shoot')) {
    await page.goto(url + '#1', { waitUntil: 'networkidle' });
    const n = await page.locator('.slide').count();
    const out = join(root, 'shots'); mkdirSync(out, { recursive: true });
    const report = [], measures = [];
    const probe = await browser.newPage();
    for (let k = 1; k <= n; k++) {
      await page.evaluate((h) => { location.hash = h; }, String(k)); await page.waitForTimeout(350);
      // overflow: an element wider than its box, a slide taller than its box, a text block or image whose box ends
      // outside the slide, or a region (.grow, .card, a shot card, a figure plate) whose content is taller than it.
      // broken: an image that did not load.
      const m = await page.evaluate(() => {
        const s = document.querySelector('.slide.active'), box = s.getBoundingClientRect();
        const wide = [...s.querySelectorAll('*')].filter(e => e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).overflow !== 'hidden' && e.tagName !== 'IFRAME').length;
        const outside = [...s.querySelectorAll('p, li, td, th, h1, h2, h3, blockquote, img, figure, footer')].filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.bottom > box.bottom + 2 || r.right > box.right + 2 || r.top < box.top - 2 || r.left < box.left - 2); }).length;
        const tall = [...s.querySelectorAll('.grow, .card, .frame.text, .plate')].filter(e => e.scrollHeight > e.clientHeight + 2).length;
        return { overflow: wide + (s.scrollHeight > s.clientHeight + 2 ? 1 : 0) + outside + tall, broken: [...s.querySelectorAll('img')].filter(i => !i.complete || !i.naturalWidth).map(i => i.getAttribute('src')) };
      });
      const p = join(out, `${String(k).padStart(2, '0')}.png`); const png = await page.screenshot({ path: p });
      // deck-qa: image areas by data-source, and the empty share of the slide from the rendered pixels (40 px cells
      // whose luminance barely varies count as empty).
      const box = await page.evaluate(() => {
        const s = document.querySelector('.slide.active'), b = s.getBoundingClientRect();
        const clip = (r) => Math.max(0, Math.min(r.right, b.right) - Math.max(r.left, b.left)) * Math.max(0, Math.min(r.bottom, b.bottom) - Math.max(r.top, b.top));
        return { role: s.dataset.role || null, layout: s.dataset.layout || null, area: b.width * b.height, x: b.left, y: b.top, w: b.width, h: b.height,
          images: [...s.querySelectorAll('img')].map(i => ({ source: i.dataset.source || 'unlabelled', area: Math.round(clip(i.getBoundingClientRect())) })).filter(i => i.area > 0) };
      });
      const emptyRatio = await probe.evaluate(async ({ b64, box, scale }) => {
        const img = new Image(); img.src = 'data:image/png;base64,' + b64; await img.decode();
        const c = document.createElement('canvas'); c.width = img.width; c.height = img.height; const g = c.getContext('2d'); g.drawImage(img, 0, 0);
        const cell = Math.round(40 * scale), x0 = Math.round(box.x * scale), y0 = Math.round(box.y * scale), w = Math.round(box.w * scale), h = Math.round(box.h * scale);
        let empty = 0, all = 0;
        for (let y = y0; y + cell <= y0 + h; y += cell) for (let x = x0; x + cell <= x0 + w; x += cell) {
          const d = g.getImageData(x, y, cell, cell).data; let s = 0, s2 = 0; const n = d.length / 4;
          for (let i = 0; i < d.length; i += 4) { const l = 0.2126 * d[i] + 0.7152 * d[i + 1] + 0.0722 * d[i + 2]; s += l; s2 += l * l; }
          const sd = Math.sqrt(Math.max(0, s2 / n - (s / n) ** 2)); all++; if (sd < 3) empty++;
        }
        return all ? +(empty / all).toFixed(3) : 0;
      }, { b64: png.toString('base64'), box, scale });
      measures.push({ slide: k, role: box.role, layout: box.layout, emptyRatio, area: Math.round(box.area), images: box.images });
      report.push({ slide: k, overflow: m.overflow, ...(m.broken.length ? { broken: m.broken } : {}), ...(scale !== 1 ? { scale } : {}) });
      console.log('[deck] shot', p, m.overflow ? `⚠ overflow(${m.overflow})` : '', m.broken.length ? `⚠ image not loaded: ${m.broken.join(', ')}` : '');
    }
    writeFileSync(join(out, 'shots.json'), JSON.stringify(report, null, 2));
    const qa = { measures, static: staticQa(readFileSync(index, 'utf-8'), qaInputs()), shot: shotQa(measures) };
    writeFileSync(join(out, 'deck-qa.json'), JSON.stringify(qa, null, 2));
    const found = [...qa.static.errors, ...qa.shot.errors];
    console.log(`[deck] deck-qa: ${found.length} error(s), ${qa.static.warnings.length} warning(s) → ${join(out, 'deck-qa.json')} (run --check before the gate)`);
  }
  if (argv.includes('--pdf')) {
    await page.goto(url.replace(/#.*$/, '') + '?print', { waitUntil: 'networkidle' });
    await page.pdf({ path: join(root, 'deck.pdf'), width: '1920px', height: '1080px', printBackground: true });
    console.log('[deck] pdf →', join(root, 'deck.pdf'));
  }
  await browser.close();
}

if (checking) {
  const html = readFileSync(index, 'utf-8');
  const st = staticQa(html, qaInputs());
  const qaFile = join(root, 'shots', 'deck-qa.json');
  let measures = null;
  try { measures = JSON.parse(readFileSync(qaFile, 'utf-8')).measures; } catch {}
  const sq = measures ? shotQa(measures) : { errors: [{ code: 'DECK_NOT_SHOT', slide: null, message: 'no shots/deck-qa.json: run --shoot, look at every slide, then --check' }], warnings: [] };
  const errs = [...st.errors, ...sq.errors], warns = [...st.warnings, ...sq.warnings];
  for (const e of errs) console.log(`ERROR [${e.code}]${e.slide ? ` slide ${e.slide}` : ''}: ${e.message}`);
  for (const w of warns) console.log(`WARN  [${w.code}]${w.slide ? ` slide ${w.slide}` : ''}: ${w.message}`);
  console.log(errs.length ? `[deck] check FAIL: ${errs.length} error(s), ${warns.length} warning(s)` : `[deck] check PASS: ${warns.length} warning(s)`);
  process.exit(errs.length ? 1 : 0);
}
