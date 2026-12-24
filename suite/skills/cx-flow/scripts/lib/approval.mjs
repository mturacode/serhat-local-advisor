// Approval scope: what exactly a human approved. On approve, cx.mjs hashes every file in the stage folder and
// stores the digest in manifest.json (approval.scope) plus the per-file list in approvals/<stage>.v<N>.json.
// lint compares the folder with that record and warns, by file, when something changed after approval.
import { readFileSync, readdirSync, statSync, existsSync } from 'node:fs';
import { join, relative, sep } from 'node:path';
import { createHash } from 'node:crypto';

// Build output, dependencies and files lint itself rewrites are not part of what was approved.
export const SCOPE_SKIP_DIRS = ['node_modules', 'storybook-static', '.git'];
export const SCOPE_SKIP_FILES = ['lint-report.json', '.DS_Store'];

const sha = (buf) => createHash('sha256').update(buf).digest('hex');

export function scopeFiles(dir) {
  const out = {};
  if (!existsSync(dir)) return out;
  const walk = (d) => {
    for (const name of readdirSync(d).sort()) {
      const p = join(d, name);
      const st = statSync(p);
      if (st.isDirectory()) { if (!SCOPE_SKIP_DIRS.includes(name)) walk(p); }
      else if (!SCOPE_SKIP_FILES.includes(name)) out[relative(dir, p).split(sep).join('/')] = sha(readFileSync(p));
    }
  };
  walk(dir);
  return out;
}

export const digest = (files) => sha(Object.keys(files).sort().map(k => `${k}\0${files[k]}\n`).join(''));

export function diffScope(before, after) {
  const added = Object.keys(after).filter(k => !(k in before)).sort();
  const removed = Object.keys(before).filter(k => !(k in after)).sort();
  const changed = Object.keys(after).filter(k => k in before && before[k] !== after[k]).sort();
  return { added, removed, changed, same: !added.length && !removed.length && !changed.length };
}

export function describeDiff(d, max = 5) {
  const parts = [['changed', d.changed], ['added', d.added], ['removed', d.removed]].filter(([, l]) => l.length)
    .map(([k, l]) => `${k} ${l.length}: ${l.slice(0, max).join(', ')}${l.length > max ? ', …' : ''}`);
  return parts.join('; ');
}
