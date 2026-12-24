#!/usr/bin/env node
// provenance.mjs: R16 provenance ledger and visible label check (references/provenance.md).
//
//   node provenance.mjs scan <project>            visuals and agent-draft labels not yet in <project>/provenance.json
//   node provenance.mjs add <project> <path|dir>... --source capture|generated|procedural|client|stock|human
//        [--tool T] [--model M|unknown] [--human-edit true|false|unknown] [--depicts person,place,event] [--label "..."]
//        [--date YYYY-MM-DD] [--by NAME] [--note "..."]     records files (a folder adds every visual under it)
//   node provenance.mjs drafts <project>          records every agent-draft label found (path, label, date)
//   node provenance.mjs review <project> <path> --by "Name"   a person read the draft; the label may then go
//   node provenance.mjs check <project> [--json]  exit 2 on errors
//
// It records what the caller states. It never guesses a model, a person or an edit: humanEdit defaults to "unknown".
import { isMain } from '../../../scripts/lib/is-main.mjs';
import { readFileSync, writeFileSync, existsSync, statSync } from 'node:fs';
import { join, resolve, relative } from 'node:path';
import { fileURLToPath } from 'node:url';
import { LEDGER, SOURCES, findVisuals, findDraftLabels, check, entriesFor, deckCopyFrom } from './lib/provenance.mjs';

const today = () => new Date().toISOString().slice(0, 10);
export const load = (proj) => { const f = join(proj, LEDGER); return existsSync(f) ? JSON.parse(readFileSync(f, 'utf-8')) : null; };
const save = (proj, l) => writeFileSync(join(proj, LEDGER), JSON.stringify(l, null, 2) + '\n');
const fresh = () => ({ version: 1, note: 'R16 provenance ledger: client-deck/references/provenance.md', assets: [], drafts: [] });

/** For cx-flow lint: findings of one stage folder. Returns null when the project has no ledger. */
export function lintStage(proj, dir) {
  const l = load(proj), vis = findVisuals(proj), drafts = findDraftLabels(proj);
  const inDir = (p) => p === dir || p.startsWith(dir + '/');
  if (!l) {
    const n = vis.filter(inDir).length;
    return { errors: [], warnings: n ? [`${n} visual(s) without provenance.json; run client-deck/scripts/provenance.mjs scan`] : [] };
  }
  const r = check(proj, l, { visuals: vis, drafts });
  const pick = (xs) => xs.filter(x => inDir(x.path)).map(x => `${x.path.slice(dir.length + 1)}: ${x.msg}`);
  return { errors: pick(r.errors), warnings: pick(r.warnings) };
}

function main(argv) {
  const [cmd, target, ...rest] = argv;
  const opt = (k) => { const i = rest.indexOf(k); return i >= 0 ? rest[i + 1] : null; };
  if (!cmd || !target) { console.error('usage: provenance.mjs scan|add|drafts|review|check <project> …'); return 2; }
  const proj = resolve(target);
  const l = load(proj);
  if (cmd === 'scan') {
    const have = new Set((l?.assets || []).map(a => a.path)), dh = new Set((l?.drafts || []).map(d => d.path));
    const vis = findVisuals(proj).filter(v => !have.has(v)), dr = findDraftLabels(proj).filter(d => !dh.has(d.path));
    console.log(`${vis.length} visual(s) not recorded`); vis.forEach(v => console.log('  ' + v));
    console.log(`${dr.length} agent-draft label(s) not recorded`); dr.forEach(d => console.log(`  ${d.path}:${d.line} "${d.label}"`));
    return 0;
  }
  if (cmd === 'add') {
    const source = opt('--source');
    if (!SOURCES.includes(source)) { console.error(`--source must be one of ${SOURCES.join(', ')}`); return 2; }
    const values = new Set(['--source', '--tool', '--model', '--human-edit', '--depicts', '--label', '--date', '--by', '--note'].map(opt).filter(Boolean));
    const all = findVisuals(proj);
    const paths = [...new Set(rest.filter(a => !a.startsWith('--') && !values.has(a)).flatMap(a => {
      const p = relative(proj, resolve(proj, a)).split(/[\\/]/).join('/');
      return existsSync(join(proj, p)) && statSync(join(proj, p)).isDirectory() ? all.filter(v => v.startsWith(p + '/')) : [p];
    }))];
    const he = opt('--human-edit');
    const ledger = l || fresh();
    const have = new Set(ledger.assets.map(a => a.path));
    const add = entriesFor(proj, paths.filter(p => !have.has(p)), {
      source, tool: opt('--tool'), model: opt('--model'), date: opt('--date') || today(), by: opt('--by'), note: opt('--note'), label: opt('--label'),
      humanEdit: he == null ? 'unknown' : he === 'true' ? true : he === 'false' ? false : 'unknown',
      depicts: opt('--depicts') ? opt('--depicts').split(',').map(s => s.trim()) : [],
      from: (p) => { const f = deckCopyFrom(proj, p); return f && existsSync(join(proj, f)) ? f : null; },
    });
    ledger.assets.push(...add); ledger.assets.sort((a, b) => a.path.localeCompare(b.path));
    save(proj, ledger); console.log(`added ${add.length}, skipped ${paths.length - add.length} already recorded`);
    return 0;
  }
  if (cmd === 'drafts') {
    const ledger = l || fresh(); ledger.drafts ||= [];
    const have = new Set(ledger.drafts.map(d => d.path));
    const add = findDraftLabels(proj).filter(d => !have.has(d.path)).map(d => ({ path: d.path, label: d.label, date: today(), reviewedBy: null }));
    ledger.drafts.push(...add); ledger.drafts.sort((a, b) => a.path.localeCompare(b.path));
    save(proj, ledger); console.log(`recorded ${add.length} agent-draft label(s)`);
    return 0;
  }
  if (cmd === 'review') {
    const p = rest[0], by = opt('--by');
    const d = l?.drafts?.find(x => x.path === p);
    if (!d || !by) { console.error('usage: review <project> <draft path> --by "Name" (path must be in drafts)'); return 2; }
    const r = check(proj, { assets: [], drafts: [{ ...d, reviewedBy: by }] }, { visuals: [], drafts: [] });
    if (r.errors.some(e => /is a tool/.test(e.msg))) { console.error(r.errors[0].msg); return 2; }
    d.reviewedBy = by; d.reviewedAt = today(); save(proj, l); console.log(`${p}: reviewed by ${by}`);
    return 0;
  }
  if (cmd === 'check') {
    if (!l) { console.error(`${LEDGER} missing in ${proj}`); return 2; }
    const r = check(proj, l);
    if (rest.includes('--json')) console.log(JSON.stringify(r, null, 2));
    else {
      console.log(`${l.assets.length} visual(s), ${(l.drafts || []).length} draft(s): ${r.errors.length} error(s), ${r.warnings.length} warning(s)`);
      r.errors.forEach(e => console.log(`  ERROR ${e.path}: ${e.msg}`)); r.warnings.forEach(w => console.log(`  WARN  ${w.path}: ${w.msg}`));
    }
    return r.errors.length ? 2 : 0;
  }
  console.error(`unknown command ${cmd}`); return 2;
}

if (isMain(import.meta.url)) process.exitCode = main(process.argv.slice(2));
