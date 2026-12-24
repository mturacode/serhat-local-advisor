// R16 provenance ledger (client-deck/references/provenance.md). One file per project: <project>/provenance.json.
// It sits outside every stage folder, so recording provenance never changes an approved stage's scope.
//
//   assets[]  every visual under the scanned stages: path, sha256, source, tool, from, model, date, humanEdit,
//             depicts (realistic person/place/event), label (the visible disclosure), by
//   drafts[]  files that carry an "agent draft" label: path, label, date, reviewedBy (a person, never a tool)
import { readFileSync, existsSync, readdirSync, statSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join, relative, basename } from 'node:path';

export const LEDGER = 'provenance.json';
// Client-facing stages. 01b/05b compare and jury images are evidence logs with their own records (proof, jury pack).
export const SCAN_DIRS = ['05c-storyboard', '09-deck'];
export const SOURCES = ['capture', 'generated', 'procedural', 'client', 'stock', 'human'];
export const DEPICTS = ['person', 'place', 'event'];
export const VISUAL = /\.(png|jpe?g|webp|gif|avif|svg|mp4|webm|mov)$/i;
export const DRAFT_MARK = /Ajan taslağı|ajan tarafından(?: geriye dönük)? yazıldı|agent draft/i;
export const UNKNOWN_MODEL = /^(unknown|bilinmiyor)$/i;
const TOOLISH = /^(agent|ajan|claude|codex|gpt|chatgpt|answer-engine|model|llm|cx-[a-z-]+|bot)$/i;
const SKIP = new Set(['node_modules', '.git', 'storybook-static', 'approvals']);
const SKIP_FILES = new Set([LEDGER, 'lint-report.json', 'DECISIONS.md', 'manifest.json']);
const posix = (p) => p.split(/[\\/]/).join('/');

export const sha256 = (file) => createHash('sha256').update(readFileSync(file)).digest('hex');

function walk(dir, keep, out = []) {
  if (!existsSync(dir)) return out;
  for (const f of readdirSync(dir)) {
    if (SKIP.has(f)) continue;
    const p = join(dir, f);
    if (statSync(p).isDirectory()) walk(p, keep, out); else if (keep(f)) out.push(p);
  }
  return out;
}

/** Visual files under the scanned stage folders, project-relative, sorted. */
export function findVisuals(proj, dirs = SCAN_DIRS) {
  return dirs.flatMap(d => walk(join(proj, d), f => VISUAL.test(f))).map(p => posix(relative(proj, p))).sort();
}

/** Markdown and JSON files whose text carries an agent-draft label: [{ path, label, line }]. */
export function findDraftLabels(proj) {
  const out = [];
  for (const p of walk(proj, f => /\.(md|json)$/i.test(f) && !SKIP_FILES.has(f))) {
    const lines = readFileSync(p, 'utf-8').split('\n');
    const i = lines.findIndex(l => DRAFT_MARK.test(l));
    if (i >= 0) out.push({ path: posix(relative(proj, p)), label: lines[i].match(DRAFT_MARK)[0], line: i + 1 });
  }
  return out.sort((a, b) => a.path.localeCompare(b.path));
}

const strip = (h) => h.replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>/gi, ' ')
  .replace(/<([a-z0-9]+)\b[^>]*(?:\shidden\b|aria-hidden="true"|display:\s*none|visibility:\s*hidden)[^>]*>[\s\S]*?<\/\1>/gi, ' ')
  .replace(/<[^>]+>/g, ' ').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ').toLowerCase();
const norm = (s) => String(s || '').replace(/\s+/g, ' ').trim().toLowerCase();

/** Places where an asset is shown: HTML slides/sections that reference its file name, or Markdown lines. */
export function usages(proj, assetPath) {
  const name = basename(assetPath), stage = assetPath.split('/')[0], out = [];
  for (const f of walk(join(proj, stage), x => /\.(html?|md)$/i.test(x))) {
    const text = readFileSync(f, 'utf-8'), at = posix(relative(proj, f));
    if (!text.includes(name)) continue;
    if (/\.md$/i.test(f)) {
      const lines = text.split('\n');
      lines.forEach((l, i) => { if (l.includes(name)) out.push({ file: at, where: `line ${i + 1}`, text: norm(lines.slice(Math.max(0, i - 1), i + 2).join(' ')) }); });
      continue;
    }
    const blocks = [...text.matchAll(/<section\b[\s\S]*?<\/section>/gi)].map(m => m[0]);
    const hits = blocks.map((b, i) => ({ b, i })).filter(x => x.b.includes(name));
    if (hits.length) hits.forEach(x => out.push({ file: at, where: `section ${x.i + 1}`, text: strip(x.b) }));
    else out.push({ file: at, where: 'page', text: strip(text) });
  }
  return out;
}

export const needsLabel = (a) => a.source === 'generated' && [].concat(a.depicts || []).some(d => DEPICTS.includes(d));

/** Validate a ledger against the project. Returns { errors, warnings } as [{ path, msg }]. */
export function check(proj, ledger, { visuals = findVisuals(proj), drafts = findDraftLabels(proj) } = {}) {
  const errors = [], warnings = [];
  const E = (path, msg) => errors.push({ path, msg }), W = (path, msg) => warnings.push({ path, msg });
  if (!ledger || typeof ledger !== 'object') return E(LEDGER, 'not an object'), { errors, warnings };
  const assets = Array.isArray(ledger.assets) ? ledger.assets : (E(LEDGER, 'assets must be an array'), []);
  const seen = new Set();
  for (const a of assets) {
    const p = a?.path;
    if (!p) { E(LEDGER, 'asset without path'); continue; }
    if (seen.has(p)) E(p, 'recorded twice'); seen.add(p);
    if (!SOURCES.includes(a.source)) E(p, `source "${a.source}" is not one of ${SOURCES.join(', ')}`);
    if (a.source === 'generated' && !a.model) E(p, 'generated without model (name the model and version)');
    // A generated visual inherited without its record: "unknown" is said out loud and stays a warning at every lint.
    else if (a.source === 'generated' && UNKNOWN_MODEL.test(String(a.model).trim())) W(p, 'generated visual: the model is not recorded ("unknown"); find it, or replace the visual before it leaves the agency');
    if (!/^\d{4}-\d{2}-\d{2}/.test(a.date || '')) E(p, 'date missing (YYYY-MM-DD)');
    if (![true, false, 'unknown'].includes(a.humanEdit)) E(p, 'humanEdit must be true, false or "unknown"');
    if (a.source === 'generated' && a.humanEdit === 'unknown') W(p, 'generated visual: say whether a person edited it');
    const dep = [].concat(a.depicts || []);
    dep.filter(d => !DEPICTS.includes(d)).forEach(d => E(p, `depicts "${d}" is not one of ${DEPICTS.join(', ')}`));
    const abs = join(proj, p);
    if (!existsSync(abs)) { E(p, 'recorded but file missing'); continue; }
    if (a.sha256 && sha256(abs) !== a.sha256) E(p, 'file changed after it was recorded; record it again (humanEdit, source)');
    if (!a.sha256) E(p, 'sha256 missing');
    if (a.from && !existsSync(join(proj, a.from))) W(p, `from ${a.from} not found`);
    if (needsLabel(a)) {
      if (!norm(a.label)) { E(p, `generated realistic ${dep.join('/')} without a visible label (AI Act Art. 50)`); continue; }
      for (const u of usages(proj, p)) if (!u.text.includes(norm(a.label))) E(p, `label "${a.label}" not visible where it is shown (${u.file}, ${u.where})`);
    }
  }
  for (const v of visuals) if (!seen.has(v)) E(v, 'visual not in provenance.json (scan, then add with its source)');
  const recorded = Array.isArray(ledger.drafts) ? ledger.drafts : (ledger.drafts == null ? [] : (E(LEDGER, 'drafts must be an array'), []));
  const dseen = new Set();
  for (const d of recorded) {
    const p = d?.path;
    if (!p) { E(LEDGER, 'draft without path'); continue; }
    dseen.add(p);
    if (d.reviewedBy && TOOLISH.test(String(d.reviewedBy).trim())) E(p, `reviewedBy "${d.reviewedBy}" is a tool; only a person reviews a draft`);
    const abs = join(proj, p);
    if (!existsSync(abs)) { E(p, 'draft recorded but file missing'); continue; }
    const still = norm(readFileSync(abs, 'utf-8')).includes(norm(d.label));
    if (!still && !d.reviewedBy) E(p, `agent-draft label "${d.label}" removed without a named human review (reviewedBy)`);
  }
  for (const d of drafts) if (!dseen.has(d.path)) W(d.path, `agent-draft label at line ${d.line} not in provenance.json drafts`);
  return { errors, warnings };
}

/** Entries for files not yet in the ledger. Only facts the caller states; nothing is inferred beyond sha and date. */
export function entriesFor(proj, paths, fields) {
  return paths.map(p => ({
    path: p, sha256: sha256(join(proj, p)), source: fields.source, tool: fields.tool || null,
    from: fields.from ? fields.from(p) : null, model: fields.model || null, date: fields.date,
    humanEdit: fields.humanEdit ?? 'unknown', depicts: fields.depicts || [], label: fields.label || null, by: fields.by || null,
    ...(fields.note ? { note: fields.note } : {}),
  }));
}

/** A deck asset copied by build-deck.mjs is named <route>-<screen file>; its source is the route's screens/ folder. */
export function deckFrom(p) {
  const m = /^09-deck\/deck\/assets\/([A-D]-[a-z0-9-]+?)-((?:\d{3,4})-[^/]+)$/.exec(p);
  return m ? `05-concepts/${m[1]}/screens/${m[2]}` : null;
}

/**
 * The other copies build-deck.mjs makes: board-<panel> from the storyboard's assets, journey-<image> and
 * blueprint-<image> from those stage folders. Returns the first candidate that exists, so `from` is never a guess.
 */
export function deckCopyFrom(proj, p) {
  const m = /^09-deck\/deck\/assets\/(board|journey|blueprint)-([^/]+)$/.exec(p);
  if (!m) return deckFrom(p);
  const dirs = { board: ['05c-storyboard/assets', '05c-storyboard'], journey: ['03-journey'], blueprint: ['05-blueprint'] }[m[1]];
  return dirs.map(d => `${d}/${m[2]}`).find(f => existsSync(join(proj, f))) || null;
}
