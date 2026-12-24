#!/usr/bin/env node
/**
 * cx-flow / doc-lint.mjs — instruction lint (R13): paths, scripts, flags and tokens in instruction files must exist.
 *
 * Usage:
 *   node doc-lint.mjs [<repo-root>] [--files a.md,b.md] [--json]
 *
 * Default files: AGENTS.md, TRIGGERS.md, HANDOFF.md at the root and every plugins/<p>/skills/<s>/SKILL.md.
 * Relative paths resolve from the document's folder, its skill folder, the plugin root, the plugin's skills/ and
 * the repo root. Placeholders and project outputs are skipped (see lib/doc-refs.mjs).
 *
 * Exit: 0 clean, 1 unresolved references, 2 usage.
 */
import { readFileSync, existsSync, readdirSync, statSync } from 'node:fs';
import { join, resolve, relative, dirname, basename, sep } from 'node:path';
import { fileURLToPath } from 'node:url';
import { extractRefs, resolveRefs, tokenNames } from './lib/doc-refs.mjs';

const argv = process.argv.slice(2);
const flag = (n, d = null) => (argv.includes('--' + n) ? argv[argv.indexOf('--' + n) + 1] : d);
const here = dirname(fileURLToPath(import.meta.url));
const pos = argv.filter((a, i) => !a.startsWith('--') && argv[i - 1] !== '--files');
const root = resolve(pos[0] || join(here, '../../../../..'));
if (!existsSync(root) || !statSync(root).isDirectory()) { console.error(`[doc-lint] not a directory: ${root}`); process.exit(2); }

// file index (no git dependency: user installs may not be a checkout)
const all = [];
const walk = (d) => {
  for (const e of readdirSync(d, { withFileTypes: true })) {
    if (['node_modules', '.git', 'storybook-static', 'dist'].includes(e.name)) continue;
    const p = join(d, e.name);
    if (e.isDirectory()) walk(p); else all.push(relative(root, p).split(sep).join('/'));
  }
};
walk(root);
const files = new Set(all);
const dirs = new Set(all.flatMap(f => f.split('/').slice(0, -1).map((_, i, a) => a.slice(0, i + 1).join('/'))));
const byName = new Map();
for (const f of all) { const n = basename(f); (byName.get(n) || byName.set(n, []).get(n)).push(f); }

const docs = flag('files') ? flag('files').split(',').map(f => relative(root, resolve(root, f)).split(sep).join('/'))
  : [...['AGENTS.md', 'TRIGGERS.md', 'HANDOFF.md'].filter(f => files.has(f)), ...all.filter(f => /^plugins\/[^/]+\/skills\/[^/]+\/SKILL\.md$/.test(f)).sort()];

const tokens = new Set();
for (const f of all) if (/(prototype-starter\.html|tokens-css\.mjs|globals\.css)$/.test(f) && f.startsWith('plugins/')) for (const t of tokenNames(readFileSync(join(root, f), 'utf-8'))) tokens.add(t);

const norm = (p) => { const out = []; for (const s of p.split('/')) { if (s === '..') out.pop(); else if (s && s !== '.') out.push(s); } return out.join('/'); };
const report = [];
for (const doc of docs) {
  if (!files.has(doc)) { report.push({ doc, issues: [{ line: 0, kind: 'path', ref: doc, msg: `belge yok: ${doc}` }] }); continue; }
  const md = readFileSync(join(root, doc), 'utf-8');
  const d = dirname(doc) === '.' ? '' : dirname(doc);
  const plugin = doc.match(/^plugins\/[^/]+/)?.[0];
  const skill = doc.match(/^plugins\/[^/]+\/skills\/[^/]+/)?.[0];
  const bases = [...new Set([d, skill, plugin, plugin && `${plugin}/skills`, ...(!plugin ? all.filter(f => /^plugins\/[^/]+\/package\.json$/.test(f)).map(f => dirname(f)) : []), ...(!plugin ? all.filter(f => /^plugins\/[^/]+\/package\.json$/.test(f)).map(f => `${dirname(f)}/skills`) : []), ''].filter(x => x != null))];
  const isAny = (n) => files.has(n) || dirs.has(n);
  const ctx = {
    // exact under a base first; otherwise a repo path ending in it (skill-relative forms like concept-studio/scripts/x.mjs)
    candidates: (p) => {
      const exact = bases.map(b => norm(b ? `${b}/${p}` : p)).filter(isAny);
      if (exact.length) return [...new Set(exact)];
      const n = norm(p);
      return all.filter(f => f.endsWith('/' + n));
    },
    byName: (n) => byName.get(n) || [],
    readSource: (p) => (files.has(p) ? readFileSync(join(root, p), 'utf-8') : null),
    tokens,
  };
  const issues = resolveRefs(extractRefs(md), ctx);
  report.push({ doc, issues });
}

const bad = report.filter(r => r.issues.length);
if (argv.includes('--json')) console.log(JSON.stringify({ root, docs: docs.length, issues: bad.reduce((n, r) => n + r.issues.length, 0), report: bad }, null, 2));
else {
  for (const r of bad) for (const i of r.issues) console.log(`  ${r.doc}:${i.line}  ${i.kind.padEnd(6)} ${i.msg}`);
  console.log(`[doc-lint] ${docs.length} belge, ${bad.reduce((n, r) => n + r.issues.length, 0)} çözülemeyen başvuru`);
}
process.exit(bad.length ? 1 : 0);
