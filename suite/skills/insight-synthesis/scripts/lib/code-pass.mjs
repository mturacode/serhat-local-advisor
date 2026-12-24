// R8 two-pass coding with a blind human adjudicator (insight-synthesis/references/code-pass.md).
// Basis: "Agreement Is Not Quality" — two coders can agree and both be wrong, so agreement is reported but never
// accepts a coding by itself; the rows where the passes differ go, source-blinded, to a named human adjudicator.
//
// Folder <project>/04-insight/code-pass/:
//   codebook.json     { codes: [{ id, label, definition }], rules? }
//   items.json        { items: [{ id, text, source? }] }   source is never shown to the adjudicator
//   pass-<x>.json     exactly two: { coder: { kind, model?, name?, blind?, note? }, codebook: "<digest>", items: "<digest>", codes: { <item>: [code] } }
//                     kind: model (needs `model`) | human (needs `name`) | unrecorded (provenance unknown, warned)
//   agreement.json    `code-pass.mjs compare`: per-item and overall Jaccard, row key (blinded row -> item)
//   DISAGREEMENTS.md  `code-pass.mjs table`: the blinded table; no pass, coder, item id or source label in it
//   adjudication.json `code-pass.mjs record`: { adjudicator: { name, kind: 'human' }, table: "<digest>", decisions: [{ row, codes, note?, at }] }
import { aiConsentRefused } from '../../../cx-audit/scripts/lib/test-kit.mjs';
import { createHash } from 'node:crypto';
import { existsSync, readFileSync, readdirSync, realpathSync } from 'node:fs';
import { join } from 'node:path';

export const KINDS = ['model', 'human', 'unrecorded'];
export const NOT_EXECUTED = 'NOT EXECUTED';
const AGREE = /jaccard|kappa|κ|pabak|krippendorff|agreement|\buyum/i;
const ACCEPT = (l) => /kabul|accept|onay|\bgeçti\b|\bpassed\b|yeterli|sufficient/i.test(l) || /\bPASS\b/.test(l);
const NEGATED = /değil|olmaz|olamaz|sayılmaz|yerine geçmez|\bnot\b(?![*_]*:)|\bnever\b|n't\b/iu;  // 'not' glued to a colon is a Turkish note (Ek not:, **not**:)
const NOTE_LEAD = /^([^\p{L}]*)not\b/iu;  // a Turkish note as the first word of the line as written (Not 1), > Not, - Not -)
const negated = (t, lead) => NEGATED.test(lead ? t.replace(NOTE_LEAD, '$1') : t);  // lead: the person's own first word is 'not'
const ACCEPT_KEY = /^(accepted|acceptance|approved|passed|acceptIf|acceptWhen|minAgreement|agreementThreshold|threshold)$/i;
const THRESHOLD_KEY = /^(acceptIf|acceptWhen|minAgreement|agreementThreshold|threshold)$/i;

export const digest = (x) => 'sha256:' + createHash('sha256').update(JSON.stringify(x)).digest('hex').slice(0, 16);
// Preserve instruction order in arrays; ignore JSON object key order and item source metadata.
const canonical = (x) => Array.isArray(x) ? x.map(canonical) :
  x && typeof x === 'object' ? Object.fromEntries(Object.keys(x).sort().map(k => [k, canonical(x[k])])) : x;
export const codebookDigest = ({ codes, rules }) => digest(canonical({ codes, rules }));
export const itemsDigest = ({ items }) => digest(items.map(({ id, text }) => [id, text]).sort(([a], [b]) => a < b ? -1 : a > b ? 1 : 0));
export const tableDigest = (rows, codebook) => digest([rows, codebookDigest(codebook)]);
export const STALE_TABLE = 'adjudication.json: made on a different table; archive adjudication.json outside the code-pass folder, rerun table, then record new human decisions';

export function adjudicationStructureErrors(adj) {
  if (adj == null) return [];
  if (!Array.isArray(adj.decisions)) return ['adjudication.json: decisions must be an array'];
  return adj.decisions.flatMap((d, i) => typeof d?.row === 'string' && Array.isArray(d.codes) && d.codes.every(c => typeof c === 'string')
    ? [] : ['adjudication.json: decision ' + (i + 1) + ' needs a row and a "codes" list of code ids']);
}

const r3 = (x) => Math.round(x * 1000) / 1000;
const uniq = (xs) => [...new Set(xs)].sort();

/** Jaccard |A∩B| / |A∪B|; two empty sets agree (1). */
export function jaccard(a, b) {
  const A = new Set(a), B = new Set(b);
  const union = new Set([...A, ...B]).size;
  if (!union) return 1;
  return [...A].filter((x) => B.has(x)).length / union;
}

/** Errors of a codebook or an items file (null when it is fine to use). */
export function validateCodebook(cb) {
  if (!cb || typeof cb !== 'object' || !Array.isArray(cb.codes) || !cb.codes.length) return ['codebook.json: needs a non-empty "codes" array'];
  const ids = cb.codes.map((c) => c?.id);
  const errs = [];
  if (ids.some((id) => typeof id !== 'string' || !id)) errs.push('codebook.json: every code needs an "id"');
  for (const id of new Set(ids.filter((id, i) => ids.indexOf(id) !== i))) errs.push(`codebook.json: duplicate code "${id}"`);
  for (const c of cb.codes) if (c?.id && !String(c.definition || '').trim()) errs.push(`codebook.json: code "${c.id}" has no definition (both passes must code by the same written rule)`);
  return errs;
}

export function validateItems(it) {
  if (!it || typeof it !== 'object' || !Array.isArray(it.items) || !it.items.length) return ['items.json: needs a non-empty "items" array'];
  const ids = it.items.map((x) => x?.id);
  const errs = [];
  if (it.items.some((x) => typeof x?.id !== 'string' || !x.id || typeof x.text !== 'string' || !x.text.trim())) errs.push('items.json: every item needs "id" and "text"');
  for (const id of new Set(ids.filter((id, i) => ids.indexOf(id) !== i))) errs.push(`items.json: duplicate item "${id}"`);
  return errs;
}

/** Structural errors of one pass against the codebook and the items. */
export function validatePass(pass, codebook, items, file = 'pass') {
  const errs = [];
  if (!pass || typeof pass !== 'object' || Array.isArray(pass)) return [`${file}: not a JSON object`];
  const c = pass.coder;
  if (!c || typeof c !== 'object') errs.push(`${file}: "coder" missing; label the pass as model, human or unrecorded output`);
  else if (!KINDS.includes(c.kind)) errs.push(`${file}: coder.kind must be one of ${KINDS.join(', ')} (a model pass is labelled as model output)`);
  else if (c.kind === 'model' && !String(c.model || '').trim()) errs.push(`${file}: a model pass names its model in coder.model`);
  else if (c.kind === 'human' && !String(c.name || '').trim()) errs.push(`${file}: a human pass names its coder in coder.name`);
  if (pass.codebook !== codebookDigest(codebook)) errs.push(`${file}: coded with a different codebook (pass says ${pass.codebook || 'nothing'}, codebook.json is ${codebookDigest(codebook)}); both passes use the same codebook`);
  if (pass.items !== itemsDigest(items)) errs.push(file + ': coded with different or unverified item texts; recode the current items or verify the original inputs before migrating');
  const codes = pass.codes;
  if (!codes || typeof codes !== 'object' || Array.isArray(codes)) return [...errs, `${file}: "codes" must map every item id to a list of code ids`];
  const known = new Set(codebook.codes.map((x) => x.id));
  const itemIds = new Set(items.items.map((x) => x.id));
  for (const id of items.items.map((x) => x.id)) if (!(id in codes)) errs.push(`${file}: item ${id} is not coded (an empty list means "no code applies")`);
  for (const [id, list] of Object.entries(codes)) {
    if (!itemIds.has(id)) errs.push(`${file}: unknown item ${id}`);
    if (!Array.isArray(list) || list.some((x) => typeof x !== 'string')) { errs.push(`${file}: ${id} must be a list of code ids`); continue; }
    for (const code of list) if (!known.has(code)) errs.push(`${file}: ${id} uses code "${code}" that is not in the codebook`);
  }
  return errs;
}

/** Independence of two passes: the same coder twice is an error, the same model twice a warning. */
export function checkPair(a, b) {
  const errors = [], warnings = [];
  const same = (k) => a.json.coder?.[k] && a.json.coder[k] === b.json.coder?.[k];
  if (JSON.stringify(a.json.coder) === JSON.stringify(b.json.coder) || (a.json.coder?.kind === 'human' && same('name'))) errors.push(`${a.file} and ${b.file} have the same coder; two independent passes need two coders`);
  else if (a.json.coder?.kind === 'model' && same('model')) warnings.push(`${a.file} and ${b.file} come from the same model; agreement between two runs of one model is weak evidence`);
  return { errors, warnings };
}

/** Blinded rows: items where the passes differ, ordered by a hash of the item id (not by pass or source order). */
export function blindRows(items, a, b) {
  const order = (id) => createHash('sha256').update(String(id)).digest('hex');
  return items.items
    .map((it) => ({ it, A: uniq(a.codes[it.id] || []), B: uniq(b.codes[it.id] || []) }))
    .filter(({ A, B }) => jaccard(A, B) < 1)
    .sort((x, y) => order(x.it.id).localeCompare(order(y.it.id)))
    .map(({ it, A, B }, i) => ({
      row: `D${i + 1}`, item: it.id, text: it.text,
      agreed: A.filter((x) => B.includes(x)),
      disputed: uniq([...A, ...B]).filter((x) => !(A.includes(x) && B.includes(x))),
    }));
}

/**
 * Per code, Cohen's κ over items (code applied or not by each pass), with what κ needs beside it: prevalence (a rare
 * or near-universal code gives a low κ at high raw agreement, the kappa paradox), PABAK (2·po − 1) and the bias index.
 * κ is null when chance agreement is 1 (both passes applied, or skipped, the code everywhere). Never an acceptance rule.
 */
export function kappaPerCode(codebook, items, a, b) {
  const n = items.items.length;
  return codebook.codes.map(({ id }) => {
    let yy = 0, nn = 0, yn = 0, ny = 0;
    for (const it of items.items) {
      const A = (a.codes[it.id] || []).includes(id), B = (b.codes[it.id] || []).includes(id);
      if (A && B) yy++; else if (!A && !B) nn++; else if (A) yn++; else ny++;
    }
    const po = (yy + nn) / n, pa = (yy + yn) / n, pb = (yy + ny) / n, pe = pa * pb + (1 - pa) * (1 - pb);
    return { code: id, kappa: pe === 1 ? null : r3((po - pe) / (1 - pe)), observed: r3(po), prevalence: r3((pa + pb) / 2), pabak: r3(2 * po - 1), bias: r3(Math.abs(yn - ny) / n), table: { both: yy, neither: nn, onlyA: yn, onlyB: ny } };
  });
}

/** Per-item and overall agreement of two valid passes, plus the blinded rows and their digest. */
export function compare(codebook, items, [fa, a], [fb, b]) {
  const perItem = items.items.map((it) => {
    const A = uniq(a.codes[it.id] || []), B = uniq(b.codes[it.id] || []);
    return { id: it.id, jaccard: r3(jaccard(A, B)), a: A, b: B };
  });
  const inter = perItem.reduce((n, p) => n + p.a.filter((x) => p.b.includes(x)).length, 0);
  const union = perItem.reduce((n, p) => n + uniq([...p.a, ...p.b]).length, 0);
  const rows = blindRows(items, a, b);
  return {
    tool: 'insight-synthesis/scripts/code-pass.mjs',
    codebook: codebookDigest(codebook), items: itemsDigest(items),
    passes: [{ key: 'a', file: fa, coder: a.coder }, { key: 'b', file: fb, coder: b.coder }],
    overall: {
      meanJaccard: r3(perItem.reduce((s, p) => s + p.jaccard, 0) / perItem.length),
      pooledJaccard: union ? r3(inter / union) : 1,
      items: perItem.length, fullAgreement: perItem.filter((p) => p.jaccard === 1).length, disagreements: rows.length,
    },
    perItem,
    perCode: kappaPerCode(codebook, items, a, b),
    table: tableDigest(rows, codebook),
    rows: rows.map(({ row, item }) => ({ row, item })),
    note: 'Uyum puanı tek başına kabul ölçütü değildir; ayrışan satırları adı yazılı insan hakem karara bağlar.',
  };
}

const cell = (s) => String(s).replace(/\|/g, '\\|').replace(/\n/g, ' ');
const list = (xs) => (xs.length ? xs.join(', ') : '—');
const codeLine = (c) => `- \`${c.id}\` ${c.label ? cell(c.label) + ': ' : ''}${cell(c.definition)}`;

/** DISAGREEMENTS.md: what the adjudicator reads. No pass, coder, item id, source or agreement score in it. */
export function renderTable(rows, codebook, adjudication = null) {
  const dec = new Map((adjudication?.decisions || []).map((d) => [d.row, d]));
  const who = String(adjudication?.adjudicator?.name || '').trim();
  return [
    '# Ayrışma tablosu · kör hakem (R8)',
    `<!-- code-pass table ${tableDigest(rows, codebook)} -->`,
    '',
    'İki bağımsız kodlama geçişinin farklı kod verdiği öğeler. Hangi geçişin hangi kodu önerdiği, öğenin kimliği ve',
    'kaynağı gizlidir. Uyum puanı bu tabloda yoktur, çünkü uyum tek başına kabul ölçütü değildir.',
    '',
    `Hakem: ${who || NOT_EXECUTED + ' (adı yazılı insan hakem henüz karar vermedi)'}`,
    '',
    '## Kod kitabı',
    ...codebook.codes.map(codeLine),
    '',
    '## Satırlar',
    '| Satır | Öğe metni | Ortak kodlar | Tartışmalı kodlar | Hakem kararı |',
    '|---|---|---|---|---|',
    ...rows.map((r) => `| ${r.row} | ${cell(r.text)} | ${list(r.agreed)} | ${list(r.disputed)} | ${dec.has(r.row) ? list(dec.get(r.row).codes) : NOT_EXECUTED} |`),
    ...(rows.length ? [] : ['', 'Ayrışan öğe yok. Tam uyum da kabul ölçütü değildir; adı yazılı bir insan örneklem üzerinden gözden geçirir.']),
    '',
    'Karar her satır için hakemin kendisi tarafından kaydedilir:',
    '`node code-pass.mjs record <klasör> --adjudicator "Ad Soyad" --row D1 --codes kod1,kod2 [--note "gerekçe"]`',
    '',
  ].join('\n');
}

/** Labels in the table rows that would unblind the adjudicator (pass, coder, item id, source). Item texts and code
 *  ids belong in the table and are not scanned. */
export function blindingLeaks(md, { items, passes = [], codebook = null }) {
  const texts = [...items.items.map((x) => cell(x.text)), ...(codebook?.codes || []).map((c) => c.id)].filter(Boolean).sort((x, y) => y.length - x.length);
  const tokens = new Set();
  for (const p of passes) {
    tokens.add(p.file); tokens.add(String(p.file || '').replace(/\.json$/, ''));
    for (const k of ['name', 'model']) if (p.coder?.[k]) tokens.add(String(p.coder[k]));
  }
  for (const it of items.items) { tokens.add(it.id); if (it.source) tokens.add(String(it.source)); }
  tokens.delete(''); tokens.delete('undefined');
  const generic = [/\b(pass|geçiş)[\s_-]?[A-Za-z0-9]\b/i, /\b(model|human|insan|unrecorded|llm|claude|gpt|gemini|kodlayıcı|coder)\b/i, /\b(E\d+|CX-\d+)\b/];
  const leaks = [];
  for (const line of md.split('\n').filter((l) => l.startsWith('|'))) {
    let rest = line;
    for (const t of texts) rest = rest.split(t).join(' ');
    for (const t of tokens) if (new RegExp(`(^|[^\\p{L}\\p{N}_-])${t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}($|[^\\p{L}\\p{N}_-])`, 'u').test(rest)) leaks.push(t);
    for (const re of generic) { const m = rest.match(re); if (m) leaks.push(m[0]); }
  }
  return uniq(leaks);
}

/** Claims that agreement accepts the coding: JSON acceptance keys and Markdown lines. */
export function acceptanceClaims(files, adjudicated, { items = null, codebook = null, adjudicator = '' } = {}) {
  // DISAGREEMENTS.md is drawn by renderTable. From each of its lines the drawn part is taken away (a template line or
  // prefix, the Hakem line, a codebook line, row cells holding an item text, a code list, '—' or NOT EXECUTED, an item
  // text (8+ characters) anywhere on the line); only what is left, the text a person added, is scanned. So no drawn
  // word (a quote's "değildi", NOT EXECUTED, a name) can negate or make a claim. Other files: every line, whole.
  const texts = [...new Set((items?.items || []).map((x) => cell(x?.text ?? '').trim()).filter((t) => t.length >= 8))].sort((x, y) => y.length - x.length);
  const ids = new Set((codebook?.codes || []).map((c) => c.id));
  const heads = [...(codebook?.codes || []).map(codeLine), ...renderTable([], { codes: [] }, null).split('\n').filter((l) => l.trim() && !l.startsWith('<!--') && !l.startsWith('Hakem:'))].map((h) => h.trim()).filter(Boolean).sort((x, y) => y.length - x.length);  // lines are trimmed, so are heads
  const who = String(adjudicator || '').trim();
  const isData = (c) => !c || /^D\d+$/.test(c) || c === '—' || c === NOT_EXECUTED || /^:?-{3,}:?$/.test(c) || c.split(', ').every((x) => ids.has(x));
  const unquote = (t) => texts.reduce((x, q) => x.split(q).join(' '), t).split(NOT_EXECUTED).join(' ');  // drawn quotes (8+ chars) anywhere
  // With generated context removed, require explicit note punctuation or numbering to
  // distinguish an appended Turkish note from an English fragment like "not accepted".
  const markedNote = /^[^\p{L}]*not(?:[*_]*\s*[:.]|\s+(?:\d+\s*[:).]|\([^)]+\)\s*:))/iu;
  const lead = (file, raw, authored) => NOTE_LEAD.test(authored) &&
    (markedNote.test(authored) || (file !== 'DISAGREEMENTS.md' ? NOTE_LEAD.test(raw) :
      !heads.some(h => raw.trim().startsWith(h)) &&
      NOTE_LEAD.test(texts.reduce((x, q) => x.split(q).join('x'), raw).split(NOT_EXECUTED).join('x'))));
  const own = (file, raw) => {
    if (file !== 'DISAGREEMENTS.md') return raw;
    let l = raw.trim();
    if (/^<!-- code-pass table \S+ -->$/.test(l)) return '';
    if (l.startsWith('Hakem: ')) { l = l.slice(7).replace(`${NOT_EXECUTED} (adı yazılı insan hakem henüz karar vermedi)`, ''); if (who && l.startsWith(who)) l = l.slice(who.length); return unquote(l); }
    const head = heads.find((h) => l.startsWith(h));
    if (head) return unquote(l.slice(head.length));
    if (!l.startsWith('|')) return unquote(l);
    return l.replace(/^\|/, '').split(/(?<!\\)\|/).map((c) => c.trim()).filter((c) => !isData(c)).map(unquote).join(' | ');  // a row with or without a closing pipe
  };
  const out = [];
  const walk = (x, file, path) => {
    if (!x || typeof x !== 'object') return;
    for (const [k, v] of Object.entries(x)) {
      if (ACCEPT_KEY.test(k) && v !== false && v != null) {
        const s = JSON.stringify(v);
        if (THRESHOLD_KEY.test(k) || AGREE.test(s)) out.push(`${file}: ${path}${k} ties acceptance to agreement; agreement is not an acceptance criterion`);
        else if (!adjudicated) out.push(`${file}: ${path}${k} claims acceptance without a complete named human adjudication`);
      }
      walk(v, file, `${path}${k}.`);
    }
  };
  for (const f of files) {
    if (f.json !== undefined) walk(f.json, f.file, '');
    if (typeof f.text === 'string') f.text.split('\n').forEach((l, i) => {
      const t = own(f.file, l.replace(/\r$/, ''));
      if (AGREE.test(t) && ACCEPT(t) && !negated(t, lead(f.file, l, t))) out.push(`${f.file}:${i + 1}: agreement is claimed as acceptance ("${l.trim().slice(0, 80)}"); agreement is not an acceptance criterion`);
    });
  }
  return out;
}

/** Add or replace one adjudication decision; throws on a missing name, a stale table, an unknown row or code. */
export function addDecision(adjudication, { adjudicator, row, codes, note, at }, { rows, codebook, table }) {
  const name = String(adjudicator || '').trim();
  if (!name) throw new Error('adjudication needs the adjudicator\'s name (--adjudicator "Ad Soyad")');
  const adj = adjudication ? structuredClone(adjudication) : { adjudicator: { name, kind: 'human' }, table, decisions: [] };
  if (!String(adj.adjudicator?.name || '').trim()) adj.adjudicator = { name, kind: 'human' };
  if (adj.adjudicator.name !== name) throw new Error(`this table is adjudicated by ${adj.adjudicator.name}; one named adjudicator per table`);
  if (adj.table !== table) throw new Error(STALE_TABLE);
  const malformed = adjudicationStructureErrors(adj);
  if (malformed.length) throw new Error(malformed.join('\n'));
  if (!rows.some((r) => r.row === row)) throw new Error(`unknown row ${row}; rows: ${rows.map((r) => r.row).join(', ') || 'none'}`);
  const known = new Set(codebook.codes.map((c) => c.id));
  const bad = codes.filter((c) => !known.has(c));
  if (bad.length) throw new Error(`not in the codebook: ${bad.join(', ')}`);
  adj.decisions = adj.decisions.filter((d) => d.row !== row);
  adj.decisions.push({ row, codes: uniq(codes), ...(note ? { note } : {}), at });
  adj.decisions.sort((x, y) => Number(x.row.slice(1)) - Number(y.row.slice(1)));
  return adj;
}

const readJson = (f) => { try { return { json: JSON.parse(readFileSync(f, 'utf-8')) }; } catch (e) { return { error: e.message }; } };

/** Everything in a code-pass folder, parsed. */
export function load(dir) {
  const has = (f) => existsSync(join(dir, f));
  const errors = [];
  const get = (f) => { if (!has(f)) return null; const r = readJson(join(dir, f)); if (r.error) errors.push(`${f}: invalid JSON: ${r.error}`); return r.json ?? null; };
  const codebook = get('codebook.json'), items = get('items.json');
  const passes = readdirSync(dir).filter((f) => /^pass-.+\.json$/.test(f)).sort().map((f) => ({ file: f, ...readJson(join(dir, f)) }));
  return {
    codebook, items, passes, errors,
    agreement: get('agreement.json'), adjudication: get('adjudication.json'),
    table: has('DISAGREEMENTS.md') ? readFileSync(join(dir, 'DISAGREEMENTS.md'), 'utf-8') : null,
    markdown: readdirSync(dir).filter((f) => f.endsWith('.md')).map((f) => ({ file: f, text: readFileSync(join(dir, f), 'utf-8') })),
  };
}

/**
 * Who an AI may not process: real participants with aiConsent: false in <project>/03-audit/test-kit/rite-log.json
 * (synthetic pilot rows excluded, as in the test kit). `refuses(source)` is true for such a participant and for a
 * 03-audit/findings.json id whose own source is one (an item citing CX-21 is traced to the participant behind it).
 * The project is found from the real path of the code-pass folder. A log or findings file that cannot be read is
 * `unreadable`: consent cannot be checked.
 */
export function aiRefused(dir) {
  // the project as given and as stored: a symlinked code-pass folder must not lose its project's refusals
  let real = dir; try { real = realpathSync(dir); } catch {}
  // each project traces its own finding ids: CX-21 of one project says nothing about CX-21 of another
  const views = [...new Set([dir, real])].map(one);
  const participants = new Set(views.flatMap(v => [...v.participants]));
  const unreadable = [...new Set(views.flatMap(v => v.unreadable))];
  const refuses = (src) => views.some(v => v.participants.has(src) || (v.findings.has(src) && v.participants.has(v.findings.get(src))));
  return { participants, unreadable, refuses };
}

function one(dir) {
  const audit = join(dir, '..', '..', '03-audit');
  const f = join(audit, 'test-kit', 'rite-log.json');
  const out = { participants: new Set(), findings: new Map(), unreadable: [] };
  if (!existsSync(f)) return out;
  try {
    const log = JSON.parse(readFileSync(f, 'utf-8'));
    if (!Array.isArray(log?.sessions)) { out.unreadable.push('03-audit/test-kit/rite-log.json: sessions is not a list; AI consent of item sources not checked'); return out; }
    out.participants = aiConsentRefused(log);
    const odd = (Array.isArray(log?.sessions) ? log.sessions : []).filter(s => s?.aiConsent !== undefined && typeof s.aiConsent !== 'boolean').map(s => s?.participant);
    if (odd.length) out.unreadable.push(`03-audit/test-kit/rite-log.json: aiConsent of ${odd.join(', ')} is not true or false; consent cannot be checked`);
  } catch { out.unreadable.push('03-audit/test-kit/rite-log.json could not be read; AI consent of item sources not checked'); }
  const ff = join(audit, 'findings.json');
  if (out.participants.size && existsSync(ff)) {
    try {
      const doc = JSON.parse(readFileSync(ff, 'utf-8'));
      const list = Array.isArray(doc) ? doc : doc?.findings;
      if (!Array.isArray(list)) throw new Error('no findings list');
      for (const x of list) if (x?.id) out.findings.set(x.id, x.source);
    } catch { out.unreadable.push('03-audit/findings.json could not be read; items citing a finding are not traced to its participant'); }
  }
  return out;
}

/**
 * Consent errors (a model pass holds an item from a refusing source), warnings (unrecorded coder) and `unreadable`
 * (the consent record could not be read: check warns, compare/table/record refuse).
 */
export function consentIssues(dir, items, passes) {
  const errors = [], warnings = [];
  const r = aiRefused(dir);
  for (const p of r.participants.size ? passes : []) {
    if (!['model', 'unrecorded'].includes(p.json?.coder?.kind)) continue;
    for (const it of items.items) {
      // validatePass puts every item in codes, so the model read it: an empty list ("no code applies") is coding too.
      if (!r.refuses(it.source) || !p.json.codes || !(it.id in p.json.codes)) continue;
      const msg = `${p.file}: ${it.id} comes from ${it.source}, who refused AI processing (aiConsent: false); a model pass may not code it`;
      if (p.json.coder.kind === 'model') errors.push(msg); else warnings.push(`${msg} (coder unrecorded: confirm a person coded it)`);
    }
  }
  return { errors, warnings, unreadable: r.unreadable };
}

/** Lint check of a code-pass folder: { errors, warnings, summary }. A missing folder is not an error (R8 is opt-in). */
export function check(dir) {
  const errors = [], warnings = [];
  if (!existsSync(dir)) return { errors, warnings, summary: null };
  const L = load(dir);
  errors.push(...L.errors);
  if (!L.codebook && !L.errors.some((e) => e.startsWith('codebook.json'))) errors.push('codebook.json missing');
  if (!L.items && !L.errors.some((e) => e.startsWith('items.json'))) errors.push('items.json missing');
  if (L.codebook) errors.push(...validateCodebook(L.codebook));
  if (L.items) errors.push(...validateItems(L.items));
  if (errors.length) return { errors, warnings, summary: null };
  const valid = [];
  for (const p of L.passes) {
    if (p.error) { errors.push(`${p.file}: invalid JSON: ${p.error}`); continue; }
    const e = validatePass(p.json, L.codebook, L.items, p.file);
    errors.push(...e);
    if (!e.length) valid.push(p);
    if (p.json?.coder?.kind === 'unrecorded') warnings.push(`${p.file}: coder is unrecorded; agreement cannot say whether models or people agreed`);
    if (p.json?.coder?.blind === false) warnings.push(`${p.file}: not blind to the other pass; the passes are not independent and agreement is inflated`);
  }
  // Screener 7 (cx-audit test kit): a participant who refused AI processing is coded by people only.
  const consent = consentIssues(dir, L.items, valid);
  errors.push(...consent.errors); warnings.push(...consent.warnings, ...consent.unreadable);
  if (L.passes.length > 2) errors.push(`${L.passes.length} pass files; R8 compares exactly two`);
  if (L.passes.length < 2) warnings.push(`${2 - L.passes.length} of two coding passes ${NOT_EXECUTED}`);
  const summary = { codebook: codebookDigest(L.codebook), items: L.items.items.length, itemDigest: itemsDigest(L.items), passes: L.passes.length, rows: null, decided: 0 };
  let adjudicated = false;
  if (valid.length === 2 && L.passes.length === 2) {
    const [a, b] = valid;
    const pair = checkPair(a, b);
    errors.push(...pair.errors); warnings.push(...pair.warnings);
    const fresh = compare(L.codebook, L.items, [a.file, a.json], [b.file, b.json]);
    const rows = blindRows(L.items, a.json, b.json);
    Object.assign(summary, { meanJaccard: fresh.overall.meanJaccard, pooledJaccard: fresh.overall.pooledJaccard, rows: rows.length });
    if (!L.agreement) warnings.push('agreement.json missing; run code-pass.mjs compare');
    else if (JSON.stringify({ ...L.agreement, note: undefined }) !== JSON.stringify({ ...fresh, note: undefined })) warnings.push('agreement.json is stale (passes, items or codebook changed); run code-pass.mjs compare');
    const adj = L.adjudication;
    const malformed = adjudicationStructureErrors(adj);
    const stale = adj != null && adj.table !== fresh.table;
    errors.push(...malformed);
    if (stale) errors.push(STALE_TABLE);
    const ctxPasses = valid.map((p) => ({ file: p.file, coder: p.json.coder }));
    if (L.table == null) { if (rows.length) warnings.push('DISAGREEMENTS.md missing; run code-pass.mjs table'); }
    else {
      for (const t of blindingLeaks(L.table, { items: L.items, passes: ctxPasses, codebook: L.codebook })) errors.push(`DISAGREEMENTS.md: "${t}" in the table unblinds the adjudicator (no pass, coder, item id or source labels)`);
      if (!malformed.length && !stale && L.table !== renderTable(rows, L.codebook, adj)) warnings.push('DISAGREEMENTS.md is stale; run code-pass.mjs table');
    }
    if (adj) {
      const name = String(adj.adjudicator?.name || '').trim();
      if (!name || name.toUpperCase() === NOT_EXECUTED) errors.push('adjudication.json: adjudication without the adjudicator\'s name');
      if (adj.adjudicator?.kind && adj.adjudicator.kind !== 'human') errors.push(`adjudication.json: adjudicator.kind is "${adj.adjudicator.kind}"; the adjudicator is a named human`);
      const coders = ctxPasses.flatMap((p) => [p.coder.name, p.coder.model]).filter(Boolean);
      if (name && coders.includes(name)) errors.push(`adjudication.json: ${name} coded one of the passes and cannot adjudicate them blind`);
      const known = new Set(L.codebook.codes.map((c) => c.id));
      const decided = new Set();
      for (const d of !malformed.length && !stale ? adj.decisions : []) {
        if (!rows.some((r) => r.row === d?.row)) { errors.push(`adjudication.json: unknown row ${d?.row}`); continue; }
        for (const c of d.codes) if (!known.has(c)) errors.push(`adjudication.json: ${d.row} uses code "${c}" that is not in the codebook`);
        decided.add(d.row);
      }
      summary.decided = decided.size;
      const open = rows.filter((r) => !decided.has(r.row)).length;
      if (open) warnings.push(`human adjudication ${NOT_EXECUTED} for ${open} of ${rows.length} row(s)`);
      adjudicated = !open && !!name && errors.length === 0;
    } else if (rows.length) warnings.push(`human adjudication ${NOT_EXECUTED}: ${rows.length} row(s) in DISAGREEMENTS.md await a named adjudicator`);
  }
  const files = [
    ...L.passes.filter((p) => p.json).map((p) => ({ file: p.file, json: p.json })),
    ...(L.agreement ? [{ file: 'agreement.json', json: L.agreement }] : []),
    ...(L.adjudication ? [{ file: 'adjudication.json', json: L.adjudication }] : []),
    ...L.markdown,
  ];
  errors.push(...acceptanceClaims(files, adjudicated, { items: L.items, codebook: L.codebook, adjudicator: L.adjudication?.adjudicator?.name }));
  return { errors, warnings, summary: { ...summary, adjudicated } };
}

/** Minimal CSV (RFC 4180 quotes) -> array of rows. */
export function parseCsv(text) {
  const rows = []; let row = [], f = '', q = false;
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    if (q) { if (ch === '"' && text[i + 1] === '"') { f += '"'; i++; } else if (ch === '"') q = false; else f += ch; }
    else if (ch === '"') q = true;
    else if (ch === ',') { row.push(f); f = ''; }
    else if (ch === '\n' || ch === '\r') { if (ch === '\r' && text[i + 1] === '\n') i++; row.push(f); rows.push(row); row = []; f = ''; }
    else f += ch;
  }
  if (f || row.length) { row.push(f); rows.push(row); }
  return rows.filter((r) => r.some((c) => c.trim()));
}

/** items.json from evidence-matrix.csv (claim text only; the theme column is a prior coding, not an item) and that
 *  theme column as a pass where a theme matches a codebook label. */
export function fromMatrix(csv, codebook) {
  const [head, ...body] = parseCsv(csv);
  const col = (n) => head.indexOf(n);
  if (col('claim') < 0) throw new Error('evidence-matrix.csv needs a "claim" column');
  const pad = String(body.length).length < 2 ? 2 : String(body.length).length;
  const items = body.map((r, i) => ({ id: `M${String(i + 1).padStart(pad, '0')}`, text: r[col('claim')].trim(), ...(col('source_id') >= 0 && r[col('source_id')] ? { source: r[col('source_id')].trim() } : {}) }));
  const byLabel = new Map((codebook?.codes || []).map((c) => [String(c.label || '').trim().toLowerCase(), c.id]));
  const unmatched = new Set();
  const codes = Object.fromEntries(body.map((r, i) => {
    const theme = col('theme') >= 0 ? r[col('theme')].trim() : '';
    const id = byLabel.get(theme.toLowerCase());
    if (theme && !id) unmatched.add(theme);
    return [items[i].id, id ? [id] : []];
  }));
  return { items: { from: '04-insight/evidence-matrix.csv', items }, themeCodes: codes, unmatched: [...unmatched] };
}
