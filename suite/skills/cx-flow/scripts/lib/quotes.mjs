// Quote fidelity (R7): a quotation attributed to an evidence item must appear verbatim in that item's stored source
// text. LLM-written research can invent plausible quotes; this catches the ones that are not in the source.
//
// Attributed quote: a double-quoted span ("…", “…”, «…») of at least MIN_WORDS words followed by an [E#] citation
//   - in a table row: in the same cell or the next cell;
//   - in prose: within NEAR characters after the closing mark, with no sentence end (. ! ?) in between.
// A citation before the quote, or further away, does not attribute it (it backs the sentence, not the wording).
// Source text of an evidence item: `quote` and `excerpts[]` (stored), plus single-quoted spans inside `claim`
// ('fiyat değişti'). A claim span can verify a quote but does not count as stored text: an item with only a claim
// span is "unverifiable" when the quote is not in it, because the claim is a paraphrase, not the source.
// Comparison: NFC, whitespace collapsed, typographic quotes and apostrophes unified, trailing . , ; : ! ? … dropped.
// Case is kept: a quote is verbatim or it is not.

export const MIN_WORDS = 3;
export const NEAR = 40;
const QUOTE = /"([^"\n]+)"|“([^”\n]+)”|«([^»\n]+)»/g;
const CITE = /^((?:\s*\[E\d+(?:\s*,\s*E\d+)*\])+)/;

export const norm = s => String(s).normalize('NFC').replace(/[’‘`´]/g, "'").replace(/[“”«»]/g, '"').replace(/\s+/g, ' ').trim().replace(/[.,;:!?…]+$/u, '').trim();
const words = s => (s.match(/[\p{L}\p{N}]+/gu) || []).length;

/** Source texts per evidence id. */
export function sourceTexts(evidence) {
  const out = new Map();
  for (const e of Array.isArray(evidence) ? evidence : []) {
    if (!e?.id) continue;
    const stored = [], claim = [];
    if (typeof e.quote === 'string' && e.quote.trim()) stored.push(e.quote);
    for (const x of Array.isArray(e.excerpts) ? e.excerpts : []) if (typeof x === 'string' && x.trim()) stored.push(x);
    for (const m of String(e.claim || '').matchAll(/'([^'\n]{3,})'/g)) claim.push(m[1]);
    out.set(e.id, { stored: stored.map(norm), claim: claim.map(norm) });
  }
  return out;
}

const idsIn = s => [...s.matchAll(/E\d+/g)].map(m => m[0]);

/** Attributed quotes in a Markdown document: [{ line, quote, ids }]. */
export function attributedQuotes(md) {
  const out = [];
  const body = String(md).replace(/```[\s\S]*?```/g, m => m.replace(/[^\n]/g, '')).replace(/<!--[\s\S]*?-->/g, m => m.replace(/[^\n]/g, ''));
  body.split('\n').forEach((line, i) => {
    const table = /^\s*\|/.test(line);
    for (const m of line.matchAll(QUOTE)) {
      const q = m[1] ?? m[2] ?? m[3];
      if (words(q) < MIN_WORDS) continue;
      let after = line.slice(m.index + m[0].length);
      let ids = [];
      if (table) {
        const cells = after.split('|');
        // cells[0] = rest of the quote's cell, cells[1] = next cell
        ids = idsIn(cells[0]).length ? idsIn(cells[0]) : idsIn(cells[1] || '');
      } else {
        const near = after.slice(0, NEAR + 30);
        const at = near.search(/\[E\d+/);
        if (at >= 0 && at <= NEAR && !/[.!?](\s|$)/.test(near.slice(0, at))) {
          const c = near.slice(at).match(CITE);
          ids = c ? idsIn(c[1]) : [];
        }
      }
      if (ids.length) out.push({ line: i + 1, quote: q, ids });
    }
  });
  return out;
}

/**
 * Check every attributed quote against the cited items' source text.
 * Returns { mismatches: [{ line, quote, ids }], unverifiable: [{ line, quote, ids }], verified: n }.
 *   mismatch     at least one cited item stores source text, and none of them contains the quote → error
 *   unverifiable no cited item stores source text → warning (save the excerpt in evidence.json)
 */
export function checkQuotes(md, evidence) {
  const src = sourceTexts(evidence);
  const res = { mismatches: [], unverifiable: [], verified: 0 };
  for (const q of attributedQuotes(md)) {
    const s = q.ids.map(id => src.get(id) || { stored: [], claim: [] });
    const n = norm(q.quote);
    if (s.some(x => [...x.stored, ...x.claim].some(t => t.includes(n)))) res.verified++;
    else if (s.some(x => x.stored.length)) res.mismatches.push(q);
    else res.unverifiable.push(q);
  }
  return res;
}
