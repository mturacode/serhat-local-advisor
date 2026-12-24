/**
 * cx-audit / lib/retest.mjs — accept an accessibility repair only when the scan proves it (R10).
 *
 * A repair passes when all three hold on the same URL × viewport set:
 *   1. the target violation is gone (rule, optionally narrowed to a selector and URL fragment),
 *   2. no new violation appeared (a rule absent before, or more elements for a rule present before),
 *   3. the DOM structure changed less than the threshold (default 0.10) on every scanned page.
 * Missing DOM signatures fail the check: an unmeasured structural change is not accepted.
 * Pure functions; a11y-retest.mjs does the I/O.
 */

/** Structural signature tokens for one document. Runs in the page (pass as a function to page.evaluate). */
export function domTokensInPage() {
  const out = [];
  const walk = (el, depth) => {
    if (out.length >= 6000) return;
    const tag = el.tagName.toLowerCase();
    if (['script', 'style', 'noscript', 'template'].includes(tag)) return;
    const role = el.getAttribute('role');
    out.push(`${depth}:${tag}${role ? `[${role}]` : ''}`);
    for (const c of el.children) walk(c, depth + 1);
  };
  walk(document.documentElement, 0);
  return out;
}

const cell = (x) => String(x).replace(/\|/g, '\\|');
const key = (r) => `${r.viewport} ${r.url}`;

/**
 * Share of elements added, removed or retagged between two token lists:
 * max(added, removed) / larger size. 0 = same structure, 1 = nothing shared; h2 → h1 on one of 100 elements = 0.01.
 */
export function domDiff(a = [], b = []) {
  if (!a.length && !b.length) return 0;
  const count = new Map();
  for (const t of a) count.set(t, (count.get(t) || 0) + 1);
  for (const t of b) count.set(t, (count.get(t) || 0) - 1);
  let removed = 0; let added = 0;
  for (const v of count.values()) { if (v > 0) removed += v; else added -= v; }
  return Math.round((Math.max(added, removed) / Math.max(a.length, b.length)) * 1000) / 1000;
}

const matchesTarget = (r, v, t) =>
  v.id === t.rule &&
  (!t.url || r.url.includes(t.url)) &&
  (!t.viewport || r.viewport === t.viewport) &&
  (!t.selector || (v.targets || (v.sample || []).map(s => s.target)).some(x => String(x).includes(t.selector)));

/**
 * @param before a11y.json object (scanned with --dom)
 * @param after  a11y.json object (scanned with --dom, same URLs)
 * @param target { rule, url?, viewport?, selector? }
 * @param opts   { threshold = 0.10 }
 */
export function evaluate(before, after, target, { threshold = 0.1 } = {}) {
  const reasons = [];
  if (!target?.rule) throw new Error('target.rule is required');
  const B = new Map((before?.results || []).map(r => [key(r), r]));
  const A = new Map((after?.results || []).map(r => [key(r), r]));

  const hitsBefore = [...B.values()].filter(r => r.violations.some(v => matchesTarget(r, v, target))).map(key);
  const hitsAfter = [...A.values()].filter(r => r.violations.some(v => matchesTarget(r, v, target))).map(key);
  if (!hitsBefore.length) reasons.push(`hedef ihlal önceki taramada yok (${target.rule}); onarılacak bir şey kanıtlanmadı`);
  const targetClosed = hitsBefore.length > 0 && hitsAfter.length === 0;
  if (hitsAfter.length) reasons.push(`hedef ihlal sürüyor: ${hitsAfter.join(', ')}`);

  const missing = [...B.keys()].filter(k => !A.has(k));
  if (missing.length) reasons.push(`sonraki taramada eksik sayfa: ${missing.join(', ')}`);
  const errored = [...A.values()].filter(r => r.error).map(key);
  if (errored.length) reasons.push(`sonraki taramada hata: ${errored.join(', ')}`);

  const newViolations = [];
  for (const [k, ra] of A) {
    const rb = B.get(k);
    if (!rb) { reasons.push(`önceki taramada olmayan sayfa: ${k}`); continue; }
    const prev = new Map(rb.violations.map(v => [v.id, v.nodes]));
    for (const v of ra.violations) {
      if (!prev.has(v.id)) newViolations.push({ page: k, rule: v.id, nodes: v.nodes, kind: 'yeni kural' });
      else if (v.nodes > prev.get(v.id)) newViolations.push({ page: k, rule: v.id, nodes: v.nodes, was: prev.get(v.id), kind: 'daha çok öğe' });
    }
  }
  for (const n of newViolations) reasons.push(`yeni ihlal ${n.rule} (${n.kind}${n.was != null ? `, ${n.was} → ${n.nodes}` : ''}) ${n.page}`);

  const dom = [];
  for (const [k, ra] of A) {
    const rb = B.get(k);
    if (!rb) continue;
    if (!Array.isArray(rb.dom) || !Array.isArray(ra.dom)) { dom.push({ page: k, diff: null }); continue; }
    dom.push({ page: k, diff: domDiff(rb.dom, ra.dom) });
  }
  const unmeasured = dom.filter(d => d.diff == null).map(d => d.page);
  if (unmeasured.length) reasons.push(`DOM imzası yok, yapı farkı ölçülemedi (taramayı --dom ile koşun): ${unmeasured.join(', ')}`);
  const domMax = Math.max(0, ...dom.filter(d => d.diff != null).map(d => d.diff));
  if (domMax >= threshold) reasons.push(`DOM yapı farkı ${domMax} ≥ eşik ${threshold}: ${dom.filter(d => d.diff >= threshold).map(d => d.page).join(', ')}`);

  const verdict = reasons.length ? 'FAIL' : 'PASS';
  return { verdict, target, threshold, targetClosed, before: hitsBefore, after: hitsAfter, newViolations, domMax, dom, reasons };
}

/** Markdown summary of one or more evaluations. */
export function renderMarkdown(rows) {
  const lines = ['# Erişilebilirlik onarımı yeniden testi', '',
    'Onarım yalnız hedef ihlal kapandıysa, yeni ihlal yoksa ve DOM yapı farkı eşiğin altındaysa kabul edilir.',
    'Otomatik tarama WCAG\'ın bir kısmını yakalar; elle geçiş (klavye, odak, anlam) ayrıca yapılır.', '',
    '| Hedef | Sonuç | Hedef kapandı | Yeni ihlal | En büyük DOM farkı | Neden |', '|---|---|---|---|---|---|'];
  for (const r of rows) {
    const t = [r.target.rule, r.target.selector, r.target.url].filter(Boolean).join(' · ');
    lines.push(`| ${t} | **${r.verdict}** | ${r.targetClosed ? 'evet' : 'hayır'} | ${r.newViolations.length} | ${r.domMax} | ${cell(r.reasons.join('; ') || '—')} |`);
  }
  return lines.join('\n') + '\n';
}

/** Markdown for earlier attempts (retest.json history). */
export function renderHistory(rows = []) {
  if (!rows.length) return '';
  return ['', '## Önceki denemeler', '', '| Zaman | Hedef | Sonuç | Neden |', '|---|---|---|---|',
    ...rows.map(r => `| ${r.at} | ${r.target.rule} | ${r.verdict} | ${cell(r.reasons.join('; ') || '—')} |`)].join('\n') + '\n';
}
