#!/usr/bin/env node
/**
 * insight-synthesis / quote-check.mjs — R7 quote fidelity. Every quotation attributed to an [E#] in the research and
 * insight documents must appear verbatim in that item's stored source text (evidence.json `quote` / `excerpts`).
 * Rules: cx-flow/scripts/lib/quotes.mjs. cx-flow lint runs the same check (mismatch = error, no source = warning).
 *
 *   node quote-check.mjs <project> [--json]
 * Exit: 0 all verified · 1 unverifiable only · 2 a quote is not in its source · 3 usage / no evidence.json
 */
import { isMain } from '../../../scripts/lib/is-main.mjs';
import { readFileSync, existsSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { checkQuotes } from '../../cx-flow/scripts/lib/quotes.mjs';

export const FILES = ['02-research/MARKET.md', '02-research/COMPETITORS.md', '02-research/REPUTATION.md', '04-insight/TRUTH.md'];

export function check(project) {
  const evFile = join(project, '02-research', 'evidence.json');
  if (!existsSync(evFile)) return null;
  const ev = JSON.parse(readFileSync(evFile, 'utf-8'));
  const files = FILES.filter(f => existsSync(join(project, f))).map(f => ({ file: f, ...checkQuotes(readFileSync(join(project, f), 'utf-8'), ev) }));
  const sum = k => files.reduce((a, f) => a + (k === 'verified' ? f.verified : f[k].length), 0);
  return { tool: 'insight-synthesis/quote-check.mjs', files, verified: sum('verified'), mismatches: sum('mismatches'), unverifiable: sum('unverifiable') };
}

if (isMain(import.meta.url)) {
  const [proj, ...rest] = process.argv.slice(2);
  const r = proj ? check(resolve(proj)) : null;
  if (!r) { console.error('kullanım: quote-check.mjs <project> [--json] (02-research/evidence.json gerekli)'); process.exit(3); }
  if (rest.includes('--json')) console.log(JSON.stringify(r, null, 2));
  else {
    for (const f of r.files) {
      for (const q of f.mismatches) console.log(`HATA  ${f.file}:${q.line} "${q.quote}" ${q.ids.join(', ')} kaynak metninde yok`);
      for (const q of f.unverifiable) console.log(`uyarı ${f.file}:${q.line} "${q.quote}" ${q.ids.join(', ')} için saklı kaynak metni yok`);
    }
    console.log(`[quote-check] doğrulandı ${r.verified} · kaynakta yok ${r.mismatches} · doğrulanamadı ${r.unverifiable}`);
  }
  process.exit(r.mismatches ? 2 : r.unverifiable ? 1 : 0);
}
