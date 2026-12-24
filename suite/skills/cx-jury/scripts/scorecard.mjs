#!/usr/bin/env node
/**
 * cx-jury / scorecard.mjs — turns a critic's critic.json into a checked, weighted score card.
 *
 *   node scorecard.mjs <critic.json> --pack <evidenceDir> [--out scorecard.md] [--json] [--calibration file]
 *   node scorecard.mjs bench <a/critic.json> <b/critic.json> ... [--out BENCHMARK.md]
 *   node scorecard.mjs diff <old/critic.json> <new/critic.json>
 *   node scorecard.mjs modes <project>/05-concepts [--json]      both modes, fresh critics, both cards cited
 *
 * What it does, and why it is a script rather than prose:
 *  - validates critic.json against schemas/scorecard.schema.json;
 *  - checks every cited evidence file exists in the pack (a score that cites a missing file is
 *    an invented score), and that cited files are in manifest.json when one exists;
 *  - computes the weighted overall itself (critics make arithmetic slips);
 *  - adds the jury estimate from calibration.json (orchestrator-only data), rounded to "about X.X",
 *    and never for developer areas or for an uncalibrated mode;
 *  - places the band (HM from 6.5, recent SOTD 7.2–7.6) on the estimate, not on the critic score.
 * Exit code 1 on any error; warnings print but do not fail.
 */
import { isMain } from '../../../scripts/lib/is-main.mjs';
import { readFileSync, writeFileSync, existsSync, readdirSync, statSync } from 'node:fs';
import { dirname, join, resolve, basename } from 'node:path';
import { fileURLToPath } from 'node:url';
import { validate } from '../../cx-flow/scripts/lib/schema.mjs';

const here = dirname(fileURLToPath(import.meta.url));
const PLUGIN = resolve(here, '../../..');

export const RUBRICS = {
  craft: {
    label: 'Craft (Awwwards criteria)',
    weights: { design: 0.4, usability: 0.3, creativity: 0.2, content: 0.1 },
    names: { design: 'Design', usability: 'Usability', creativity: 'Creativity', content: 'Content' },
    dev: ['semantics', 'animations', 'accessibility', 'wpo', 'responsive', 'markup'],
    devNames: { semantics: 'Semantics/SEO', animations: 'Animations/Transitions', accessibility: 'Accessibility', wpo: 'WPO', responsive: 'Responsive', markup: 'Markup/Meta-data' },
  },
  cx: {
    label: 'CX (transactional)',
    weights: { task: 0.3, clarity: 0.2, trust: 0.15, accessibility: 0.15, performance: 0.1, content: 0.1 },
    names: { task: 'Task success', clarity: 'Clarity & orientation', trust: 'Trust & reassurance', accessibility: 'Accessibility', performance: 'Performance', content: 'Content & microcopy' },
    dev: [],
    devNames: {},
  },
};

export const BANDS = [
  { min: 7.2, label: 'Site of the Day range (7.2 and up; recent winners 7.2–7.6)' },
  { min: 6.5, label: 'Honorable Mention range (6.5 to 7.1)' },
  { min: -Infinity, label: 'below Honorable Mention (under 6.5)' },
];

const round = (n, d = 2) => Math.round(n * 10 ** d) / 10 ** d;
export const band = (estimate) => BANDS.find(b => estimate >= b.min).label;

export function weighted(mode, scores) {
  const w = RUBRICS[mode].weights;
  let sum = 0;
  for (const [k, wt] of Object.entries(w)) sum += wt * (scores[k]?.score ?? NaN);
  return round(sum);
}

export function loadCalibration(file = join(here, '../references/calibration.json')) {
  return JSON.parse(readFileSync(file, 'utf-8'));
}

/** Returns { errors, warnings, overall, estimate, band } without writing anything. */
export function check(critic, { pack, calibration } = {}) {
  const errors = [], warnings = [];
  const schema = JSON.parse(readFileSync(join(PLUGIN, 'schemas/scorecard.schema.json'), 'utf-8'));
  for (const e of validate(critic, schema)) errors.push(`${e.path}: ${e.message}`);
  if (errors.length) return { errors, warnings };
  const R = RUBRICS[critic.mode];
  for (const k of Object.keys(R.weights)) if (!critic.scores[k]) errors.push(`scores.${k}: missing (${critic.mode} rubric needs ${Object.keys(R.weights).join(', ')})`);
  for (const k of Object.keys(critic.scores)) if (!(k in R.weights)) warnings.push(`scores.${k}: not in the ${critic.mode} rubric; ignored in the overall`);
  for (const k of R.dev) if (!critic.dev?.[k]) warnings.push(`dev.${k}: developer area not scored`);
  const all = [...Object.entries(critic.scores), ...Object.entries(critic.dev || {})];
  for (const [k, s] of all) {
    if ((s.score * 2) % 1 !== 0) warnings.push(`${k}: score ${s.score} is not on the 0.5 step scale`);
    if (s.score > 6 && s.evidence.length < 2) warnings.push(`${k}: ${s.score} is above the start-at-6 line on one piece of evidence; points above 6 should be earned by more than one file`);
  }
  if (pack) {
    let manifest = null;
    const mf = join(pack, 'manifest.json');
    if (existsSync(mf)) manifest = new Set(JSON.parse(readFileSync(mf, 'utf-8')).files.map(f => f.path));
    else warnings.push('no manifest.json in the pack; run pack.mjs so evidence is hashed');
    const cited = [...all.flatMap(([k, s]) => s.evidence.map(e => [k, e.file])), ...critic.fixes.map((f, i) => [`fixes[${i}]`, f.evidence])];
    for (const [k, ref] of cited) {
      const file = ref.split('#')[0].trim();
      if (!/[./]/.test(file)) continue; // a bare field name, e.g. "audit FAIL count"
      if (!existsSync(join(pack, file))) errors.push(`${k}: cites ${file}, which is not in the evidence pack`);
      else if (manifest && !manifest.has(file)) warnings.push(`${k}: ${file} exists but is not in manifest.json (added after packing?)`);
    }
  } else warnings.push('no --pack given; evidence paths were not checked');
  const overall = weighted(critic.mode, critic.scores);
  if (Number.isNaN(overall)) return { errors, warnings };
  const cal = (calibration || loadCalibration())[critic.mode];
  let estimate = null;
  if (cal?.offset != null) estimate = round(overall + cal.offset, 1);
  if (!critic.independent) warnings.push('self-score: not independent; say so on the card and prefer a fresh critic');
  return { errors, warnings, overall, estimate, band: estimate != null ? band(estimate) : null, basis: cal?.basis };
}

/**
 * Concept routes are judged in BOTH modes (SKILL.md "Modes"): for every route folder (A-…, B-…, C-…) under
 * 05-concepts there is a `cx` and a `craft` critic.json under <route>/jury/<pass>/, each independent and each from a
 * different critic (`critic` id, unique across the whole concept jury), each with its scorecard.md, and CONCEPTS.md
 * cites both cards. A cx card alone rewards the safest route; a craft card alone ignores the task.
 */
export function checkConceptJury(conceptsDir) {
  const errors = [], warnings = [];
  const isDir = (p) => existsSync(p) && statSync(p).isDirectory();
  const routes = isDir(conceptsDir) ? readdirSync(conceptsDir).filter(d => /^[A-Z]-/.test(d) && isDir(join(conceptsDir, d))).sort() : [];
  if (!routes.length) return { errors: [`no route folders (A-…) in ${conceptsDir}`], warnings, cards: [] };
  const cards = [];
  for (const r of routes) {
    const jury = join(conceptsDir, r, 'jury');
    const passes = isDir(jury) ? readdirSync(jury).filter(p => existsSync(join(jury, p, 'critic.json'))).sort() : [];
    for (const p of passes) {
      let c = null;
      try { c = JSON.parse(readFileSync(join(jury, p, 'critic.json'), 'utf-8')); } catch (e) { errors.push(`${r}/jury/${p}/critic.json: invalid JSON`); continue; }
      cards.push({ route: r, pass: p, mode: c.mode, critic: c.critic, independent: c.independent === true, card: `${r}/jury/${p}/scorecard.md` });
    }
    for (const mode of ['cx', 'craft']) {
      const mine = cards.filter(x => x.route === r && x.mode === mode);
      if (!mine.length) { errors.push(`${r}: no ${mode} jury card; concept routes run both cx and craft, each with a fresh critic`); continue; }
      if (!mine.some(x => x.independent)) errors.push(`${r}: the ${mode} card is a self-score; a fresh critic scores concept routes`);
      for (const x of mine) if (!existsSync(join(conceptsDir, x.card))) warnings.push(`${x.card} missing (run scorecard.mjs on ${r}/jury/${x.pass}/critic.json)`);
    }
  }
  const named = cards.filter(x => typeof x.critic === 'string' && x.critic.trim());
  for (const x of cards.filter(x => !named.includes(x))) errors.push(`${x.route}/jury/${x.pass}/critic.json: no "critic" id; give every fresh critic its own id so independence can be checked`);
  const seen = new Map();
  for (const x of named) {
    const k = x.critic.trim().toLowerCase();
    if (seen.has(k)) errors.push(`${x.route}/jury/${x.pass} and ${seen.get(k)} share critic "${x.critic}"; each card needs a fresh critic`);
    else seen.set(k, `${x.route}/jury/${x.pass}`);
  }
  const md = existsSync(join(conceptsDir, 'CONCEPTS.md')) ? readFileSync(join(conceptsDir, 'CONCEPTS.md'), 'utf-8') : null;
  if (md == null) warnings.push('no CONCEPTS.md yet; it must show both cards for every route');
  else for (const r of routes) for (const mode of ['cx', 'craft']) {
    const mine = cards.filter(x => x.route === r && x.mode === mode && x.independent);
    if (mine.length && !mine.some(x => md.includes(x.card))) errors.push(`CONCEPTS.md does not cite ${r}'s ${mode} card (${mine.map(x => x.card).join(' or ')}); show both cards`);
  }
  return { errors, warnings, cards };
}

const row = (name, s, w) => `| ${name}${w ? ` (${Math.round(w * 100)}%)` : ''} | ${s ? s.score : '–'} | ${s ? s.evidence.map(e => `\`${e.file}\` ${e.note}`).join('; ') : 'not scored'} |`;

export function render(critic, res) {
  const R = RUBRICS[critic.mode];
  const L = [];
  L.push(`# ${critic.site}: cx-jury score card${critic.pass ? ` (pass ${critic.pass})` : ''}`);
  L.push('');
  L.push(`${R.label}. ${critic.independent ? 'Independent blind critic' : 'Self-score, not independent'}, from ${critic.pages} page(s) on ${critic.date}.${critic.mode === 'craft' ? ' Estimate only; not affiliated with Awwwards.' : ''}`);
  L.push('');
  L.push(`**The idea, as the critic read it:** ${critic.idea}`);
  L.push(`**Critic overall: ${res.overall.toFixed(2)}** (${Object.entries(R.weights).map(([k, w]) => `${w} ${R.names[k]}`).join(' + ')}, strict scale, every category starts at 6)`);
  if (res.estimate != null) {
    L.push(`**Jury estimate: about ${res.estimate.toFixed(1)}** (critic + offset; ${res.basis})`);
    L.push(`**Band, from the estimate:** ${res.band}`);
  } else L.push(`**Jury estimate:** none. ${res.basis || 'This mode is uncalibrated.'}`);
  L.push('', '| Criterion | Score | Evidence |', '|---|---|---|');
  for (const [k, w] of Object.entries(R.weights)) L.push(row(R.names[k], critic.scores[k], w));
  if (R.dev.length) {
    L.push('', '| Developer area | Score | Evidence |', '|---|---|---|');
    for (const k of R.dev) L.push(row(R.devNames[k], critic.dev?.[k]));
    L.push('', 'Developer areas get no jury estimate: the measured gap there is too wide and uneven.');
  }
  L.push('', '## Fixes, most score first');
  const fixes = [...critic.fixes].sort((a, b) => (b.gain ?? 0) - (a.gain ?? 0));
  fixes.forEach((f, i) => L.push(`${i + 1}. [${f.area}] \`${f.evidence}\`: ${f.problem} → ${f.change}${f.gain ? ` (≈ +${f.gain})` : ''}`));
  if (critic.notScored?.length) L.push('', `Not scored (stills cannot show it): ${critic.notScored.join('; ')}.`);
  if (res.warnings.length) L.push('', '<details><summary>Checker warnings</summary>', '', ...res.warnings.map(w => `- ${w}`), '', '</details>');
  return L.join('\n') + '\n';
}

export function bench(critics) {
  const modes = new Set(critics.map(c => c.mode));
  if (modes.size > 1) throw new Error('benchmark needs one mode for every site');
  const mode = [...modes][0];
  const R = RUBRICS[mode];
  const res = critics.map(c => ({ c, overall: weighted(mode, c.scores) }));
  const L = [`# Benchmark (${R.label}), ${res.length} sites, same protocol, one fresh critic per site`, ''];
  L.push(`| Criterion | ${res.map(r => r.c.site).join(' | ')} |`, `|---|${res.map(() => '---').join('|')}|`);
  for (const k of Object.keys(R.weights)) {
    const vals = res.map(r => r.c.scores[k]?.score ?? null);
    const best = Math.max(...vals.filter(v => v != null));
    L.push(`| ${R.names[k]} | ${vals.map(v => (v === best ? `**${v}**` : v ?? '–')).join(' | ')} |`);
  }
  L.push(`| **Overall** | ${res.map(r => r.overall.toFixed(2)).join(' | ')} |`);
  for (const k of R.dev) L.push(`| ${R.devNames[k]} | ${res.map(r => r.c.dev?.[k]?.score ?? '–').join(' | ')} |`);
  const ranked = [...res].sort((a, b) => b.overall - a.overall);
  L.push('', `Leader: ${ranked[0].c.site} (${ranked[0].overall.toFixed(2)}). Gap from first to last: ${(ranked[0].overall - ranked.at(-1).overall).toFixed(2)}.`);
  L.push('', 'Differences under 0.5 on one criterion are within a single critic\'s noise; do not sell them as wins.');
  return L.join('\n') + '\n';
}

export function diff(a, b) {
  const R = RUBRICS[b.mode];
  const L = ['| Criterion | Before | After | Δ |', '|---|---|---|---|'];
  for (const k of [...Object.keys(R.weights), ...R.dev]) {
    const x = a.scores[k]?.score ?? a.dev?.[k]?.score, y = b.scores[k]?.score ?? b.dev?.[k]?.score;
    if (x == null && y == null) continue;
    L.push(`| ${R.names[k] || R.devNames[k]} | ${x ?? '–'} | ${y ?? '–'} | ${x != null && y != null ? (y - x >= 0 ? '+' : '') + round(y - x, 1) : ''} |`);
  }
  const o1 = weighted(a.mode, a.scores), o2 = weighted(b.mode, b.scores);
  L.push(`| **Overall** | ${o1.toFixed(2)} | ${o2.toFixed(2)} | ${(o2 - o1 >= 0 ? '+' : '') + round(o2 - o1, 2)} |`);
  return L.join('\n') + '\n';
}

if (isMain(import.meta.url)) {
  const argv = process.argv.slice(2);
  const opt = (k) => { const i = argv.indexOf(`--${k}`); return i > -1 ? argv[i + 1] : undefined; };
  const positional = argv.filter((a, i) => !a.startsWith('--') && !['--pack', '--out', '--calibration'].includes(argv[i - 1]));
  const read = (f) => JSON.parse(readFileSync(f, 'utf-8'));
  if (positional[0] === 'bench') {
    const md = bench(positional.slice(1).map(read));
    if (opt('out')) writeFileSync(opt('out'), md);
    process.stdout.write(md);
  } else if (positional[0] === 'modes') {
    const res = checkConceptJury(resolve(positional[1] || '.'));
    if (argv.includes('--json')) console.log(JSON.stringify(res, null, 2));
    else { for (const w of res.warnings) console.error(`WARN  ${w}`); for (const e of res.errors) console.error(`ERROR ${e}`); if (!res.errors.length) console.log(`[jury] both modes present: ${res.cards.length} card(s)`); }
    process.exit(res.errors.length ? 1 : 0);
  } else if (positional[0] === 'diff') {
    process.stdout.write(diff(read(positional[1]), read(positional[2])));
  } else if (positional[0]) {
    const critic = read(positional[0]);
    const pack = opt('pack') ? resolve(opt('pack')) : undefined;
    const res = check(critic, { pack, calibration: opt('calibration') ? read(opt('calibration')) : undefined });
    if (argv.includes('--json')) { console.log(JSON.stringify(res, null, 2)); process.exit(res.errors.length ? 1 : 0); }
    for (const w of res.warnings) console.error(`WARN  ${w}`);
    for (const e of res.errors) console.error(`ERROR ${e}`);
    if (res.errors.length) process.exit(1);
    const md = render(critic, res);
    writeFileSync(opt('out') || join(dirname(resolve(positional[0])), 'scorecard.md'), md);
    process.stdout.write(md);
  } else {
    console.error('usage: scorecard.mjs <critic.json> --pack <dir> [--out f] [--json] | bench <a.json> <b.json>... | diff <old.json> <new.json> | modes <05-concepts>');
    process.exit(1);
  }
}
