/**
 * cx-flow / lib/doc-refs.mjs — instruction lint (R13).
 *
 * Instruction files (AGENTS.md, TRIGGERS.md, HANDOFF.md, every SKILL.md) name paths, scripts, flags and CSS tokens.
 * When the repo moves on and the text does not, an agent follows a dead instruction. This resolves each one:
 *   path    a source path inside code spans (scripts/, references/, assets/, schemas/, docs/, evals/, …) must exist
 *   script  a bare `name.mjs` must exist somewhere in the repo
 *   flag    `node …/x.mjs … --flag` → x.mjs must mention --flag (or 'flag')
 *   token   var(--name) → the name must be defined or read by the plugin's token sources
 * Placeholders (<…>, *, $, {…}, …) and project outputs (cx-projects/, 00-brief/ …) are skipped: they are not files.
 * Pure: the caller passes `candidates(path)`, `byName(name)`, `readSource(path)` and the known token names.
 */

const SOURCE_SEG = /(^|\/)(scripts|references|assets|schemas|docs|evals|plugins|skills|templates|agents|commands|lib)\//;
const EXT = /\.(mjs|js|cjs|sh|md|json|html|css|ts|tsx)$/;
const PLACEHOLDER = /[<>*$`{}…|]|\.\.\.|^-/;
const OUTPUT = /^(cx-projects|\d\d[a-z]?-[a-z]|qa\/|out\/|dist\/|\/tmp|tmp\/|~|https?:)/;

/** Code spans and fenced blocks with their 1-based line numbers. */
export function codeChunks(md) {
  const out = [];
  const lines = md.split('\n');
  let fence = null;
  lines.forEach((l, i) => {
    if (/^\s*(```|~~~)/.test(l)) { fence = fence ? null : { start: i + 1 }; return; }
    if (fence) { out.push({ line: i + 1, text: l, block: true }); return; }
    for (const m of l.matchAll(/`([^`\n]+)`/g)) out.push({ line: i + 1, text: m[1], block: false });
  });
  return out;
}

const strip = (t) => t.replace(/^[A-Z_][A-Z0-9_]*=/, '').replace(/^\$\w+\//, '').replace(/^\$\{?\w+\}?\//, '').replace(/^<[A-Z_]+>\//, '');
const clean = (t) => t.replace(/^[("'[]+|[)"'\],.:;]+$/g, '').replace(/#.*$/, '').replace(/:\d+(-\d+)?$/, '');

/** Every reference found in one markdown document. */
export function extractRefs(md) {
  const refs = [];
  for (const c of codeChunks(md)) {
    const words = c.text.split(/\s+/).filter(Boolean);
    // <script>.mjs … --flags: flags after a script belong to it until a pipe, && or ;
    let script = null;
    for (const w0 of words) {
      if (/^(\||&&|;|\|\|)$/.test(w0)) { script = null; continue; }
      const w = strip(clean(w0));
      if (/\.mjs$/.test(w)) { script = PLACEHOLDER.test(w) ? null : w; continue; }
      const f = w0.match(/^--([a-z][a-z0-9-]*)(=.*)?$/);
      if (f && script) refs.push({ kind: 'flag', line: c.line, script, flag: f[1] });
    }
    for (const raw of words) {
      for (const v of raw.matchAll(/var\((--[a-z0-9-]+)/g)) refs.push({ kind: 'token', line: c.line, name: v[1] });
      const w = strip(clean(raw));
      if (!w || PLACEHOLDER.test(w) || OUTPUT.test(w) || !EXT.test(w)) continue;
      if (w.includes('/')) { if (SOURCE_SEG.test(w) || /^(scripts|references|assets|schemas)\b/.test(w) || /\.(mjs|sh)$/.test(w)) refs.push({ kind: 'path', line: c.line, path: w }); }
      else if (/\.(mjs|sh)$/.test(w)) refs.push({ kind: 'script', line: c.line, name: w });
    }
  }
  // a bare `--flag` span belongs to the only script named on that line (several or none: not checked)
  const byLine = new Map();
  for (const c of codeChunks(md)) if (!c.block) (byLine.get(c.line) || byLine.set(c.line, []).get(c.line)).push(c.text);
  for (const [line, spans] of byLine) {
    const scripts = [...new Set(spans.flatMap(t => t.split(/\s+/)).map(w => strip(clean(w))).filter(w => /\.mjs$/.test(w) && !PLACEHOLDER.test(w)))];
    if (scripts.length !== 1) continue;
    for (const t of spans) { const f = t.match(/^--([a-z][a-z0-9-]*)(=\S*)?$/); if (f) refs.push({ kind: 'flag', line, script: scripts[0], flag: f[1] }); }
  }
  return dedupe(refs);
}

function dedupe(refs) {
  const seen = new Set();
  return refs.filter(r => { const k = JSON.stringify(r); if (seen.has(k)) return false; seen.add(k); return true; });
}

/**
 * Resolve refs for one document.
 * @param refs  from extractRefs
 * @param ctx   { candidates(path) → string[] (repo files or dirs the path may mean, best first),
 *                byName(name) → string[], readSource(p) → string|null, tokens: Set<string>|null }
 * @returns     [{ line, kind, ref, msg }]
 */
export function resolveRefs(refs, ctx) {
  const issues = [];
  for (const r of refs) {
    if (r.kind === 'path' && !ctx.candidates(r.path).length) issues.push({ line: r.line, kind: 'path', ref: r.path, msg: `yol yok: ${r.path}` });
    if (r.kind === 'script' && !ctx.byName(r.name).length) issues.push({ line: r.line, kind: 'script', ref: r.name, msg: `betik yok: ${r.name}` });
    if (r.kind === 'flag') {
      const found = r.script.includes('/') ? ctx.candidates(r.script) : ctx.byName(r.script);
      if (!found.length) { issues.push({ line: r.line, kind: 'path', ref: r.script, msg: `betik yok: ${r.script}` }); continue; }
      const re = new RegExp(`--${r.flag}(?![a-z0-9-])|['"\`]${r.flag}['"\`]`);
      if (!found.some(p => re.test(ctx.readSource(p) || ''))) issues.push({ line: r.line, kind: 'flag', ref: `${r.script} --${r.flag}`, msg: `${r.script.split('/').pop()} --${r.flag} bayrağını tanımıyor` });
    }
    if (r.kind === 'token' && ctx.tokens && !ctx.tokens.has(r.name)) issues.push({ line: r.line, kind: 'token', ref: r.name, msg: `token tanımlı değil: ${r.name}` });
  }
  const seen = new Set();
  return issues.filter(i => { const k = `${i.kind}|${i.ref}`; if (seen.has(k)) return false; seen.add(k); return true; });
}

/** CSS custom property names defined or emitted in a source text (`--name:` or '--name'). */
export function tokenNames(src) {
  const out = new Set();
  for (const m of src.matchAll(/(--[a-z][a-z0-9-]*)\s*:/g)) out.add(m[1]);
  for (const m of src.matchAll(/['"`](--[a-z][a-z0-9-]*)/g)) out.add(m[1]);
  return out;
}
