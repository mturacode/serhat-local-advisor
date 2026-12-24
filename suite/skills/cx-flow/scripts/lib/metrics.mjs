/**
 * cx-flow / lib/metrics.mjs — flow metrics from the manifest (R14). Zero dependencies.
 *
 * Measured, not felt: per stage the working time (start → done), the wait at the gate (done → first approval),
 * rejections, --force uses, lint rounds that refused `done`, and reopenings (a finished stage started again, or
 * approved again after a change). Sources, in order:
 *   - manifest.events (written by cx.mjs since R14): exact counts
 *   - older projects: startedAt / finishedAt / approval / approvalHistory / rejections, plus DECISIONS.md lines
 *     for --force; lint rounds were not recorded then and stay null ("no record"), never 0
 */

export const EVENT_TYPES = ['start', 'reopen', 'done', 'lint_fail', 'force', 'approve', 'reject', 'skip'];
const ISO = /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?Z$/;
const ms = (a, b) => (a && b ? Date.parse(b) - Date.parse(a) : null);

/** problems in manifest.events: unknown type or stage, bad time; forced steps without a reason are warnings */
export function checkEvents(events, stageIds) {
  const errors = [], warnings = [];
  if (events == null) return { errors, warnings };
  if (!Array.isArray(events)) return { errors: ['manifest.events is not a list'], warnings };
  events.forEach((e, i) => {
    const at = `events[${i}]`;
    if (!EVENT_TYPES.includes(e?.type)) errors.push(`${at}: unknown type ${JSON.stringify(e?.type)}`);
    if (!stageIds.includes(e?.stage)) errors.push(`${at}: unknown stage ${JSON.stringify(e?.stage)}`);
    if (!ISO.test(e?.at || '')) errors.push(`${at}: "at" is not an ISO time`);
    if (e?.type === 'lint_fail' && !(Number.isInteger(e.errors) && e.errors >= 0)) errors.push(`${at}: lint_fail needs an error count`);
    if (e?.type === 'force' && !String(e.note || '').trim()) warnings.push(`${e.stage}: ${e.cmd || 'step'} --force without a reason (--note)`);
  });
  return { errors, warnings };
}

/** legacy --force count per stage from DECISIONS.md ("<stage> closed with lint errors (--force)", "(core stage, --force)") */
function legacyForce(decisions, id) {
  return decisions.split('\n').filter(l => /--force/.test(l) && new RegExp(`— ${id} `).test(l)).length;
}

export function stageMetrics(m, stageDefs, decisions = '') {
  const events = Array.isArray(m.events) ? m.events : null;
  const rows = [];
  for (const d of stageDefs) {
    const s = m.stages?.[d.id] || { status: 'pending' };
    if (s.status === 'pending' && !(events || []).some(e => e.stage === d.id)) continue;
    const ev = (events || []).filter(e => e.stage === d.id);
    const approvals = [...(s.approvalHistory || []), ...(s.approval ? [s.approval] : [])].sort((a, b) => Date.parse(a.at) - Date.parse(b.at));
    const firstApproval = approvals[0]?.at || null;
    const count = (t) => ev.filter(e => e.type === t).length;
    const r = {
      stage: d.id, dir: d.dir, status: s.status, gate: !!d.gate,
      workMs: ms(s.startedAt, s.finishedAt),
      waitMs: d.gate && firstApproval && s.finishedAt ? Math.max(0, ms(s.finishedAt, firstApproval)) : null,
      approvals: approvals.length,
      rejections: (s.rejections || []).length,
      force: events ? count('force') : legacyForce(decisions, d.id),
      lintRounds: events ? count('lint_fail') : null,
      // reopened: started again after finishing, or approved again (each re-approval follows a change)
      reopened: events ? count('reopen') + Math.max(0, approvals.length - 1) : Math.max(0, approvals.length - 1),
      source: events ? 'events' : 'manifest',
    };
    if (s.startedAt && s.finishedAt && r.workMs < 0) r.note = 'finishedAt is before startedAt';
    rows.push(r);
  }
  const sum = (k) => rows.reduce((n, r) => (r[k] == null ? n : n + r[k]), 0);
  const totals = { stages: rows.length, workMs: sum('workMs'), waitMs: sum('waitMs'), approvals: sum('approvals'), rejections: sum('rejections'),
    force: sum('force'), lintRounds: rows.some(r => r.lintRounds != null) ? sum('lintRounds') : null, reopened: sum('reopened') };
  // rework: share of stages that needed another round (rejected, refused by lint, or reopened)
  const reworked = rows.filter(r => r.rejections || r.lintRounds || r.reopened).length;
  totals.reworkShare = rows.length ? Math.round((reworked / rows.length) * 100) / 100 : 0;
  return { slug: m.slug, client: m.client, source: events ? 'events' : 'manifest', rows, totals };
}

export function dur(v) {
  if (v == null) return '—';
  if (v < 1000) return `${v} ms`;
  const s = Math.round(v / 1000); if (s < 60) return `${s} sn`;
  const mi = Math.round(s / 60); if (mi < 60) return `${mi} dk`;
  const h = Math.floor(mi / 60); return h < 24 ? `${h} sa ${mi % 60} dk` : `${Math.floor(h / 24)} g ${h % 24} sa`;
}

export function toMarkdown(r) {
  const n = (v) => (v == null ? 'kayıt yok' : String(v));
  const L = [`# Akış metrikleri — ${r.client || r.slug}`, '',
    r.source === 'events' ? 'Kaynak: manifest.events (cx.mjs geçişleri).'
      : 'Kaynak: manifest zaman damgaları ve DECISIONS.md; olay kaydı yok, lint turları "kayıt yok".', '',
    '| Aşama | Durum | Çalışma | Kapıda bekleme | Onay | Ret | --force | Lint turu | Geri açılma |', '|---|---|---|---|---|---|---|---|---|'];
  for (const x of r.rows) L.push(`| ${x.dir} | ${x.status} | ${dur(x.workMs)} | ${x.gate ? dur(x.waitMs) : '—'} | ${x.approvals} | ${x.rejections} | ${x.force} | ${n(x.lintRounds)} | ${x.reopened} |`);
  const t = r.totals;
  L.push(`| **Toplam (${t.stages})** | | ${dur(t.workMs)} | ${dur(t.waitMs)} | ${t.approvals} | ${t.rejections} | ${t.force} | ${n(t.lintRounds)} | ${t.reopened} |`, '',
    `Yeniden iş payı: ${Math.round(t.reworkShare * 100)}% (ret, lint turu ya da geri açılma görmüş aşama).`,
    'Çalışma süresi `start` ile `done` arası duvar saatidir; ara verilen zamanı da sayar. Bekleme, `done` ile ilk onay arasıdır.');
  if (r.rows.some(x => x.workMs != null && x.workMs < 1000)) L.push('1 saniyenin altındaki çalışma süreleri, aşamanın betikle tek seferde açılıp kapandığını gösterir; emek süresi değildir.');
  return L.join('\n') + '\n';
}
