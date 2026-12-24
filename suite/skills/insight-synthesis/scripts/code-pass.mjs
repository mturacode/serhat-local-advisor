#!/usr/bin/env node
/**
 * insight-synthesis / code-pass.mjs — R8 two-pass coding with a blind human adjudicator (references/code-pass.md).
 * Two independent passes code the same items with the same codebook; Jaccard agreement is reported per item and
 * overall; the rows where they differ go, source-blinded, to a named human adjudicator. Agreement never accepts a
 * coding by itself. Rules: lib/code-pass.mjs (`check` is what cx-flow lint calls).
 *
 *   node code-pass.mjs items <project> [--theme-pass]   04-insight/evidence-matrix.csv -> code-pass/items.json
 *                                                        (--theme-pass: theme column -> pass-a.json, coder unrecorded)
 *   node code-pass.mjs compare <dir> [--json]            two pass-*.json -> agreement.json
 *   node code-pass.mjs table <dir>                       -> DISAGREEMENTS.md (no pass, coder, item id or source)
 *   node code-pass.mjs record <dir> --adjudicator "Ad Soyad" --row D1 --codes a,b [--note "..."]
 *   node code-pass.mjs check <dir> [--json]
 * <dir> is the code-pass folder or the project (then 04-insight/code-pass).
 * Exit: 0 ok · 1 warnings only (check) · 2 errors or refused · 3 usage
 */
import { isMain } from '../../../scripts/lib/is-main.mjs';
import { readFileSync, writeFileSync, existsSync, mkdirSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { load, check, compare, blindRows, renderTable, addDecision, fromMatrix, validateCodebook, validateItems, validatePass, checkPair, consentIssues, aiRefused, codebookDigest, itemsDigest, tableDigest, adjudicationStructureErrors, STALE_TABLE } from './lib/code-pass.mjs';

const USAGE = 'kullanım: code-pass.mjs items <proje> [--theme-pass] | compare <klasör> [--json] | table <klasör> | record <klasör> --adjudicator "Ad Soyad" --row D1 --codes a,b [--note ".."] | check <klasör> [--json]';
const folder = (p) => (existsSync(join(p, '04-insight', 'code-pass')) ? join(p, '04-insight', 'code-pass') : p);
const write = (f, s) => writeFileSync(f, s.endsWith('\n') ? s : s + '\n');
const opt = (argv, k) => { const i = argv.indexOf(k); return i >= 0 && i + 1 < argv.length ? argv[i + 1] : null; };

/** Load and validate two passes; returns { L, a, b } or { errors }. */
function ready(dir) {
  const L = load(dir);
  const errors = [...L.errors];
  if (!L.codebook) errors.push('codebook.json missing'); else errors.push(...validateCodebook(L.codebook));
  if (!L.items) errors.push('items.json missing'); else errors.push(...validateItems(L.items));
  if (errors.length) return { errors };
  if (L.passes.length !== 2) return { errors: [`${L.passes.length} pass-*.json file(s); compare needs exactly two`] };
  for (const p of L.passes) errors.push(...(p.error ? [`${p.file}: invalid JSON: ${p.error}`] : validatePass(p.json, L.codebook, L.items, p.file)));
  if (!errors.length) errors.push(...checkPair(L.passes[0], L.passes[1]).errors);
  if (!errors.length) { const c = consentIssues(dir, L.items, L.passes); errors.push(...c.errors, ...c.unreadable); for (const w of c.warnings) console.error(`UYARI ${w}`); } // no agreement, table or record from a breach or an unverifiable consent
  if (errors.length) return { errors };
  const [a, b] = L.passes;
  return { L, a, b };
}

export function main(argv) {
  const [cmd, target] = argv;
  if (!cmd || !target) { console.error(USAGE); return 3; }
  const fail = (errs) => { for (const e of errs) console.error(`HATA  ${e}`); return 2; };

  if (cmd === 'items') {
    const proj = resolve(target), dir = join(proj, '04-insight', 'code-pass');
    const csv = join(proj, '04-insight', 'evidence-matrix.csv');
    if (!existsSync(csv)) return fail([`${csv} yok`]);
    mkdirSync(dir, { recursive: true });
    const cb = existsSync(join(dir, 'codebook.json')) ? JSON.parse(readFileSync(join(dir, 'codebook.json'), 'utf-8')) : null;
    const m = fromMatrix(readFileSync(csv, 'utf-8'), cb);
    // Screener 7: before any coder sees the items, mark those a model may not read (aiConsent: false) or cannot be cleared
    const consent = aiRefused(dir);
    const refused = m.items.items.filter((it) => consent.refuses(it.source)).map((it) => it.id);
    if (refused.length || consent.unreadable.length) {
      m.items.modelCoding = { allowed: false, aiRefused: refused, unverifiable: consent.unreadable,
        note: 'Do not give this file to a model coder: both passes are coded by people (code-pass.md).' };
    }
    write(join(dir, 'items.json'), JSON.stringify(m.items, null, 2));
    console.log(`[code-pass] items.json: ${m.items.items.length} öğe (tema sütunu kodlayıcıya verilmez)`);
    if (refused.length) console.error(`UYARI ${refused.length} öğe AI işlemeyi reddeden katılımcılardan (${refused.join(', ')}): items.json bir modele verilmez, iki geçişi de insan kodlar`);
    for (const u of consent.unreadable) console.error(`UYARI AI onayı doğrulanamadı: ${u}; düzeltilene kadar items.json bir modele verilmez`);
    if (argv.includes('--theme-pass')) {
      if (!cb) return fail(['--theme-pass için önce codebook.json yazılmalı']);
      if (m.unmatched.length) return fail([`kod kitabında etiketi olmayan tema: ${m.unmatched.join(', ')}`]);
      const pass = {
        coder: { kind: 'unrecorded', name: 'evidence-matrix.csv tema sütunu', note: 'Temaları kimin yazdığı kayıtlı değil; model mi insan mı bilinmiyor.' },
        codebook: codebookDigest(cb), items: itemsDigest(m.items), codes: m.themeCodes,
      };
      write(join(dir, 'pass-a.json'), JSON.stringify(pass, null, 2));
      console.log('[code-pass] pass-a.json: tema sütunu, kodlayıcı türü unrecorded');
    }
    return m.items.modelCoding ? 1 : 0;
  }

  const dir = folder(resolve(target));
  if (!existsSync(dir)) return fail([`${dir} yok`]);

  if (cmd === 'compare') {
    const r = ready(dir); if (r.errors) return fail(r.errors);
    const ag = compare(r.L.codebook, r.L.items, [r.a.file, r.a.json], [r.b.file, r.b.json]);
    write(join(dir, 'agreement.json'), JSON.stringify(ag, null, 2));
    if (argv.includes('--json')) console.log(JSON.stringify(ag, null, 2));
    else {
      for (const p of ag.perItem.filter((x) => x.jaccard < 1)) console.log(`  ${p.id}  J=${p.jaccard}`);
      const o = ag.overall;
      console.log(`[code-pass] ortalama Jaccard ${o.meanJaccard} · havuz Jaccard ${o.pooledJaccard} · tam uyum ${o.fullAgreement}/${o.items} · ayrışan ${o.disagreements}`);
      console.log('[code-pass] uyum kabul ölçütü değildir: ayrışan satırlar adı yazılı insan hakeme gider (table)');
    }
    return 0;
  }

  if (cmd === 'table' || cmd === 'record') {
    const r = ready(dir); if (r.errors) return fail(r.errors);
    const { codebook, adjudication } = r.L;
    const rows = blindRows(r.L.items, r.a.json, r.b.json);
    const table = tableDigest(rows, codebook);
    if (adjudication != null && adjudication.table !== table) return fail([STALE_TABLE]);
    const malformed = adjudicationStructureErrors(adjudication);
    if (malformed.length) return fail(malformed);
    if (cmd === 'table') {
      write(join(dir, 'DISAGREEMENTS.md'), renderTable(rows, codebook, adjudication));
      console.log('[code-pass] DISAGREEMENTS.md: ' + rows.length + ' satır, kaynak ve geçiş gizli');
      return 0;
    }
    const adjudicator = opt(argv, '--adjudicator'), row = opt(argv, '--row'), codes = opt(argv, '--codes');
    if (!String(adjudicator || '').trim()) return fail(['hakemin adı yok: --adjudicator "Ad Soyad" (adı yazılı insan hakem)']);
    if (!row || codes == null) { console.error(USAGE); return 3; }
    try {
      const adj = addDecision(adjudication, { adjudicator, row, codes: codes.split(',').map((s) => s.trim()).filter(Boolean), note: opt(argv, '--note'), at: new Date().toISOString() },
        { rows, codebook, table });
      write(join(dir, 'adjudication.json'), JSON.stringify(adj, null, 2));
      write(join(dir, 'DISAGREEMENTS.md'), renderTable(rows, codebook, adj));
      console.log('[code-pass] ' + row + ' kaydedildi (' + adj.adjudicator.name + '); karar verilen ' + adj.decisions.length + '/' + rows.length);
      return 0;
    } catch (e) { return fail([e.message]); }
  }

  if (cmd === 'check') {
    const r = check(dir);
    if (argv.includes('--json')) console.log(JSON.stringify(r, null, 2));
    else {
      r.errors.forEach((e) => console.log(`HATA  ${e}`));
      r.warnings.forEach((w) => console.log(`uyarı ${w}`));
      const s = r.summary;
      if (s) console.log(`[code-pass] kod kitabı ${s.codebook} · ${s.items} öğe (${s.itemDigest}) · ${s.passes} geçiş${s.rows != null ? ` · ortalama Jaccard ${s.meanJaccard} · ayrışan ${s.rows} · karar ${s.decided}` : ''} · ${r.errors.length} hata, ${r.warnings.length} uyarı`);
    }
    return r.errors.length ? 2 : r.warnings.length ? 1 : 0;
  }

  console.error(USAGE);
  return 3;
}

if (isMain(import.meta.url)) process.exitCode = main(process.argv.slice(2));
