#!/usr/bin/env node
/**
 * cx-studio / cx-flow / cx.mjs — project manifest + stage gates. Zero dependencies.
 *
 *   node cx.mjs init <slug> --client "Acme" [--route site|film|campaign|service|packaging] [--url https://acme.com] [--lang tr] [--root cx-projects]
 *   node cx.mjs routes                          the routes a job can take and the stages on each
 *   node cx.mjs status [<slug>]                 table of stages (all projects if no slug)
 *   node cx.mjs next <slug>                     next runnable stage + skill to load + inputs
 *   node cx.mjs start <slug> <stage>            mark in_progress (checks `requires`)
 *   node cx.mjs check <slug> <stage>            verify required outputs exist (exit 2 if not)
 *   node cx.mjs done <slug> <stage> [--note ""] check outputs, then mark done (or awaiting_approval if gated)
 *   node cx.mjs approve <slug> <stage> --by "Name" [--note ""] [--choice "B"]   records a digest of the stage folder (concepts: --choice is written to selection.json first)
 *   node cx.mjs reject <slug> <stage> --by "Name" --note "why"      → back to in_progress
 *   node cx.mjs skip <slug> <stage> --by "Name" [--note ""]       optional stages only (--force for others, logged)
 *   node cx.mjs path <slug> [<stage>]           print absolute dir (for scripts)
 *   node cx.mjs log <slug> "message"            append to the decision log
 *   node cx.mjs lint <slug> [<stage>|all]       quality gate (schemas, sections, traceability, stage rules)
 *   node cx.mjs metrics <slug> [--json] [--out <file.md>]   flow metrics: time per stage, gate wait, rejections,
 *                                               --force, lint rounds before done, reopenings (manifest.events)
 *   `done` runs lint for the stage and refuses on errors; `--force` overrides (logged).
 *
 * Manifest: <root>/<slug>/manifest.json. Decision log: <root>/<slug>/DECISIONS.md
 * Env: CX_ROOT overrides the project root (default ./cx-projects).
 */
import { readFileSync, writeFileSync, mkdirSync, existsSync, readdirSync, appendFileSync, statSync } from 'node:fs';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';
import { scopeFiles, digest } from './lib/approval.mjs';
import { stageMetrics, toMarkdown } from './lib/metrics.mjs';

const __dirname = dirname(fileURLToPath(import.meta.url));
const DEF = JSON.parse(readFileSync(join(__dirname, '..', 'references', 'stages.json'), 'utf-8'));
const argv = process.argv.slice(2);
const [cmd, slug, stageId] = argv;
const flag = (n, d = null) => (argv.includes('--' + n) ? argv[argv.indexOf('--' + n) + 1] : d);
const ROOT = resolve(flag('root') || process.env.CX_ROOT || DEF.projectRoot);
const now = () => new Date().toISOString();
const die = (m, code = 1) => { console.error('[cx] ' + m); process.exit(code); };

const mPath = (s) => join(ROOT, s, 'manifest.json');
const load = (s) => {
  if (!existsSync(mPath(s))) die(`no project "${s}" under ${ROOT} — run: cx.mjs init ${s} --client ... --url ...`);
  const m = JSON.parse(readFileSync(mPath(s), 'utf-8'));
  // projects created before a stage existed get it as pending (no files are created until it starts)
  for (const d of stagesOf(m)) if (!m.stages[d.id]) m.stages[d.id] = { status: 'pending', dir: d.dir, skill: d.skill, gate: d.gate, ...(d.optional ? { optional: true } : {}) };
  return m;
};
const save = (m) => { m.updatedAt = now(); writeFileSync(mPath(m.slug), JSON.stringify(m, null, 2)); writePlan(m); };

// The plan a person can read: PLAN.md is rewritten from the manifest on every change, so it cannot drift from it.
const TR = { pending: 'bekliyor', in_progress: 'sürüyor', awaiting_approval: 'onay bekliyor', approved: 'onaylandı', done: 'bitti', skipped: 'atlandı' };
function nextLines(m) {
  const ST = stagesOf(m), out = [];
  for (const d of ST.filter(d => m.stages[d.id].status === 'awaiting_approval')) out.push({ id: d.id, what: 'approve', d });
  for (const d of inProgress(m)) out.push({ id: d.id, what: 'finish', d });
  for (const d of ST.filter(d => m.stages[d.id].status === 'pending' && ready(m, d))) out.push({ id: d.id, what: d.optional ? 'optional' : 'run', d });
  return out;
}
function writePlan(m) {
  const tr = m.language === 'tr', ST = stagesOf(m), route = routeName(m);
  const mark = { pending: '[ ]', in_progress: '[~]', awaiting_approval: '[?]', approved: '[x]', done: '[x]', skipped: '[-]' };
  const L = [`# ${tr ? 'Plan' : 'Plan'} · ${m.client}`, '',
    tr ? `Rota: **${route}** (${(DEF.routes?.[route]?.title) || ''}). Bu dosyayı \`cx.mjs\` her adımda manifest'ten yeniden yazar; elle düzenlenmez.`
       : `Route: **${route}** (${(DEF.routes?.[route]?.title) || ''}). \`cx.mjs\` rewrites this file from the manifest at every step; do not edit it by hand.`, ''];
  for (const d of ST) {
    const s = m.stages[d.id];
    const who = s.status === 'approved' && s.approval ? ` · ${s.approval.by}${s.approval.choice ? ` → ${s.approval.choice}` : ''}` : s.status === 'skipped' && s.skip ? ` · ${s.skip.by}` : '';
    const og = ['in_progress', 'done', 'awaiting_approval', 'approved'].includes(s.status) ? openGates(m, d) : [];
    const built = og.length ? (tr ? ` · **onaylanmamış aşamanın üstüne kuruldu: ${og.join(', ')}**` : ` · **built on unapproved: ${og.join(', ')}**`) : '';
    L.push(`- ${mark[s.status] || '[ ]'} **${d.id}** · ${tr && d.titleTr ? d.titleTr : d.title} · \`${d.skill}\`${d.gate ? (tr ? ' · insan onayı' : ' · human gate') : ''}${d.optional ? (tr ? ' · opsiyonel' : ' · optional') : ''} · ${tr ? TR[s.status] || s.status : s.status}${who}${built}${s.stale ? (tr ? ` · **bayat: ${s.stale.because} yeniden açıldı**` : ` · **stale: ${s.stale.because} was reopened**`) : ''}`);
  }
  const nx = nextLines(m);
  L.push('', tr ? '## Sıradaki' : '## Next', '');
  const say = { approve: tr ? 'onay bekliyor (insan kararı)' : 'waiting for a person to approve', finish: tr ? 'sürüyor' : 'in progress', run: tr ? 'başlatılabilir' : 'ready to start', optional: tr ? 'opsiyonel: yapılsın mı, atlansın mı?' : 'optional: run it or skip it?' };
  if (!nx.length) L.push(tr ? '- Yapılacak adım kalmadı ya da akış bir ön koşulda bekliyor.' : '- Nothing left to run, or the flow is waiting on a prerequisite.');
  for (const n of nx) L.push(`- **${n.id}** · ${say[n.what]} · \`${n.d.skill}\` → \`${n.d.dir}/\` (${n.d.outputs.join(', ')})`);
  L.push('');
  try { writeFileSync(join(ROOT, m.slug, 'PLAN.md'), L.join('\n')); } catch {}
}
// What a stage hands to the next one, written when it closes: files, check results, open approvals, next step.
function writeHandoff(m, d, lint) {
  const base = join(ROOT, m.slug, d.dir);
  const files = existsSync(base) ? Object.keys(scopeFiles(base)).filter(f => f !== 'lint-report.json').sort() : [];
  const h = {
    stage: d.id, route: routeName(m), skill: d.skill, at: now(), status: m.stages[d.id].status,
    inputs: ancestors(m, d).map(r => ({ stage: r, dir: stageDef(r, m).dir, status: m.stages[r].status, direct: (d.requires || []).includes(r) })),
    builtOnUnapproved: openGates(m, d),
    forced: (m.events || []).filter(e => e.type === 'force' && e.stage === d.id).map(e => ({ cmd: e.cmd, note: e.note || null, at: e.at })),
    outputs: files,
    checks: [
      { check: 'required outputs', command: `cx.mjs check ${m.slug} ${d.id}`, result: checkOutputs(m, d.id).every(r => r.ok) ? 'PASS' : 'FAIL' },
      { check: 'lint', command: `cx.mjs lint ${m.slug} ${d.id}`, result: lint == null ? 'UNVERIFIED' : lint === 0 ? 'PASS' : 'FAIL' },
    ],
    approval: d.gate ? { required: true, by: m.stages[d.id].approval?.by || null } : { required: false },
    next: nextLines(m).map(n => ({ stage: n.id, action: n.what, skill: n.d.skill })),
  };
  mkdirSync(join(ROOT, m.slug, 'handoffs'), { recursive: true });
  writeFileSync(join(ROOT, m.slug, 'handoffs', `${d.id}.json`), JSON.stringify(h, null, 2) + '\n');
}
const pluginHint = (d) => d.plugin ? ` · plugin "${d.plugin}" (if the skill is not available: claude plugin install ${d.plugin}@cx-studio-marketplace)` : '';
// A route is the list of stages one kind of job passes through (stages.json `routes`). No `stages` means all of them.
const routeName = (m) => m?.route || DEF.defaultRoute || 'site';
function routeStages(name) {
  const r = (DEF.routes || {})[name] || (name === (DEF.defaultRoute || 'site') && !DEF.routes ? {} : null);
  if (!r) die(`unknown route "${name}". Routes: ${Object.keys(DEF.routes || {}).join(', ')}`);
  if (!r.stages) return DEF.stages;
  return r.stages.map(e => {
    const id = typeof e === 'string' ? e : e.id;
    const base = DEF.stages.find(s => s.id === id) || die(`route "${name}" names an unknown stage "${id}"`);
    if (typeof e === 'string') return base;
    const d = { ...base, ...e };
    if (!d.optional) delete d.optional;
    return d;
  });
}
const stagesOf = (m) => routeStages(routeName(m));
const stageDef = (id, m) => stagesOf(m).find(s => s.id === id)
  || die(DEF.stages.some(s => s.id === id) ? `stage "${id}" is not on the ${routeName(m)} route (${stagesOf(m).map(s => s.id).join(', ')})` : `unknown stage "${id}". Stages: ${stagesOf(m).map(s => s.id).join(', ')}`);
// R14: every transition is an event, so flow metrics are counted, not remembered
const event = (m, type, stage, extra = {}) => { (m.events ||= []).push({ type, stage, at: now(), ...extra }); };
const forced = (m, cmd, stage) => { if (argv.includes('--force')) event(m, 'force', stage, { cmd, note: flag('note') }); };
// times are UTC (from toISOString) and say so
const decision = (m, line) => appendFileSync(join(ROOT, m.slug, 'DECISIONS.md'), `- ${now().slice(0, 16).replace('T', ' ')} UTC — ${line}\n`);

function globExists(base, pattern) {
  const parts = pattern.split('/');
  const walk = (dir, i) => {
    if (i === parts.length) return true;
    const p = parts[i];
    if (p === '*') { if (!existsSync(dir)) return false; return readdirSync(dir).some(d => { const full = join(dir, d); return statSync(full).isDirectory() && walk(full, i + 1); }); }
    const full = join(dir, p);
    if (i === parts.length - 1) return existsSync(full) && (statSync(full).isDirectory() || statSync(full).size > 0);
    return existsSync(full) && walk(full, i + 1);
  };
  return walk(base, 0);
}
function checkOutputs(m, id) {
  const d = stageDef(id, m); const base = join(ROOT, m.slug, d.dir);
  return d.outputs.map(o => ({ output: o, ok: globExists(base, o) }));
}
// Everything a stage stands on, nearest first: its requirements and theirs, on this project's route.
function ancestors(m, d, seen = new Set()) {
  for (const r of d.requires || []) if (!seen.has(r)) { seen.add(r); const rd = stagesOf(m).find(s => s.id === r); if (rd) ancestors(m, rd, seen); }
  return [...seen];
}
// Ready means the direct requirements are closed (a forced partial run may go on). What must never be silent is a gate
// further down that no person has approved: openGates names them, and PLAN.md, next, start and the hand-off all say so.
// stages in progress, the one started last first (two can run side by side, e.g. concepts and content)
const inProgress = (m) => stagesOf(m).filter(d => m.stages[d.id].status === 'in_progress').sort((a, b) => String(m.stages[b.id].startedAt || '').localeCompare(String(m.stages[a.id].startedAt || '')));
const ready = (m, d) => (d.requires || []).every(r => ['done', 'approved', 'skipped'].includes(m.stages[r].status));
const openGates = (m, d) => ancestors(m, d).filter(r => m.stages[r].status === 'awaiting_approval' || (m.stages[r].gate && ['in_progress', 'pending'].includes(m.stages[r].status)));

const ICON = { pending: '·', in_progress: '▶', awaiting_approval: '⏸', approved: '✔', done: '✓', skipped: '–' };
function table(m) {
  console.log(`\n${m.client} (${m.slug})${m.url ? ' · ' + m.url : ''} · lang=${m.language}${routeName(m) === (DEF.defaultRoute || 'site') ? '' : ` · route=${routeName(m)}`}`);
  for (const d of stagesOf(m)) {
    const s = m.stages[d.id];
    const extra = s.status === 'approved' && s.approval ? ` by ${s.approval.by}${s.approval.choice ? ` → ${s.approval.choice}` : ''}` : '';
    const extra2 = s.status === 'skipped' && s.skip ? ` by ${s.skip.by}` : '';
    console.log(`  ${ICON[s.status] || '?'} ${d.dir.padEnd(13)} ${d.title.padEnd(62)} ${s.status}${extra}${extra2}${d.optional && s.status === 'pending' ? ' (optional)' : ''}`);
  }
}

switch (cmd) {
  case 'init': {
    if (!slug) die('usage: init <slug> --client "Name" [--route site|film|campaign|service|packaging] [--url https://...]');
    if (existsSync(mPath(slug))) die(`project ${slug} already exists`);
    const route = flag('route', DEF.defaultRoute || 'site');
    const m = { slug, client: flag('client', slug), url: flag('url', ''), language: flag('lang', 'tr'), ...(route === (DEF.defaultRoute || 'site') ? {} : { route }), createdAt: now(), updatedAt: now(), stages: {} };
    for (const d of routeStages(route)) {
      m.stages[d.id] = { status: 'pending', dir: d.dir, skill: d.skill, gate: d.gate, ...(d.optional ? { optional: true } : {}) };
      if (!d.optional) mkdirSync(join(ROOT, slug, d.dir), { recursive: true }); // optional dirs appear on start
    }
    save(m);
    writeFileSync(join(ROOT, slug, 'DECISIONS.md'), `# Decision log — ${m.client}\n\n`);
    decision(m, `project created (${[m.url, route === (DEF.defaultRoute || 'site') ? '' : `route ${route}`].filter(Boolean).join(', ') || 'no url'})`);
    console.log(`[cx] created ${join(ROOT, slug)}`); table(m);
    break;
  }
  case 'routes': {
    for (const [name, r] of Object.entries(DEF.routes || {})) {
      console.log(`\n${name}${name === DEF.defaultRoute ? ' (default)' : ''} · ${r.title || ''}`);
      console.log('  ' + routeStages(name).map(d => `${d.id}${d.gate ? ' ⏸' : ''}${d.optional ? ' (optional)' : ''}`).join(' → '));
    }
    break;
  }
  case 'status': {
    if (slug) { table(load(slug)); break; }
    if (!existsSync(ROOT)) die(`no projects under ${ROOT}`);
    for (const s of readdirSync(ROOT)) if (existsSync(mPath(s))) table(load(s));
    break;
  }
  case 'next': {
    const m = load(slug);
    const ST = stagesOf(m);
    const waiting = ST.filter(d => m.stages[d.id].status === 'awaiting_approval');
    if (waiting.length) console.log(`[cx] waiting for approval: ${waiting.map(d => d.id).join(', ')} — show the outputs and ask the person who approves; then: ${waiting.map(d => `cx.mjs approve ${slug} ${d.id} --by "<their name>"`).join(' · ')}`);
    const active = inProgress(m);
    for (const d of active) console.log(`[cx] in progress: ${d.id} → load skill "${d.skill}", write into ${join(ROOT, slug, d.dir)} (${d.outputs.join(', ')})${pluginHint(d)}`);
    const nxt = ST.filter(d => m.stages[d.id].status === 'pending' && ready(m, d));
    const core = nxt.filter(d => !d.optional), opt = nxt.filter(d => d.optional);
    const blocked = ST.filter(d => m.stages[d.id].status === 'pending' && !ready(m, d));
    for (const d of blocked) console.log(`[cx] blocked: ${d.id}${d.optional ? ' (optional)' : ''} waits for ${(d.requires || []).filter(r => !['done', 'approved', 'skipped'].includes(m.stages[r].status)).join(', ')}${d.optional ? ` · or skip it: cx.mjs skip ${slug} ${d.id} --by "<name>"` : ''}`);
    if (!nxt.length) { if (!waiting.length && !blocked.length && !active.length) console.log('[cx] nothing runnable — flow complete'); break; }
    for (const d of core) console.log(`[cx] runnable: ${d.id} (${d.title}) → skill "${d.skill}" · dir ${join(ROOT, slug, d.dir)} · inputs: ${(d.requires || []).map(r => stageDef(r, m).dir).join(', ') || 'none'} · writes: ${d.outputs.join(', ')}${pluginHint(d)}${openGates(m, d).length ? ` · would be built on unapproved ${openGates(m, d).join(', ')}` : ''}`);
    for (const d of opt) console.log(`[cx] optional: ${d.id} (${d.title}) → skill "${d.skill}"${pluginHint(d)} · ask the human whether to run it, or: cx.mjs skip ${slug} ${d.id} --by "Name"`);
    if (!core.length && ST.every(d => d.optional || ['done', 'approved', 'skipped'].includes(m.stages[d.id].status))) console.log('[cx] core flow complete');
    break;
  }
  case 'start': {
    const m = load(slug); const d = stageDef(stageId, m);
    if (!ready(m, d) && !argv.includes('--force')) die(`"${stageId}" requires ${d.requires.join(', ')} to be done/approved (use --force --note "why" to override; it is logged)`);
    mkdirSync(join(ROOT, slug, d.dir), { recursive: true });
    const was = m.stages[stageId].status;
    event(m, ['done', 'approved', 'awaiting_approval'].includes(was) ? 'reopen' : 'start', stageId, was === 'pending' ? {} : { from: was });
    if (!ready(m, d)) forced(m, 'start', stageId);
    // reopening a stage makes what was built on it stale until each is closed again
    const staled = ['done', 'approved', 'awaiting_approval'].includes(was) ? stagesOf(m).filter(x => x.id !== stageId && ancestors(m, x).includes(stageId) && ['done', 'approved', 'awaiting_approval'].includes(m.stages[x.id].status)) : [];
    for (const x of staled) m.stages[x.id].stale = { because: stageId, at: now() };
    if (staled.length) console.log(`[cx] stale now: ${staled.map(x => x.id).join(', ')} (built on ${stageId}); re-check each and run done again`);
    const wasForced = !ready(m, d), og = openGates(m, d);
    Object.assign(m.stages[stageId], { status: 'in_progress', startedAt: now() }); save(m);
    decision(m, `${stageId} started${wasForced ? ' with --force' : ''}${og.length ? ` on unapproved ${og.join(', ')}` : ''}${flag('note') ? ' — ' + flag('note') : ''}`);
    if (og.length) console.log(`[cx] note: ${stageId} is being built on ${og.join(', ')}, which no person has approved yet; PLAN.md and the hand-off will say so`);
    console.log(`[cx] ${stageId} in progress → ${join(ROOT, slug, d.dir)}`);
    break;
  }
  case 'check': {
    const m = load(slug); const rows = checkOutputs(m, stageId);
    for (const r of rows) console.log(`  ${r.ok ? '✓' : '✗'} ${r.output}`);
    process.exit(rows.every(r => r.ok) ? 0 : 2);
  }
  case 'done': {
    const m = load(slug); const d = stageDef(stageId, m); const rows = checkOutputs(m, stageId);
    const missing = rows.filter(r => !r.ok).map(r => r.output);
    if (missing.length && !argv.includes('--force')) die(`missing outputs for ${stageId}: ${missing.join(', ')}`, 2);
    if (missing.length) forced(m, 'done', stageId);
    let lintStatus = null;
    if (!argv.includes('--no-lint')) {
      const r = spawnSync(process.execPath, [join(__dirname, 'lint.mjs'), join(ROOT, slug), stageId], { stdio: 'inherit' });
      let failed = r.status === 2;
      if (failed) {
        const rep = (() => { try { return JSON.parse(readFileSync(join(ROOT, slug, d.dir, 'lint-report.json'), 'utf-8')); } catch { return null; } })();
        event(m, 'lint_fail', stageId, { errors: rep?.errors?.length ?? 0 });
        if (argv.includes('--force')) forced(m, 'done', stageId); else save(m);
      }
      // research: market-research/scripts/check-research.mjs (every sentence cited, every figure in the register) gates too
      if (stageId === 'research' && !failed) {
        const c = spawnSync(process.execPath, [join(__dirname, '..', '..', 'market-research', 'scripts', 'check-research.mjs'), join(ROOT, slug, d.dir)], { encoding: 'utf-8' });
        process.stdout.write(c.stdout || ''); process.stderr.write(c.stderr || '');
        if (c.status !== 0) {
          failed = true;
          event(m, 'lint_fail', stageId, { errors: Number(((c.stdout || '').match(/(\d+) error\(s\)/) || [])[1] || 1) });
          if (argv.includes('--force')) forced(m, 'done', stageId); else save(m);
        }
      }
      lintStatus = failed ? 2 : 0;
      if (failed && !argv.includes('--force')) die(`lint found errors in ${stageId}; fix them (see ${d.dir}/lint-report.json${stageId === 'research' ? ' and the check-research output above' : ''}) or re-run with --force and log why`, 2);
      if (failed) decision(m, `${stageId} closed with lint errors (--force)`);
    }
    const s = m.stages[stageId];
    Object.assign(s, { status: d.gate ? 'awaiting_approval' : 'done', finishedAt: now(), note: flag('note', s.note || null) });
    delete s.stale;
    event(m, 'done', stageId);
    save(m); writeHandoff(m, d, lintStatus); decision(m, `${stageId} ${s.status}${s.note ? ' — ' + s.note : ''}`);
    console.log(`[cx] ${stageId} → ${s.status}${d.gate ? ' (human gate: present the outputs and ask for approval)' : ''}`);
    break;
  }
  case 'approve':
  case 'reject': {
    const m = load(slug); const s = m.stages[stageId] || die('unknown stage');
    const by = flag('by') || die('--by "Name" is required: gates are human decisions');
    if (s.status !== 'awaiting_approval' && !argv.includes('--force')) die(`"${stageId}" is ${s.status}; only a stage awaiting approval can be ${cmd === 'approve' ? 'approved' : 'rejected'} (run done first)`);
    if (s.status !== 'awaiting_approval') forced(m, cmd, stageId);
    if (cmd === 'approve') {
      // T8: a critique item without a person's decision keeps the concept gate closed
      const cq = stageId === 'concepts' ? (() => { try { return JSON.parse(readFileSync(join(ROOT, m.slug, s.dir, 'critique.json'), 'utf-8')); } catch { return null; } })() : null;
      const open = (cq?.items || []).filter(it => !['kabul', 'ret', 'teste'].includes(it?.decision));
      if (open.length) forced(m, 'approve', stageId);
      if (open.length && !argv.includes('--force')) die(`${open.length} critique item(s) without a decision (${open.slice(0, 5).map(it => it.id).join(', ')}${open.length > 5 ? ', …' : ''}): decide them with house-taste/scripts/critique.mjs decide, then approve`);
      // the person's choice of route is part of what they approve: write it into selection.json before the folder is
      // hashed, so recording it is not a change after approval (selection.json `chosen` is what lint and Storybook read)
      const sel = join(ROOT, m.slug, s.dir, 'selection.json');
      if (stageId === 'concepts' && flag('choice') && existsSync(sel)) {
        let doc; try { doc = JSON.parse(readFileSync(sel, 'utf-8')); } catch (e) { die(`selection.json is not valid JSON (${e.message}); fix it before approving`); }
        if (doc.chosen !== flag('choice')) { doc.chosen = flag('choice'); writeFileSync(sel, JSON.stringify(doc, null, 2) + '\n'); }
      }
      // record what was approved: a digest of the stage folder, the per-file list beside the manifest
      const version = (s.approvalHistory || []).length + (s.approval ? 1 : 0) + 1;
      const files = scopeFiles(join(ROOT, m.slug, s.dir));
      const record = `approvals/${stageId}.v${version}.json`;
      mkdirSync(join(ROOT, m.slug, 'approvals'), { recursive: true });
      writeFileSync(join(ROOT, m.slug, record), JSON.stringify({ stage: stageId, dir: s.dir, version, by, at: now(), files }, null, 2) + '\n');
      if (s.approval) s.approvalHistory = [...(s.approvalHistory || []), s.approval];
      Object.assign(s, { status: 'approved', approval: { by, at: now(), note: flag('note'), choice: flag('choice'), version, scope: { sha256: digest(files), files: Object.keys(files).length, record } } });
    }
    else Object.assign(s, { status: 'in_progress', rejections: [...(s.rejections || []), { by, at: now(), note: flag('note') }] });
    event(m, cmd, stageId, { by });
    save(m); decision(m, `${stageId} ${cmd === 'approve' ? 'approved' : 'rejected'} by ${by}${flag('choice') ? ` (choice: ${flag('choice')})` : ''}${flag('note') ? ' — ' + flag('note') : ''}`);
    console.log(`[cx] ${stageId} ${cmd === 'approve' ? 'approved' : 'rejected'}`);
    break;
  }
  case 'skip': {
    const m = load(slug); const d = stageDef(stageId, m); const s = m.stages[stageId];
    const by = flag('by') || die('--by "Name" is required: skipping is a human decision');
    if (!d.optional && !argv.includes('--force')) die(`"${stageId}" is a core stage; only optional stages can be skipped (--force to override, logged)`);
    if (['done', 'approved'].includes(s.status) && !argv.includes('--force')) die(`"${stageId}" is already ${s.status}`);
    if (!d.optional || ['done', 'approved'].includes(s.status)) forced(m, 'skip', stageId);
    Object.assign(s, { status: 'skipped', skip: { by, at: now(), note: flag('note') } });
    event(m, 'skip', stageId, { by });
    save(m); decision(m, `${stageId} skipped by ${by}${d.optional ? '' : ' (core stage, --force)'}${flag('note') ? ' — ' + flag('note') : ''}`);
    console.log(`[cx] ${stageId} skipped`);
    break;
  }
  case 'path': {
    const m = load(slug); console.log(stageId ? join(ROOT, slug, stageDef(stageId, m).dir) : join(ROOT, m.slug));
    break;
  }
  case 'lint': {
    load(slug);
    const r = spawnSync(process.execPath, [join(__dirname, 'lint.mjs'), join(ROOT, slug), stageId || 'all', ...argv.filter(a => a === '--strict' || a === '--json')], { stdio: 'inherit' });
    process.exit(r.status ?? 1);
  }
  case 'metrics': {
    const m = load(slug);
    const dec = existsSync(join(ROOT, slug, 'DECISIONS.md')) ? readFileSync(join(ROOT, slug, 'DECISIONS.md'), 'utf-8') : '';
    const r = stageMetrics(m, stagesOf(m), dec);
    if (flag('out')) { writeFileSync(resolve(flag('out')), toMarkdown(r)); writeFileSync(resolve(flag('out')).replace(/\.md$/, '') + '.json', JSON.stringify({ at: now(), ...r }, null, 2) + '\n'); }
    console.log(argv.includes('--json') ? JSON.stringify(r, null, 2) : toMarkdown(r));
    break;
  }
  case 'log': {
    const words = []; for (let i = 2; i < argv.length; i++) { if (argv[i] === '--root') { i++; continue; } words.push(argv[i]); }
    const m = load(slug); decision(m, words.join(' ')); console.log('[cx] logged');
    break;
  }
  default:
    console.log(readFileSync(fileURLToPath(import.meta.url), 'utf-8').split('\n').slice(1, 21).map(l => l.replace(/^ \* ?/, '')).join('\n'));
}
