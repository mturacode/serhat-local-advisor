#!/usr/bin/env node
/**
 * cx-audit / a11y-retest.mjs — verified accessibility repair (R10).
 *
 * Usage:
 *   node a11y-retest.mjs <before/a11y.json> <after/a11y.json> --rule <axe-rule>
 *        [--selector <css>] [--url <fragment>] [--viewport desktop|mobile] [--threshold 0.10]
 *        [--out <dir>] [--findings <findings.json> --id <finding id>]
 *
 * Both scans come from a11y-scan.mjs with --dom, on the same URLs. The repair passes only when the target
 * violation is gone, no new violation appeared, and the DOM structure changed less than the threshold.
 *
 * Writes (with --out): <dir>/retest.json (entries: latest attempt per target; history: earlier attempts) and
 * <dir>/RETEST.md.
 * With --findings and --id: sets that finding's retestResult; PASS → status fixed-and-retested,
 * FAIL → status open. The agent never marks a repair fixed by hand.
 *
 * Exit: 0 PASS, 1 FAIL, 2 usage or unreadable input.
 */
import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { join, resolve, relative } from 'node:path';
import { evaluate, renderMarkdown, renderHistory } from './lib/retest.mjs';

const argv = process.argv.slice(2);
const flag = (n, d = null) => (argv.includes('--' + n) ? argv[argv.indexOf('--' + n) + 1] : d);
const valued = new Set(['--rule', '--selector', '--url', '--viewport', '--threshold', '--out', '--findings', '--id']);
const pos = argv.filter((a, i) => !a.startsWith('--') && !valued.has(argv[i - 1]));
const usage = (m) => { console.error(`[retest] ${m}\nUsage: node a11y-retest.mjs <before.json> <after.json> --rule <id> [--selector css] [--url frag] [--viewport v] [--threshold 0.10] [--out dir] [--findings f.json --id ID]`); process.exit(2); };

if (pos.length < 2) usage('two scan files are required');
const rule = flag('rule'); if (!rule) usage('--rule is required');
const threshold = Number(flag('threshold', '0.10'));
if (!(threshold > 0 && threshold <= 1)) usage('--threshold must be in (0, 1]');
const readScan = (p) => { try { const j = JSON.parse(readFileSync(p, 'utf-8')); if (!Array.isArray(j.results)) throw new Error('no results[]'); return j; } catch (e) { usage(`cannot read ${p}: ${e.message}`); } };
const [bp, ap] = pos.map(p => resolve(p));
const before = readScan(bp); const after = readScan(ap);
const target = { rule, ...(flag('selector') && { selector: flag('selector') }), ...(flag('url') && { url: flag('url') }), ...(flag('viewport') && { viewport: flag('viewport') }) };

const r = evaluate(before, after, target, { threshold });
const at = new Date().toISOString();
const entry = { at, ...r, beforeScan: { file: relative(process.cwd(), bp), at: before.at }, afterScan: { file: relative(process.cwd(), ap), at: after.at } };

console.log(`[retest] ${r.verdict} ${rule}${target.selector ? ' ' + target.selector : ''} · hedef kapandı: ${r.targetClosed ? 'evet' : 'hayır'} · yeni ihlal: ${r.newViolations.length} · DOM farkı en çok ${r.domMax}`);
for (const why of r.reasons) console.log(`  - ${why}`);

if (flag('out')) {
  const out = resolve(flag('out')); mkdirSync(out, { recursive: true });
  const f = join(out, 'retest.json');
  const prev = existsSync(f) ? JSON.parse(readFileSync(f, 'utf-8')) : { entries: [] };
  const same = (e) => JSON.stringify(e.target) === JSON.stringify(target);
  // the latest attempt per target is the verdict; earlier attempts stay in history (a FAIL is evidence too)
  prev.history = [...(prev.history || []), ...(prev.entries || []).filter(same)];
  prev.entries = [...(prev.entries || []).filter(e => !same(e)), entry];
  writeFileSync(f, JSON.stringify(prev, null, 2) + '\n');
  writeFileSync(join(out, 'RETEST.md'), renderMarkdown(prev.entries) + renderHistory(prev.history));
  console.log(`[retest] → ${relative(process.cwd(), f)}`);
}

if (flag('findings')) {
  const id = flag('id'); if (!id) usage('--findings needs --id');
  const fp = resolve(flag('findings'));
  const fd = JSON.parse(readFileSync(fp, 'utf-8'));
  const list = Array.isArray(fd) ? fd : fd.findings;
  const f = (list || []).find(x => x.id === id);
  if (!f) usage(`finding ${id} not found in ${fp}`);
  f.retestResult = { verdict: r.verdict, at, rule, ...(target.selector && { selector: target.selector }), domMax: r.domMax, threshold, reasons: r.reasons };
  f.status = r.verdict === 'PASS' ? 'fixed-and-retested' : 'open';
  writeFileSync(fp, JSON.stringify(fd, null, 2) + '\n');
  console.log(`[retest] ${id}.status → ${f.status}`);
}
process.exit(r.verdict === 'PASS' ? 0 : 1);
