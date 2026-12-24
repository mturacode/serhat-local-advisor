/**
 * cx-audit / lib/test-kit.mjs — T6: RITE test rounds and standard scales (references/rite-test.md).
 *
 * 03-audit/test-kit/tasks.json (built from 04b-frame/flows.json; prompts and targets are kept across rebuilds)
 *   { "method": "moderated", "status": "PLAN", "route": "B-elevate", "round": { "participants": 5, "quantMin": 20 },
 *     "tasks": [{ "id": "T1", "kind": "usability", "flow": "F1", "screens": [...], "success": "done", "observe": [...],
 *                 "prompt": "…", "promptSource": "…", "questions": ["<SEQ>"] },
 *               { "id": "FC1", "kind": "first-click", "flow": "F1", "step": "F1-3", "screen": "step-1", "prompt": "…", "target": "…" }],
 *     "questions": ["<UMUX-Lite 1>", "<UMUX-Lite 2>"] }
 *   The file keeps task-lint's plan shape, so R9 (lib/task-lint.mjs) lints every prompt and the question load.
 *
 * 03-audit/test-kit/rite-log.json
 *   { "status": "NOT_EXECUTED|IN_PROGRESS|EXECUTED",
 *     "sessions": [{ "id": "S01", "round": 1, "participant": "P01", "commit": "<git commit the participant saw>",
 *                    "synthetic"?: true, "label"?: "SENTETİK PİLOT",
 *                    "tasks": [{ "task": "T1", "completed": true, "seq": 5 }, { "task": "FC1", "firstClick": "correct|wrong" }],
 *                    "umuxLite": [6, 5], "observations": [{ "task": "T1", "note": "…" }],
 *                    "changes": [{ "change": "…", "rationale": "…", "commit": "<new commit>" }] }],
 *     "claims": [{ "text": "…", "quantitative": true }] }
 *
 * Scales: SEQ (Sauro & Dumas 2009), one 7-point item after each task, score = mean. UMUX-Lite (Lewis, Utesch & Maher
 * 2013), two 7-point items at session end, raw = (i1 + i2 − 2) · 100/12, SUS-comparable = 0.65 · raw + 22.9.
 * Nothing here generates participants, answers or scores: without real sessions every summary is NOT_EXECUTED.
 */
import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { screensOf } from '../../../concept-studio/scripts/lib/flows.mjs';
import { wilson } from '../../../concept-studio/scripts/recall-score.mjs';
import { extractLabels, fold, htmlLabels, lintPlan } from './task-lint.mjs';

export const ROUND_SIZE = 5, QUANT_MIN = 20;
export const STATUSES = ['NOT_EXECUTED', 'IN_PROGRESS', 'EXECUTED'];
export const SEQ = {
  item: 'Genel olarak bu görevi tamamlamak ne kadar zor ya da kolaydı?', min: 1, max: 7,
  anchors: { 1: 'Çok zor', 7: 'Çok kolay' }, source: 'Sauro ve Dumas 2009, Single Ease Question',
};
export const UMUX_LITE = {
  items: ['Bu sistemin özellikleri ihtiyaçlarımı karşılıyor.', 'Bu sistemi kullanmak kolay.'], min: 1, max: 7,
  anchors: { 1: 'Kesinlikle katılmıyorum', 7: 'Kesinlikle katılıyorum' }, source: 'Lewis, Utesch ve Maher 2013, UMUX-LITE',
};
const COMMIT = /^[0-9a-f]{7,40}$/;
const SYN_LABEL = /sentetik|synthetic/; // matched on fold(): Turkish İ/ı and English I both fold to i

const arr = (x) => (Array.isArray(x) ? x : []);
const r2 = (x) => Math.round(x * 100) / 100;
const likert = (v) => Number.isInteger(v) && v >= 1 && v <= 7;
const mean = (xs) => xs.reduce((a, b) => a + b, 0) / xs.length;
const median = (xs) => { const s = [...xs].sort((a, b) => a - b), m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; };

/** A synthetic pilot row: flagged synthetic or a participant id starting with SYN- / SYN_. */
export const isSynthetic = (s) => s?.synthetic === true || /^syn[-_]/i.test(String(s?.participant ?? ''));
/** Real participants who refused AI processing (screener 7): their words are coded and analysed by people only. */
export const aiConsentRefused = (log) => new Set(arr(log?.sessions).filter(s => !isSynthetic(s) && s?.participant && s.aiConsent === false).map(s => s.participant));

/** SEQ for one task: mean and median of 1..7 integer answers. Throws on a value outside the published scale. */
export function seqScore(values) {
  const xs = arr(values);
  const bad = xs.filter(v => !likert(v));
  if (bad.length) throw new RangeError(`SEQ answers must be integers 1..7, got ${bad.join(', ')}`);
  return xs.length ? { n: xs.length, mean: r2(mean(xs)), median: median(xs) } : { n: 0, mean: null, median: null };
}

/** UMUX-Lite for one participant: raw 0..100 and the SUS-comparable regression score (22.9..87.9). */
export function umuxLite(i1, i2) {
  if (!likert(i1) || !likert(i2)) throw new RangeError(`UMUX-Lite items must be integers 1..7, got ${i1}, ${i2}`);
  const raw = (i1 + i2 - 2) * 100 / 12;
  return { raw, sus: 0.65 * raw + 22.9 };
}

/** Mean UMUX-Lite over participants. pairs: [[i1, i2], …]. */
export function umuxLiteMean(pairs) {
  const s = arr(pairs).map(([a, b]) => umuxLite(a, b));
  return s.length ? { n: s.length, raw: r2(mean(s.map(x => x.raw))), sus: r2(mean(s.map(x => x.sus))) } : { n: 0, raw: null, sus: null };
}

/** Key screens for first-click tasks: the flow's entry step and every step that carries a decision. */
export const keySteps = (flow) => arr(flow?.steps).filter((st, i) => st?.screen && (i === 0 || st.decision));

/**
 * Build the kit from flows.json. Only flows with prototype !== false are tested.
 * opts: { route, html (route prototype), ia (04b-frame/ia.json), previous (old tasks.json), log (recorded sessions), recall (path or null) }
 * Prompts and first-click targets are never written by the builder: they come from the previous kit (matched by flow
 * or step id) or, for a usability task, from the flow's ia.json tree-test task. A missing one stays null and fails lint.
 */
export function buildKit(flows, { route = null, html = null, ia = null, previous = null, log = null, recall = null } = {}) {
  const identity = (kind, ...parts) => [kind, ...parts.map(encodeURIComponent)].join(':');
  const previousTasks = arr(previous?.tasks);
  const previousByKey = new Map(previousTasks.map(t => [
    t.kind === 'usability' ? identity('T', t.flow) : identity('FC', t.flow, t.step), t,
  ]));
  const recorded = new Set(arr(log?.sessions).flatMap(s => [...arr(s?.tasks), ...arr(s?.observations)].map(t => t?.task).filter(Boolean)));
  for (const id of recorded) if (!previousTasks.some(t => t.id === id)) {
    throw new Error('cannot rebuild: recorded task ' + id + ' has no definition in the previous tasks.json');
  }
  const reserved = new Set([...previousTasks.map(t => t.id), ...recorded]);
  const idFor = (prior, key) => {
    if (prior?.id) return prior.id;
    let id = key;
    for (let n = 2; reserved.has(id); n++) id = key + ':' + n;
    reserved.add(id);
    return id;
  };
  const usability = [], firstClick = [];
  for (const f of arr(flows?.flows)) {
    if (f?.prototype === false || !arr(f.steps).length) continue;
    const key = identity('T', f.id), p = previousByKey.get(key), g = arr(ia?.tasks).find(t => t?.flow === f.id && t.prompt);
    const steps = arr(f.steps);
    usability.push({
      id: idFor(p, key), kind: 'usability', flow: f.id, job: f.job ?? null,
      screens: steps.map(s => s.screen), success: steps[steps.length - 1].screen,
      observe: steps.flatMap(s => arr(s.branches).map(b => ({ step: s.id, kind: b.kind, label: b.label }))),
      prompt: p?.prompt ?? g?.prompt ?? null,
      promptSource: p?.prompt ? (p.promptSource ?? 'tasks.json') : g ? `04b-frame/ia.json ${g.id}` : null,
      questions: [SEQ.item],
    });
    for (const st of keySteps(f)) {
      const key = identity('FC', f.id, st.id), q = previousByKey.get(key);
      firstClick.push({
        id: idFor(q, key), kind: 'first-click', flow: f.id, step: st.id, screen: st.screen,
        decision: st.decision ?? null, prompt: q?.prompt ?? null, promptSource: q?.prompt ? (q.promptSource ?? 'tasks.json') : null,
        target: q?.target ?? null,
      });
    }
  }
  const active = [...usability, ...firstClick];
  const archived = previousTasks.filter(t => recorded.has(t.id) && !active.some(a => a.id === t.id));
  return {
    $comment: 'Generated by cx-audit/scripts/test-kit.mjs build from 04b-frame/flows.json. Edit prompts and first-click targets here; a rebuild keeps them.',
    method: 'moderated', status: 'PLAN', route, prototype: route ? `05-concepts/${route}/prototype/index.html` : null,
    source: '04b-frame/flows.json', screensInPrototype: html ? screensOf(html).length : null,
    round: { participants: ROUND_SIZE, quantMin: QUANT_MIN }, recall,
    scales: { seq: SEQ, umuxLite: UMUX_LITE },
    tasks: [...active, ...archived.map(t => ({ ...t, archived: true }))], questions: [...UMUX_LITE.items],
  };
}

/** Validate a kit. ctx: { labels (task-lint labels), screens (data-screen ids of the route prototype) }. R9 runs here. */
export function checkKit(kit, { labels = [], screens = null } = {}) {
  const errors = [], warnings = [];
  if (!kit || !arr(kit.tasks).length) return { errors: ['test kit has no tasks (run test-kit.mjs build)'], warnings };
  if (!['PLAN', 'EXECUTED'].includes(kit.status)) errors.push(`status "${kit.status}" must be PLAN or EXECUTED`);
  const have = screens ? new Set(screens) : null;
  const ids = new Set();
  for (const t of kit.tasks) {
    const w = t?.id || '(task without id)';
    if (!t?.id) errors.push(`${w}: id missing`); else if (ids.has(t.id)) errors.push(`${w}: duplicate task id`); else ids.add(t.id);
    if (!['usability', 'first-click'].includes(t?.kind)) errors.push(`${w}: kind must be usability or first-click`);
    if (t?.archived === true) continue; // historical definitions may refer to removed prototype screens
    if (!t?.prompt) errors.push(`${w}: prompt missing; write a scenario that names the need, not the path (references/task-writing.md)`);
    if (t?.kind === 'usability') {
      if (!arr(t.questions).includes(SEQ.item)) errors.push(`${w}: SEQ is not asked after the task (scales.seq.item, verbatim)`);
      for (const s of arr(t.screens)) if (have && !have.has(s)) errors.push(`${w}: screen "${s}" is not a data-screen in the ${kit.route} prototype`);
    }
    if (t?.kind === 'first-click') {
      if (!t.target) errors.push(`${w}: target missing; write what counts as a correct first click on ${t.screen}`);
      if (have && t.screen && !have.has(t.screen)) errors.push(`${w}: screen "${t.screen}" is not a data-screen in the ${kit.route} prototype`);
    }
  }
  if (!UMUX_LITE.items.every(i => arr(kit.questions).includes(i))) errors.push('UMUX-Lite is not asked at session end (both items in questions, verbatim)');
  const active = kit.tasks.filter(t => t?.archived !== true);
  if (!active.some(t => t?.kind === 'usability')) errors.push('no usability task; tasks come from the prototyped flows in flows.json');
  const r9 = lintPlan({ ...kit, tasks: active }, { labels });
  return { errors: [...errors, ...r9.errors.filter(e => !/prompt empty$/.test(e))], warnings: [...warnings, ...r9.warnings] };
}

/** Real (non-synthetic) participant ids in the log. */
export const realParticipants = (log) => new Set(arr(log?.sessions).filter(s => !isSynthetic(s) && s?.participant).map(s => s.participant));

/**
 * Validate rite-log.json. ctx: { kit }. Errors: a session without participant id or prototype commit, a synthetic
 * pilot row without its label, a quantitative claim under QUANT_MIN real participants, values off the scales,
 * a change without rationale, a status that contradicts the sessions.
 */
export function checkLog(log, { kit = null } = {}) {
  const errors = [], warnings = [];
  if (!log || typeof log !== 'object') return { errors: ['rite-log.json missing or not an object'], warnings, stats: null };
  if (!STATUSES.includes(log.status)) errors.push(`status "${log.status}" must be one of ${STATUSES.join(', ')}`);
  const kinds = new Map(arr(kit?.tasks).map(t => [t?.id, t?.kind]));
  const perRound = new Map();
  arr(log.sessions).forEach((s, i) => {
    const w = s?.id || `session ${i + 1}`, syn = isSynthetic(s);
    if (!s?.participant) errors.push(`${w}: participant id missing`);
    if (!COMMIT.test(String(s?.commit ?? ''))) errors.push(`${w}: prototype commit missing or not a git commit id (the version this participant saw)`);
    if (syn && !SYN_LABEL.test(fold(s?.label))) errors.push(`${w}: synthetic pilot row without its label (label: "SENTETİK PİLOT"); synthetic users only pilot the protocol`);
    if (!Number.isInteger(s?.round) || s.round < 1) errors.push(`${w}: round missing (1, 2, …)`);
    else if (!syn && s?.participant) {
      const r = perRound.get(s.round) || perRound.set(s.round, []).get(s.round);
      if (r.includes(s.participant)) errors.push(`${w}: participant ${s.participant} appears twice in round ${s.round}`);
      r.push(s.participant);
    }
    const seen = new Set();
    for (const t of arr(s?.tasks)) {
      const id = t?.task, k = kinds.get(id), at = w + '/' + id;
      if (!id) errors.push(w + ': task id missing');
      else if (seen.has(id)) errors.push(at + ': duplicate task id in session');
      else seen.add(id);
      if (id && kit && !k) errors.push(w + ': task ' + id + ' is not in tasks.json');
      if (t && Object.hasOwn(t, 'completed') && typeof t.completed !== 'boolean') errors.push(at + ': completed must be a boolean');
      else if (k === 'usability' && t?.completed === undefined) warnings.push(at + ': completion not recorded');
      if (t?.seq != null && !likert(t.seq)) errors.push(at + ': SEQ ' + t.seq + ' is outside the 1..7 scale');
      if (t?.firstClick != null && !['correct', 'wrong'].includes(t.firstClick)) errors.push(at + ': firstClick must be correct or wrong');
      if (k === 'usability' && t?.seq == null && !syn) warnings.push(at + ': SEQ not recorded');
    }
    if (s?.umuxLite != null && !(Array.isArray(s.umuxLite) && s.umuxLite.length === 2 && s.umuxLite.every(likert))) errors.push(`${w}: umuxLite must be two answers on the 1..7 scale`);
    else if (s?.umuxLite == null && !syn && s?.participant) warnings.push(`${w}: UMUX-Lite not recorded at session end`);
    if (s && Object.hasOwn(s, 'aiConsent') && typeof s.aiConsent !== 'boolean') errors.push(`${w}: aiConsent must be true or false (screener question 7)`);
    else if (!syn && s?.participant && s?.aiConsent === undefined) warnings.push(`${w}: AI processing consent (screener 7) not recorded; write aiConsent: true or false`);
    for (const o of arr(s?.observations)) if (!o?.note) errors.push(`${w}: observation without note`);
    for (const c of arr(s?.changes)) {
      if (!c?.change) errors.push(`${w}: change without description`);
      if (!c?.rationale) errors.push(`${w}: change "${c?.change ?? ''}" without rationale (RITE: which observation, why now)`);
      if (c?.change && !COMMIT.test(String(c?.commit ?? ''))) warnings.push(`${w}: change "${c.change}" has no commit for the new prototype version`);
    }
  });
  const real = realParticipants(log), synthetic = arr(log.sessions).filter(isSynthetic).length;
  if (log.status === 'NOT_EXECUTED' && real.size) errors.push(`status NOT_EXECUTED but ${real.size} real participant(s) are logged`);
  if (log.status === 'EXECUTED' && !real.size) errors.push('status EXECUTED without a real participant session');
  if (log.status === 'EXECUTED') for (const [r, ps] of perRound) if (ps.length < ROUND_SIZE) warnings.push(`round ${r} has ${ps.length} participant(s); ${ROUND_SIZE} per round is suggested`);
  for (const c of arr(log.claims)) {
    const quant = c?.quantitative === true || c?.kind === 'quantitative';
    const n = Math.min(Number.isInteger(c?.n) ? c.n : real.size, real.size);
    if (quant && n < QUANT_MIN) errors.push(`claim "${String(c?.text ?? '').slice(0, 60)}": quantitative claim from ${n} real participant(s); needs ${QUANT_MIN}+ (write it as a qualitative observation)`);
  }
  return { errors, warnings, stats: { sessions: arr(log.sessions).length, real: real.size, synthetic, rounds: perRound.size } };
}

/** findings.json rows with method usability-test must name a real participant of the log as source. */
export function checkFindings(findings, log) {
  const errors = [], real = realParticipants(log);
  const syn = new Set(arr(log?.sessions).filter(isSynthetic).map(s => s.participant));
  for (const f of arr(findings).filter(x => x?.method === 'usability-test')) {
    if (!f.source) errors.push(`${f.id}: usability-test finding without source (the participant id)`);
    else if (syn.has(f.source)) errors.push(`${f.id}: source ${f.source} is a synthetic pilot; a pilot is not evidence`);
    else if (!real.has(f.source)) errors.push(`${f.id}: source ${f.source} is not a participant in test-kit/rite-log.json`);
  }
  return { errors, warnings: [] };
}

/** Results from real sessions only. No real session → NOT_EXECUTED with no numbers. */
export function summarise(log, kit) {
  const validation = checkLog(log, { kit });
  if (validation.errors.length) throw new Error(validation.errors.join("\n"));
  const sessions = arr(log?.sessions).filter(s => !isSynthetic(s) && s?.participant);
  const synthetic = arr(log?.sessions).filter(isSynthetic).length;
  if (!sessions.length) return { status: 'NOT_EXECUTED', participants: 0, synthetic, note: 'Gerçek katılımcı oturumu yok. Skor, cevap ya da katılımcı uydurulmaz.', tasks: arr(kit?.tasks).map(t => ({ id: t.id, kind: t.kind, n: 0 })), umuxLite: { n: 0, raw: null, sus: null } };
  const people = new Set(sessions.map(s => s.participant));
  const tasks = arr(kit?.tasks).map(t => {
    const rows = sessions.flatMap(s => arr(s.tasks).filter(x => x?.task === t.id));
    if (t.kind === 'first-click') {
      const xs = rows.filter(x => ['correct', 'wrong'].includes(x.firstClick)), k = xs.filter(x => x.firstClick === 'correct').length;
      return { id: t.id, kind: t.kind, n: xs.length, correct: k, rate: xs.length ? r2(k / xs.length) : null, ci95: xs.length ? wilson(k, xs.length).map(r2) : null };
    }
    const done = rows.filter(x => typeof x.completed === 'boolean'), k = done.filter(x => x.completed).length;
    return { id: t.id, kind: t.kind, n: done.length, completed: k, completion: done.length ? r2(k / done.length) : null, ci95: done.length ? wilson(k, done.length).map(r2) : null, seq: seqScore(rows.map(x => x.seq).filter(likert)) };
  });
  const umux = umuxLiteMean(sessions.map(s => s.umuxLite).filter(u => Array.isArray(u) && u.length === 2 && u.every(likert)));
  return {
    status: log?.status === 'EXECUTED' ? 'EXECUTED' : 'IN_PROGRESS', participants: people.size, synthetic,
    quantitative: people.size >= QUANT_MIN,
    note: people.size >= QUANT_MIN ? null : `${people.size} gerçek katılımcı: sayılar yönseldir, nicel iddia için ${QUANT_MIN}+ gerekir.`,
    tasks, umuxLite: umux,
  };
}

/** findings.json drafts from real observations: method usability-test, source = participant id. Lens, category, severity stay for a human. */
export function findingDrafts(log) {
  return arr(log?.sessions).filter(s => !isSynthetic(s) && s?.participant).flatMap(s => arr(s.observations).filter(o => o?.note).map(o => ({
    id: null, method: 'usability-test', source: s.participant, title: o.note, task: o.task ?? null,
    evidence: `03-audit/test-kit/rite-log.json ${s.id ?? s.participant} (round ${s.round}, commit ${s.commit})`,
    lens: null, category: null, severity: null, status: 'draft',
  })));
}

const readJson = (p) => { if (!existsSync(p)) return null; try { return JSON.parse(readFileSync(p, 'utf-8')); } catch (e) { return { __parseError: e.message }; } };

/**
 * Project lint hook: kit + rite-log + findings.json. Returns { present, errors, warnings } with file-prefixed messages;
 * present = false when 03-audit/test-kit/ does not exist (the kit is optional; usability-test findings are still checked).
 */
export function lintProject(proj) {
  const dir = join(proj, '03-audit', 'test-kit');
  if (!existsSync(dir)) {  // no kit is fine; a usability-test finding without a log of real sessions is not
    const fd = readJson(join(proj, '03-audit', 'findings.json'));
    return { present: false, errors: Array.isArray(fd) ? checkFindings(fd, null).errors.map(m => `findings.json: ${m}`) : [], warnings: [] };
  }
  const errors = [], warnings = [];
  const kit = readJson(join(dir, 'tasks.json')), log = readJson(join(dir, 'rite-log.json')), fd = readJson(join(proj, '03-audit', 'findings.json'));
  if (kit?.__parseError) errors.push(`test-kit/tasks.json: invalid JSON: ${kit.__parseError}`);
  if (log?.__parseError) errors.push(`test-kit/rite-log.json: invalid JSON: ${log.__parseError}`);
  const html = kit?.route ? join(proj, '05-concepts', kit.route, 'prototype', 'index.html') : null;
  const src = html && existsSync(html) ? readFileSync(html, 'utf-8') : null;
  if (kit && !kit.__parseError) {
    if (kit.route && !src) errors.push(`test-kit/tasks.json: prototype ${kit.prototype} not found`);
    const labels = [...extractLabels(join(proj, '01-extract')), ...(src ? htmlLabels(src, kit.route) : [])];
    const k = checkKit(kit, { labels, screens: src ? screensOf(src) : null });
    k.errors.forEach(m => errors.push(`test-kit/tasks.json: ${m}`)); k.warnings.forEach(m => warnings.push(`test-kit/tasks.json: ${m}`));
  } else if (!kit) errors.push('test-kit/tasks.json missing (run cx-audit/scripts/test-kit.mjs build)');
  if (!log?.__parseError) {
    const l = checkLog(log, { kit: kit && !kit.__parseError ? kit : null });
    l.errors.forEach(m => errors.push(`test-kit/rite-log.json: ${m}`)); l.warnings.forEach(m => warnings.push(`test-kit/rite-log.json: ${m}`));
    if (Array.isArray(fd)) checkFindings(fd, log).errors.forEach(m => errors.push(`findings.json: ${m}`));
  }
  return { present: true, errors, warnings };
}

const md = (s) => String(s ?? '').replace(/\|/g, '\\|');

/** SCREENER.md: audience from 00-brief, flows as the behaviour filter. */
export function screenerMarkdown(kit, { brief = null, flows = null } = {}) {
  const client = brief?.client?.name ?? '';
  const tasks = arr(flows?.flows).map(f => f.task).filter(Boolean);
  return [`# Tarama anketi${client ? ` · ${client}` : ''}`, '', '<!-- generated by cx-audit/scripts/test-kit.mjs build; edit the generator inputs, not this file -->', '',
    'Durum: PLAN. Katılımcı seçilmedi ve davet gönderilmedi (NOT EXECUTED).', '',
    `- Hedef kitle (\`00-brief/brief.json\`): ${brief?.audience?.primary ?? 'brief.json audience.primary boş; bir insan doldurur'}.`,
    `- Tur başına ${ROUND_SIZE} kişi önerilir. Nicel iddia için en az ${QUANT_MIN} gerçek katılımcı gerekir.`,
    `- Test edilen prototip: \`${kit?.prototype ?? '(rota yok)'}\`.`,
    '- Kabul eşiklerini araştırmayı yürüten kişi onaylar. Bu dosya bir taslaktır.', '',
    '| # | Soru | Seçenekler | Kural |', '|---|---|---|---|',
    '| 1 | Yaşınız hangi aralıkta? | 18–27 · 28–45 · 46–60 · 60 üstü | Brief\'teki yaş aralığı dışında kalan ret |',
    '| 2 | Siz ya da yakınınız sigorta, pazar araştırması, reklam ya da kullanıcı deneyimi alanında çalışıyor mu? | Evet · Hayır | Evet ise ret |',
    `| 3 | Aşağıdakilerden hangilerini son 12 ayda kendiniz yaptınız ya da önümüzdeki 3 ayda yapmayı planlıyorsunuz? | ${tasks.map(md).join(' · ') || '(flows.json görevleri)'} · Banka hesabı aç · Hiçbiri | Akış görevlerinin hiçbiri ne yapılmış ne planlanmışsa ret; birini yapmış ya da planlıyor olmak yeter (ilk kez yapacak olan da hedef kitlededir); banka seçeneği çeldiricidir |`,
    '| 4 | Bu tür işlemleri çoğunlukla hangi cihazdan yaparsınız? | Telefon · Bilgisayar · Tablet | Kota: brief\'in birincil cihazı çoğunlukta olsun |',
    '| 5 | Son 6 ayda ücretli bir kullanıcı araştırmasına katıldınız mı? | Evet · Hayır | Evet ise ret |',
    '| 6 | Oturumun ekran ve ses kaydı alınacak; aydınlatma metnini okuyup kayda onay veriyor musunuz? | Evet · Hayır | Hayır ise ret |',
    '| 7 | Kayıtların dökümü ve analizinde yapay zekâ araçları kullanılabilir; buna ayrıca onay veriyor musunuz? | Evet · Hayır | Hayır ise ret değil: kayıt yalnız insan tarafından işlenir; oturum satırına `aiConsent: false` yazılır |', ''].join('\n');
}

/** MODERATOR.md: script, tasks with what to observe, SEQ, first-click, UMUX-Lite, RITE rules, log row. */
export function moderatorMarkdown(kit, { brief = null } = {}) {
  const client = brief?.client?.name ?? '';
  const active = arr(kit?.tasks).filter(t => t.archived !== true);
  const us = active.filter(t => t.kind === 'usability'), fc = active.filter(t => t.kind === 'first-click');
  const taskExample = JSON.stringify([{ task: us[0]?.id ?? '<görev kimliği>', completed: true, seq: '<1..7>' },
    ...(fc.length ? [{ task: fc[0].id, firstClick: '<correct|wrong>' }] : [])]);
  const observationExample = JSON.stringify([{ task: us[0]?.id ?? '<görev kimliği>', note: '…' }]);
  const anchors = (s) => `1 = ${s.anchors[1]}, 7 = ${s.anchors[7]}`;
  const L = [`# Moderatör rehberi${client ? ` · ${client}` : ''}`, '', '<!-- generated by cx-audit/scripts/test-kit.mjs build; edit tasks.json, not this file -->', '',
    'Durum: PLAN. Oturum yapılmadı (NOT EXECUTED). Görev metinleri bir insan tarafından okunmadan katılımcıya gitmez.', '',
    '## Hazırlık',
    `- Prototip: \`${kit?.prototype ?? '(rota yok)'}\`. Oturumdan önce \`git rev-parse --short HEAD\` ile commit'i alın ve oturum satırına yazın.`,
    '- Kayıt: `03-audit/test-kit/rite-log.json`. Her oturum bir satır, her değişiklik gerekçesiyle.',
    `- Tur: ${ROUND_SIZE} katılımcı önerilir. ${QUANT_MIN} gerçek katılımcıdan az veride oran ya da ortalama "yönsel" yazılır, nicel iddia yazılmaz.`, '',
    '## Giriş (yaklaşık 3 dakika)',
    '- "Bugün sizi değil, bir taslağı deniyoruz. Yanlış cevap yok."',
    '- "Düşündüklerinizi sesli söyleyin. Takıldığınızda ben yardım etmeyeceğim, çünkü nerede takıldığınızı görmek istiyoruz."',
    '- Kayıt onayını tekrar sorun. Onay yoksa oturumu bitirin.',
    '- Yapay zekâ ile işleme onayını tekrar sorun ve cevabı oturum satırına `aiConsent` olarak yazın. Hayır ise oturum sürer; döküm ve kodlama yalnız insan tarafından yapılır.', '',
    '## Isınma', '- "Son sigorta işleminizi nasıl yaptığınızı anlatır mısınız?" Cevabı not edin, yönlendirmeyin.', '',
    '## Görevler', `Her görevden sonra SEQ: "${SEQ.item}" (${anchors(SEQ)}).`, ''];
  for (const t of us) {
    L.push(`### ${t.id} · ${t.flow}`, '', `> ${t.prompt ?? 'GÖREV METNİ YOK: tasks.json içinde yazılmalı'}`, '',
      `- Başarı: katılımcı \`${t.success}\` ekranına kendi başına ulaşır.`,
      `- Beklenen yol: ${arr(t.screens).map(s => `\`${s}\``).join(' → ')}. Katılımcıya söylenmez.`);
    if (arr(t.observe).length) L.push('- Gözlenecek noktalar:', ...t.observe.map(o => `  - ${o.step} · ${o.kind}: ${o.label}`));
    L.push('- Görev sonrası SEQ cevabını ve "neden bu puan?" yanıtını yazın.', '');
  }
  if (fc.length) {
    L.push('## İlk tık görevleri', 'Ekranı açın, görevi okuyun, ilk tıklamayı kaydedin (`correct` ya da `wrong`). İlk tıklamadan sonra görevi durdurun.', '');
    for (const t of fc) L.push(`- **${t.id}** · \`${t.screen}\` (${t.step}${t.decision ? `, karar: ${t.decision}` : ''}): ${t.prompt ?? 'GÖREV METNİ YOK'} Doğru ilk tık: ${t.target ?? 'HEDEF YOK'}.`);
    L.push('');
  }
  L.push('## Kapanış: UMUX-Lite', `${anchors(UMUX_LITE)}.`, ...UMUX_LITE.items.map((x, i) => `${i + 1}. ${x}`), '',
    'Skor: ham = (m1 + m2 − 2) × 100 / 12; SUS ile karşılaştırılabilir = 0,65 × ham + 22,9 (Lewis, Utesch ve Maher 2013).', '');
  if (kit?.recall) L.push('## Mesaj hatırlama (opsiyonel)', `Rotanın hatırlama planı: \`${kit.recall}\`. Cevaplar toplandığında \`plugins/cx-studio/skills/concept-studio/scripts/recall-score.mjs\` ile puanlanır. Varyant başına en az 30 kişi gerekir, bu yüzden RITE turunun yerine geçmez.`, '');
  L.push('## RITE kuralları',
    '- Her oturumdan sonra gözlemi yazın. Nedeni açık ve düzeltmesi küçükse prototipi değiştirin; değişikliği, gerekçesini ve yeni commit\'i aynı oturum satırına yazın.',
    '- Sonraki katılımcının hangi commit\'i gördüğü kendi oturum satırında durur. Commit\'siz oturum lint hatasıdır.',
    '- Sentetik kullanıcı yalnızca protokolün pilotudur: `synthetic: true` ve `label: "SENTETİK PİLOT"` ile yazılır, skora ve bulguya girmez.',
    '- Bulgular `03-audit/findings.json` dosyasına `method: "usability-test"` ve `source: "<katılımcı kimliği>"` ile girer.', '',
    '## Oturum satırının alanları', '```json',
    '{ "id": "S01", "round": 1, "participant": "<kimlik>", "commit": "<git commit>", "aiConsent": "<true|false>",',
    '  "tasks": ' + taskExample + ',',
    '  "umuxLite": ["<1..7>", "<1..7>"], "observations": ' + observationExample + ', "changes": [{ "change": "…", "rationale": "…", "commit": "<yeni commit>" }] }',
    '```', 'Açılı parantezler yer tutucudur. "completed" örnektir; gerçek sonuca göre true ya da false yazılır. Değerler yalnız gerçek oturumdan gelir; yer tutucu kalan satır lint\'ten geçmez.', '');
  return L.join('\n');
}

/** Empty RITE log. */
export const emptyLog = () => ({
  status: 'NOT_EXECUTED',
  note: 'Oturum yapılmadı. Katılımcı, cevap ve skor uydurulmaz; oturumlar gerçek katılımcıyla yapılınca satır eklenir.',
  sessions: [], claims: [],
});
