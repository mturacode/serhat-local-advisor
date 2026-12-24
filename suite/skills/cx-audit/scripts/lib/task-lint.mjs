/**
 * cx-audit / lib/task-lint.mjs — R9: participant tasks that lead (references/task-writing.md).
 *
 * A task measures findability only if it describes the need, not the path. Three signals, all warnings:
 *   echo      the prompt repeats a menu or button label from 01-extract (navLinks, buttons) word for word
 *   steps     the prompt gives the route: numbered steps, arrows, "X'e gidin", "önce … sonra", "menüden", "tıklayın"
 *   questions too many questions in one task or one session (house defaults, overridable in the plan's `limits`)
 * Behaviour follows NN/g's task-writing guidance and its review of AI research tools (leading tasks, too many
 * questions); thresholds are this repo's defaults, not NN/g numbers.
 *
 * Plan file (tests/<name>/tasks.json):
 *   { "method": "recall|moderated|unmoderated|first-click", "status": "PLAN|EXECUTED",
 *     "tasks": [{ "id": "T1", "prompt": "…", "questions"?: ["…"] }], "questions"?: ["…"], "limits"?: {…} }
 * 04b-frame/ia.json tasks use the same { id, prompt } shape. Pure functions; the CLI is ../task-lint.mjs.
 */
import { readdirSync, readFileSync, existsSync, statSync } from 'node:fs';
import { join } from 'node:path';

export const LIMITS = { perTask: 3, perPlan: 12, tasks: 8 };

const arr = (x) => (Array.isArray(x) ? x : []);
export const fold = (s) => String(s ?? '').toLocaleLowerCase('tr-TR')
  .replace(/ı/g, 'i').replace(/ğ/g, 'g').replace(/ü/g, 'u').replace(/ş/g, 's').replace(/ö/g, 'o').replace(/ç/g, 'c')
  .normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[’‘`´]/g, "'").replace(/\s+/g, ' ').trim();

/** Menu and button labels from 01-extract/<site>/*-dom.json. Returns [{ label, kind, site }], unique per label. */
export function extractLabels(extractDir) {
  const out = new Map();
  if (!extractDir || !existsSync(extractDir)) return [];
  for (const site of readdirSync(extractDir)) {
    const d = join(extractDir, site);
    if (!statSync(d).isDirectory()) continue;
    for (const f of readdirSync(d).filter(x => x.endsWith('-dom.json'))) {
      let dom; try { dom = JSON.parse(readFileSync(join(d, f), 'utf-8')); } catch { continue; }
      const add = (text, kind) => { const t = String(text ?? '').replace(/\s+/g, ' ').trim(); if (t.length >= 3 && t.length <= 40 && !out.has(fold(t))) out.set(fold(t), { label: t, kind, site }); };
      arr(dom?.navLinks).forEach(l => add(l?.text, 'menu'));
      arr(dom?.buttons?.variants).forEach(b => add(b?.text, 'button'));
    }
  }
  return [...out.values()];
}

/** Button, link, tab and menu-item labels from a prototype's HTML (the labels a route's participants will see). */
export function htmlLabels(html, site = 'prototype') {
  const out = new Map();
  const strip = (s) => s.replace(/<[^>]*>/g, ' ').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/&[a-z]+;|&#\d+;/g, '').replace(/\s+/g, ' ').trim();
  const re = /<(button|a)\b[^>]*>([\s\S]*?)<\/\1>|<(\w+)\b[^>]*role="(tab|menuitem)"[^>]*>([\s\S]*?)<\/\3>/gi;
  for (const m of String(html ?? '').matchAll(re)) {
    const t = strip(m[2] ?? m[5] ?? ''), kind = m[1] ? (m[1].toLowerCase() === 'a' ? 'link' : 'button') : m[4];
    if (t.length >= 3 && t.length <= 40 && !out.has(fold(t))) out.set(fold(t), { label: t, kind, site });
  }
  return [...out.values()];
}

/** Labels the prompt repeats as a whole phrase (a suffix after a multi-word label still counts: "Hemen teklif alın"). */
export function echoes(prompt, labels) {
  const p = ` ${fold(prompt).replace(/[^\p{L}\p{N}' ]+/gu, ' ')} `;
  return arr(labels).filter(l => {
    const k = fold(l.label ?? l).replace(/[^\p{L}\p{N}' ]+/gu, ' ').trim();
    if (!k) return false;
    // A one-word label ("Fiyat") is often the user's own word: only the bare word or an apostrophe suffix ("Kasko'yu") counts.
    const suffix = k.includes(' ') ? "('?[a-z]{0,4})?" : "('[a-z]{1,4})?";
    const re = new RegExp(`(^|[^\\p{L}\\p{N}])${k.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}${suffix}(?=[^\\p{L}\\p{N}]|$)`, 'u');
    return re.test(p);
  });
}

// Navigation verbs (imperative, tr + en). "bulun" and "find" are a goal, not a route, and are not listed.
const NAV = /(^|[^\p{L}])(gidin|gidiniz|git|tiklayin|tiklayiniz|tikla|basin|dokunun|dokun|secin|seciniz|acin|girin|kaydirin|navigate|click|tap|go to|scroll|select|open)(?=[^\p{L}]|$)/gu;
const SEQ = /(^|[^\p{L}])(once|sonra|ardindan|daha sonra|en son|first|then|next|after that|finally)(?=[^\p{L}]|$)/u;
const UI = /(^|[^\p{L}])((menu|sekme|buton|dugme|baglanti|button)\p{L}*|linke?|linkine|tab|bolumune|sayfasina)(?=[^\p{L}]|$)/u;

/** Route-giving instructions. Returns the reasons found (empty = fine). */
export function stepwise(prompt) {
  const raw = String(prompt ?? ''), p = fold(raw), why = [];
  const numbered = (raw.match(/(^|\s)\d+[.)]\s/g) || []).length;
  if (numbered >= 2) why.push(`${numbered} numaralı adım`);
  if (/→|->|›|»|\s>\s/.test(raw)) why.push('ok ile yol tarif ediyor');
  const nav = [...p.matchAll(NAV)].map(m => m[2]);
  if (UI.test(p)) why.push('arayüz öğesini adıyla gösteriyor (menü, sekme, buton)');
  if (nav.length >= 2) why.push(`${nav.length} gezinme fiili (${[...new Set(nav)].join(', ')})`);
  else if (nav.length && SEQ.test(p)) why.push(`sıra kelimesiyle gezinme fiili (${nav[0]})`);
  return why;
}

const qCount = (s) => (String(s ?? '').match(/\?/g) || []).length;

/** Lint one plan. opts: { labels: extractLabels() }. Returns { warnings, errors, tasks }. */
export function lintPlan(plan, { labels = [] } = {}) {
  const errors = [], warnings = [], tasks = arr(plan?.tasks);
  const lim = { ...LIMITS, ...(plan?.limits || {}) };
  if (!tasks.length) errors.push('no tasks');
  let total = arr(plan?.questions).length;
  const rows = tasks.map(t => {
    const w = t?.id || '(task without id)';
    if (!t?.prompt) errors.push(`${w}: prompt empty`);
    const echo = echoes(t?.prompt, labels), steps = stepwise(t?.prompt);
    const q = qCount(t?.prompt) + arr(t?.questions).length;
    total += q;
    if (echo.length) warnings.push(`${w}: görev metni extract etiketini birebir tekrar ediyor (R9): ${echo.map(l => `"${l.label}" (${l.kind}, ${l.site})`).join(', ')}; ihtiyacı anlatın, etiketi değil`);
    if (steps.length) warnings.push(`${w}: adım adım yönerge (R9): ${steps.join('; ')}; hedefi verin, yolu katılımcı bulsun`);
    if (q > lim.perTask) warnings.push(`${w}: ${q} soru; görev başına en çok ${lim.perTask} (R9)`);
    return { id: t?.id, echo: echo.map(l => l.label), steps, questions: q };
  });
  if (tasks.length > lim.tasks) warnings.push(`${tasks.length} görev; bir oturumda en çok ${lim.tasks} (R9)`);
  if (total > lim.perPlan) warnings.push(`toplam ${total} soru; oturum başına en çok ${lim.perPlan} (R9)`);
  return { errors, warnings, tasks: rows, totalQuestions: total, limits: lim };
}

/** Task plans in a project: 04b-frame/ia.json and tests/<name>/tasks.json under 03-audit and every concept route. */
export function findPlans(proj) {
  const out = [];
  const ia = join(proj, '04b-frame', 'ia.json');
  if (existsSync(ia)) out.push({ file: ia, stage: 'frame', kind: 'tree' });
  const tests = (dir, stage) => { const t = join(dir, 'tests'); if (!existsSync(t)) return; for (const n of readdirSync(t)) { const f = join(t, n, 'tasks.json'); if (existsSync(f)) out.push({ file: f, stage, kind: n }); } };
  tests(join(proj, '03-audit'), 'audit');
  const c = join(proj, '05-concepts');
  if (existsSync(c)) for (const r of readdirSync(c).filter(d => /^[A-D]-/.test(d))) tests(join(c, r), 'concepts');
  return out;
}
