#!/usr/bin/env node
// test-kit.mjs: T6 RITE test kit and standard scales (references/rite-test.md).
//
//   node test-kit.mjs build <project> [--route <dir>]   03-audit/test-kit/: tasks.json (from 04b-frame/flows.json),
//                                                       SCREENER.md, MODERATOR.md, rite-log.json (only when missing)
//   node test-kit.mjs lint <project> [--json]           kit, R9 task lint, rite-log.json, usability-test findings
//   node test-kit.mjs score <project> [--json]          results.json: completion, SEQ, first click, UMUX-Lite
//
// The route defaults to the kit's route, then 05-concepts/selection.json "chosen". Prompts and first-click targets are
// kept across rebuilds and never generated. Without real sessions score writes NOT_EXECUTED; nothing is invented.
// Exit: 0 ok · 1 usage · 2 lint errors.
import { isMain } from '../../../scripts/lib/is-main.mjs';
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { buildKit, lintProject, summarise, findingDrafts, screenerMarkdown, moderatorMarkdown, emptyLog } from './lib/test-kit.mjs';

const readJson = (p) => (existsSync(p) ? JSON.parse(readFileSync(p, 'utf-8')) : null);
const write = (p, s) => writeFileSync(p, typeof s === 'string' ? s : JSON.stringify(s, null, 2) + '\n');

export function build(proj, { route = null } = {}) {
  const dir = join(proj, '03-audit', 'test-kit');
  const flows = readJson(join(proj, '04b-frame', 'flows.json'));
  if (!flows) throw new Error(`no ${join(proj, '04b-frame', 'flows.json')}; tasks come from flows.json`);
  const previous = readJson(join(dir, 'tasks.json'));
  const sel = readJson(join(proj, '05-concepts', 'selection.json'));
  const chosen = (sel?.routes || []).find(r => r.id === sel?.chosen)?.dir ?? null;
  const r = route ?? previous?.route ?? chosen;
  const htmlPath = r ? join(proj, '05-concepts', r, 'prototype', 'index.html') : null;
  const html = htmlPath && existsSync(htmlPath) ? readFileSync(htmlPath, 'utf-8') : null;
  const recallDir = r ? join('05-concepts', r, 'tests', 'recall') : null;
  const kit = buildKit(flows, { route: r, html, ia: readJson(join(proj, '04b-frame', 'ia.json')), previous, log: readJson(join(dir, 'rite-log.json')),
    recall: recallDir && existsSync(join(proj, recallDir, 'tasks.json')) ? `${recallDir}/` : null });
  const brief = readJson(join(proj, '00-brief', 'brief.json'));
  mkdirSync(dir, { recursive: true });
  write(join(dir, 'tasks.json'), kit);
  write(join(dir, 'SCREENER.md'), screenerMarkdown(kit, { brief, flows }));
  write(join(dir, 'MODERATOR.md'), moderatorMarkdown(kit, { brief }));
  if (!existsSync(join(dir, 'rite-log.json'))) write(join(dir, 'rite-log.json'), emptyLog());
  return { dir, kit };
}

export function score(proj) {
  const dir = join(proj, '03-audit', 'test-kit');
  const log = readJson(join(dir, 'rite-log.json')), kit = readJson(join(dir, 'tasks.json'));
  const r = { source: '03-audit/test-kit/rite-log.json', ...summarise(log, kit) };
  write(join(dir, 'results.json'), r);
  const drafts = findingDrafts(log);
  write(join(dir, 'findings.draft.json'), drafts);
  return { ...r, drafts: drafts.length };
}

function main(argv) {
  const [cmd, p] = argv;
  const opt = (k) => { const i = argv.indexOf(k); return i >= 0 ? argv[i + 1] : null; };
  if (!['build', 'lint', 'score'].includes(cmd) || !p) { console.error('usage: test-kit.mjs build|lint|score <project> [--route <dir>] [--json]'); return 1; }
  const proj = resolve(p);
  if (cmd === 'build') {
    let res; try { res = build(proj, { route: opt('--route') }); } catch (e) { console.error(e.message); return 1; }
    console.log(`[test-kit] wrote ${res.dir} (${res.kit.tasks.length} task(s), route ${res.kit.route ?? 'none'})`);
  }
  const l = lintProject(proj);
  if (cmd === 'score' && !l.present) l.errors.push('test kit missing (run test-kit.mjs build)');
  if (cmd === 'score' && !l.errors.length) {
    const r = score(proj);
    if (argv.includes('--json')) console.log(JSON.stringify(r, null, 2));
    else console.log(`[test-kit] ${r.status} · ${r.participants} real participant(s), ${r.synthetic} synthetic pilot row(s)${r.drafts ? ` · ${r.drafts} finding draft(s)` : ''}`);
  }
  if (argv.includes('--json')) { if (cmd === 'lint' || l.errors.length) console.log(JSON.stringify(l, null, 2)); }
  else {
    l.errors.forEach(m => console.log('ERROR ' + m)); l.warnings.forEach(m => console.log('WARN  ' + m));
    console.log(`[test-kit] ${l.present ? '' : 'no 03-audit/test-kit/ · '}${l.errors.length} error(s), ${l.warnings.length} warning(s)`);
  }
  return l.errors.length ? 2 : 0;
}

if (isMain(import.meta.url)) process.exitCode = main(process.argv.slice(2));
