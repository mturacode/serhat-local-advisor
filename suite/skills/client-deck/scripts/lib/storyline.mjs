// client-deck / lib / storyline.mjs: the storyline of a job type as slide skeletons.
//
// assets/storylines.json lists the slides of each job type. This module reads the project (or the files a standalone
// call names), decides which stages fed the deck, and writes each slide: upstream facts verbatim where a file holds
// them, a {{WRITE_…}} token where a person must write, and a visible gap line where a stage the slide leans on was not
// run. cx-flow lint refuses a deck that still holds a {{…}} token, so nothing scaffolded can reach a client unwritten.
import { readFileSync, existsSync, readdirSync } from 'node:fs';
import { join, dirname, basename, resolve, relative } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const J = (p, d = null) => (p && existsSync(p) ? JSON.parse(readFileSync(p, 'utf-8')) : d);
export const STORY = J(join(here, '../../assets/storylines.json'));
export const TYPES = Object.keys(STORY.types);
const FLOW = J(join(here, '../../../cx-flow/references/stages.json'), { stages: [], routes: {} });

export const esc = (v) => String(v ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;');
const comment = (v) => String(v ?? '').replace(/--+/g, '—').replace(/>/g, '›');
const IMG = /\.(png|jpe?g|webp|avif|svg)$/i;
const RAN = ['done', 'awaiting_approval', 'approved'];
const OPEN_RIGHTS = /^(to-clear|unknown|not-acquired|not-cleared|reference-only)$/i;
const CAPTION_MAX = 80, CARD_MAX = 220, CELL_MAX = 90;
/**
 * The organising idea from concept-studio's IDEA.md: the first `## IDEA-NN` heading, its line ("Satır" / "Line") and its
 * one image ("Tek imge" / "Image"). null when there is no file or no IDEA-NN heading.
 */
export function parseIdea(text) {
  const t = String(text ?? ''), h = /^##\s+(IDEA-\d{2,})\b[^\n]*$/m.exec(t);
  if (!h) return null;
  const body = t.slice(h.index + h[0].length).split(/^##\s/m)[0];
  const field = (re) => { const m = re.exec(body); return m ? m[1].trim().replace(/^["“'«]+|["”'»]+$/g, '').trim() : ''; };
  const line = field(/^-\s*(?:Satır|Line)\s*:\s*(.+)$/mi), image = field(/^-\s*(?:Tek imge|Image|One image)\s*:\s*(.+)$/mi);
  const placeholder = (v) => !v || /\{\{/.test(v);
  return { id: h[1], line: placeholder(line) ? '' : line, image: placeholder(image) ? '' : image };
}

/** '<stage id>:<file> (note)' → its parts; a feed with no stage (manifest.json) is not parsed. */
const parseFeed = (feed) => { const m = /^([a-z]+):([^ (]*)\s*(\(.*\))?$/.exec(feed); return m ? { stage: m[1], file: m[2], note: m[3] || '' } : null; };

const T = {
  tr: { notRun: 'Koşulmadı', notSupplied: 'Bu sunuma verilmedi', skipped: 'Atlandı', awaiting: 'Onay bekliyor', noPerson: 'henüz hiçbir insan onaylamadı', source: 'Kaynak', sec: 'sn',
    goal: 'İş hedefi', kpi: 'Başarı ölçütü', deliverable: 'Teslim', noOst: 'Ekran yazısı yok', textOnly: 'TEXT_ONLY · panel görseli yok', board: 'Pano', boardIsPlan: 'Pano bir plandır; çekilmiş ya da render edilmiş film değildir', status: 'durum',
    fixed: 'Değişmez metin', onScreen: 'ekranda', ctaDiffers: 'Brief\'teki çağrı metni ile panodaki aynı değil', rightsOpen: 'Hakkı açık', assumption: 'Varsayım', question: 'Açık soru', owner: 'Karar sahibi',
    metric: ['Metrik', 'Başlangıç', 'Kaynak'], northStar: 'kuzey yıldızı', permit: 'İzin', route: 'Yapım yolu', undecided: 'kararlaştırılmadı', mechanism: 'mekanizma', recommended: 'Önerilen yol', notChosen: 'Yol önerildi, seçilmedi. Seçimi müşteri yapar', chosen: 'Seçilen yol',
    noFigure: 'Bu aşamanın klasöründe görsel yok', panel: 'pano paneli', figure: 'şekil', onlyBrief: 'brief', pano: 'pano' },
  en: { notRun: 'Not run', notSupplied: 'Not supplied to this deck', skipped: 'Skipped', awaiting: 'Awaiting approval', noPerson: 'no person has approved it yet', source: 'Source', sec: 's',
    goal: 'Business goal', kpi: 'Success measure', deliverable: 'Deliverable', noOst: 'No on-screen text', textOnly: 'TEXT_ONLY · no panel image', board: 'Board', boardIsPlan: 'A board is a plan, not shot or rendered film', status: 'status',
    fixed: 'Fixed wording', onScreen: 'on screen', ctaDiffers: 'The call to action in the brief and on the board are not the same', rightsOpen: 'Rights open', assumption: 'Assumption', question: 'Open question', owner: 'Decision owner',
    metric: ['Metric', 'Baseline', 'Source'], northStar: 'north star', permit: 'Permit', route: 'Production route', undecided: 'undecided', mechanism: 'mechanism', recommended: 'Recommended route', notChosen: 'A route is recommended, none is chosen. The client chooses', chosen: 'Chosen route',
    noFigure: 'This stage folder holds no image', panel: 'storyboard panel', figure: 'figure', onlyBrief: 'brief', pano: 'board' },
};

/**
 * Everything the scaffold reads. Project mode: proj holds manifest.json and stage folders. Standalone: briefPath (and
 * optionally boardPath, figures, agencyPath) with no manifest; a stage counts as supplied only when its file was named.
 */
export function context({ proj = null, briefPath = null, boardPath = null, figures = [], agencyPath = null, type = null } = {}) {
  const manifest = proj ? J(join(proj, 'manifest.json')) : null;
  const dirOf = (id) => manifest?.stages?.[id]?.dir || FLOW.stages.find(s => s.id === id)?.dir || id;
  const brief = J(briefPath || (proj && join(proj, dirOf('brief'), 'brief.json')), {});
  const agency = J(agencyPath || (proj && join(proj, dirOf('brief'), 'agency.json'))) || J(join(here, '../../../cx-flow/assets/agency.example.json'), {});
  const exampleName = J(join(here, '../../../cx-flow/assets/agency.example.json'), {})?.agency?.name;
  const route = manifest ? (manifest.route || FLOW.defaultRoute || 'site') : null;
  const routeType = route ? FLOW.routes?.[route]?.jobType || route : null;
  const briefType = brief.job?.type || null;
  const boardFile = boardPath || (proj && join(proj, dirOf('storyboard'), 'storyboard.json'));
  const board = J(boardFile);
  const onRoute = manifest ? Object.keys(manifest.stages || {}) : [];
  const supplied = new Set(['brief', ...(board ? ['storyboard'] : []), ...(figures.length ? ['journey'] : []), ...(figures.length > 1 ? ['blueprint'] : [])]);
  /** run | not-run | skipped | off-route (project) · run | not-supplied (standalone) */
  const state = (id) => {
    if (!manifest) return supplied.has(id) ? 'run' : 'not-supplied';
    const s = manifest.stages?.[id];
    if (!s) return 'off-route';
    return RAN.includes(s.status) ? 'run' : s.status === 'skipped' ? 'skipped' : 'not-run';
  };
  const lang = brief.language || manifest?.language || agency.agency?.language || 'tr';
  const stageImages = (id) => {
    const d = proj && join(proj, dirOf(id));
    return d && existsSync(d) ? readdirSync(d).filter(f => IMG.test(f)).sort((a, b) => (/curve|swimlane|lane/i.test(b) ? 1 : 0) - (/curve|swimlane|lane/i.test(a) ? 1 : 0) || a.localeCompare(b)).map(f => join(d, f)) : [];
  };
  return {
    proj, manifest, route, routeType, briefType, brief, agency, board, lang, t: T[lang] || T.en, L: (o) => (o ? o[lang] || o.en : ''),
    type: type || briefType || routeType || 'site',
    agencyName: agency.agency?.name && agency.agency.name !== exampleName ? agency.agency.name : '',
    clientName: brief.client?.name || manifest?.client || 'Client',
    boardDir: boardFile ? dirname(boardFile) : null, dirOf, state, onRoute,
    rel: (abs) => (proj ? relative(proj, abs).split(/[\\/]/).join('/') : basename(abs)),
    feedPath: (feed) => { const f = parseFeed(feed); return f ? `${proj ? dirOf(f.stage) + '/' : f.stage + ': '}${f.file}${f.note ? ' ' + f.note : ''}` : feed; },
    figures: { journey: figures[0] || stageImages('journey')[0] || null, swimlane: figures[1] || stageImages('blueprint')[0] || null },
    json: (stage, file) => (proj ? J(join(proj, dirOf(stage), file)) : null),
    idea: (() => { const f = proj && join(proj, dirOf('concepts'), 'IDEA.md'); return f && existsSync(f) ? parseIdea(readFileSync(f, 'utf-8')) : null; })(),
    conceptScreens: () => {
      const out = [], c = proj && join(proj, dirOf('concepts'));
      if (c && existsSync(c)) for (const r of readdirSync(c).sort()) {
        const s = join(c, r, 'screens');
        if (existsSync(s)) for (const f of readdirSync(s).filter(f => f.endsWith('.png')).sort()) out.push({ route: r, from: join(s, f), to: `${r}-${f}` });
      }
      return out;
    },
  };
}

/** The type a deck may be built for, or the reason it may not: an unknown type, or a brief that contradicts the route. */
export function resolveType(ctx, asked = null) {
  if (asked && !TYPES.includes(asked)) return { error: `unknown job type "${asked}". Types: ${TYPES.join(', ')}` };
  if (!asked && ctx.briefType && ctx.routeType && ctx.briefType !== ctx.routeType) return { error: `brief job.type is "${ctx.briefType}" but the project is on the ${ctx.route} route; correct one of them, or pass --type to choose the storyline` };
  const type = asked || ctx.briefType || ctx.routeType || 'site';
  if (!TYPES.includes(type)) return { error: `no storyline for job type "${type}". Types: ${TYPES.join(', ')}` };
  return { type };
}

const tok = (name) => `{{${String(name).toUpperCase().replace(/[^A-Z]+/g, '_').replace(/^_|_$/g, '')}}}`;
const secs = (ms, lang) => { const s = (ms / 1000).toFixed(1); return lang === 'tr' ? s.replace('.', ',') : s; };
const ratio = (ar) => (/^\d+(\.\d+)?:\d+(\.\d+)?$/.test(String(ar || '')) ? String(ar).replace(':', ' / ') : '9 / 16');
const perSlide = (ar) => { const [w, h] = String(ar || '9:16').split(':').map(Number); const r = w / h; return r < 0.7 ? 5 : r <= 1.05 ? 4 : 3; };
const chunk = (xs, max) => { const n = Math.ceil(xs.length / max) || 1, size = Math.ceil(xs.length / n); return Array.from({ length: n }, (_, i) => xs.slice(i * size, (i + 1) * size)); };

/** Slides, the files to copy into deck/assets, the rows of the DECK_NOTES storyline table, and warnings for the console. */
export function scaffold(ctx) {
  const def = STORY.types[ctx.type], { t, L, lang } = ctx;
  const copies = [], warnings = [], rows = [], out = [];
  const copy = (from, to) => { if (!copies.some(c => c.to === to)) copies.push({ from, to }); return `assets/${to}`; };
  const stageName = (id) => L(STORY.stageNames[id]) || id;
  const shots = ctx.board?.shots || [];
  const panelFile = (sh) => { const f = sh.panelRef && ctx.boardDir && resolve(ctx.boardDir, sh.panelRef); return f && existsSync(f) && IMG.test(f) ? f : null; };
  const frame = (sh) => { const f = panelFile(sh); return f ? `<div class="frame"><img data-source="ours" src="${esc(copy(f, 'board-' + basename(f)))}" alt="${esc(sh.id)} ${esc(t.panel)}" /></div>` : null; };
  const time = (sh) => `${secs(sh.startMs, lang)}–${secs(sh.endMs, lang)} ${t.sec}`;
  const fit = (text, max, token) => (text && String(text).length <= max ? esc(text) : `${tok(token)}${text ? `<!-- ${comment(text)} -->` : ''}`);
  const src = (s, extra = '') => `<footer class="src">${esc(t.source)}: ${s.feeds.map(f => esc(ctx.feedPath(f).replace(/ \(.*\)$/, ''))).filter((v, i, a) => a.indexOf(v) === i).join(' · ')}${extra ? ' · ' + extra : ''}</footer>`;
  const gap = (s) => {
    const missing = (s.needs || []).filter(id => ['not-run', 'skipped', 'not-supplied'].includes(ctx.state(id)));
    if (!missing.length) return '';
    const label = ctx.manifest ? t.notRun : t.notSupplied;
    return `<p class="gap"><b>${esc(label)}: ${esc(missing.map(stageName).join(', '))}</b>${esc(L(s.ifMissing))}</p>`;
  };
  const open = (s, layout = s.layout, cls = '') => `<!-- ${ctx.type} · ${s.key} · ${def.reference}\n       feeds: ${s.feeds.map(f => comment(ctx.feedPath(f))).join('; ')} -->\n  <section class="slide${cls ? ' ' + cls : ''}" data-layout="${layout}" data-role="${s.key}">\n    <div class="kicker">${esc(L(s.role))}</div>`;
  const close = '\n  </section>';
  const W = (s, what = 'assertion') => tok(`write_${s.key}_${what}`);
  const table = (cols, body) => `<table><thead><tr>${cols.map(c => `<th>${esc(c)}</th>`).join('')}</tr></thead>\n      <tbody>${body.join('\n      ')}</tbody></table>`;
  const tr_ = (cells) => `<tr>${cells.map(c => `<td>${c}</td>`).join('')}</tr>`;

  const fills = {
    cover(s) {
      const who = [ctx.agencyName, ctx.clientName].filter(Boolean).map(esc).join(' × ');
      const date = new Date().toLocaleDateString(lang === 'tr' ? 'tr-TR' : 'en-GB', { year: 'numeric', month: 'long', day: 'numeric' });
      return [`<!-- ${ctx.type} · cover · ${def.reference} -->\n  <section class="slide cover" data-layout="cover" data-role="cover">\n    <div class="kicker">${who}</div>\n    <h1>${W(s)}</h1>\n    <p class="muted">${ctx.brief.job?.deliverable ? esc(ctx.brief.job.deliverable) + ' · ' : ''}${esc(date)}</p>${close}`];
    },
    ask(s) {
      const b = ctx.brief, facts = [[t.goal, b.goal?.business], [t.kpi, b.goal?.northStarKpi], [t.deliverable, b.job?.deliverable || (b.scope?.deliverables || [])[0]]].filter(f => f[1]);
      const li = facts.length ? facts.map(([k, v]) => `<li><b>${esc(k)}</b><span>${esc(v)}</span></li>`) : [`<li><b>${tok('write_fact_label')}</b><span>${tok('write_fact')}</span></li>`];
      return [`${open(s)}\n    <h2>${W(s)}</h2>\n    <ul class="facts">\n      ${li.join('\n      ')}\n    </ul>\n    ${src(s)}${close}`];
    },
    jtbd(s) {
      const b = ctx.brief;
      return [`${open(s, 'quote', 'quote')}\n    <blockquote>${b.jtbd ? esc(b.jtbd) : W(s, 'sentence')}</blockquote>\n    ${b.audience?.primary ? `<p class="muted">${esc(b.audience.primary)}</p>\n    ` : ''}${gap(s)}\n    ${src(s)}${close}`];
    },
    mechanic(s) {
      const pair = shots.slice(0, 2).map(sh => ({ sh, f: frame(sh) })).filter(x => x.f);
      const right = pair.length === 2 ? `<div class="pair" style="--ar:${ratio(ctx.board?.meta?.aspectRatio)}">${pair.map(x => `<figure>${x.f}<figcaption><b>${esc(x.sh.id)}</b>${esc(time(x.sh))}</figcaption></figure>`).join('')}</div>` : `<div class="hole">${tok('place_key_frames')}</div>`;
      return [`${open(s)}\n    <div class="split grow">\n      <div><h2>${W(s)}</h2><ul><li>${W(s, 'chosen_and_why')}</li><li>${W(s, 'rejected_and_why')}</li></ul></div>\n      ${right}\n    </div>\n    ${src(s)}${close}`];
    },
    board(s) {
      if (!shots.length) return s.optional ? [] : [`${open(s, 'board', 'board')}\n    <h2>${W(s)}</h2>\n    ${gap(s) || `<p class="gap"><b>${esc(t.notSupplied)}: ${esc(stageName('storyboard'))}</b>${esc(L(s.ifMissing))}</p>`}\n    ${src(s)}${close}`];
      const meta = ctx.board.meta || {}, ar = meta.aspectRatio || '9:16', total = meta.durationMs || shots[shots.length - 1].endMs;
      return chunk(shots, perSlide(ar)).map((group, gi, all) => {
        const ids = new Set(group.map(sh => sh.id));
        const panels = group.map(sh => {
          const f = frame(sh), ost = (sh.onScreenText || []).map(o => o.text).filter(Boolean);
          const body = f || `<div class="frame text"><span class="tag">${esc(t.textOnly)}</span><p>${fit(sh.action, CARD_MAX, 'write_shot_card')}</p></div>`;
          const caption = f ? `\n        <p>${fit(sh.action, CAPTION_MAX, 'write_caption')}</p>` : '';
          return `<li class="panel">\n        ${body}\n        <div class="meta"><b>${esc(sh.id)}</b><span>${esc(time(sh))}</span></div>${caption}\n        ${ost.length ? ost.map(o => `<p class="ost">“${esc(o)}”</p>`).join('') : `<p class="ost none">${esc(t.noOst)}</p>`}\n      </li>`;
        });
        const ruler = shots.map(sh => `<span${ids.has(sh.id) ? '' : ' class="off"'} style="flex:${Math.max(1, sh.endMs - sh.startMs)}">${esc(sh.id)}</span>`).join('');
        const kick = [L(s.role), `${secs(total, lang)} ${t.sec}`, ar, all.length > 1 ? `${group[0].id}–${group[group.length - 1].id}` : null].filter(Boolean).map(esc).join(' · ');
        return `<!-- ${ctx.type} · board${all.length > 1 ? ` ${gi + 1}/${all.length}` : ''} · ${def.reference}\n       feeds: ${s.feeds.map(f => comment(ctx.feedPath(f))).join('; ')} -->\n  <section class="slide board" data-layout="board" data-role="board">\n    <div class="kicker">${kick}</div>\n    <h2>${W(s)}</h2>\n    <ol class="panels grow" style="--n:${group.length};--ar:${ratio(ar)}">\n      ${panels.join('\n      ')}\n    </ol>\n    <div class="ruler">${ruler}</div>\n    ${src(s, `${esc(t.boardIsPlan)}${meta.status ? ` (${esc(t.status)}: ${esc(meta.status)})` : ''}`)}${close}`;
      });
    },
    sound(s) {
      const cols = L(s.columns), cell = (v) => (v ? fit(v, CELL_MAX, 'write_sound_note') : '—');
      const body = shots.length ? shots.map(sh => tr_([`<b>${esc(sh.id)}</b>`, cell(sh.sound?.sfx), cell(sh.sound?.music), cell(sh.sound?.captionText)])) : [tr_(cols.map(() => tok('write_cell')))];
      return [`${open(s)}\n    <h2>${W(s)}</h2>\n    ${table(cols, body)}\n    <p>${W(s, 'silent_path')}</p>\n    ${src(s)}${close}`];
    },
    action(s) {
      const b = ctx.brief, last = [...shots].reverse().find(sh => (sh.onScreenText || []).length) || shots[shots.length - 1];
      const cta = b.production?.cta || ctx.board?.meta?.cta, boardCta = ctx.board?.meta?.cta;
      const differs = b.production?.cta && boardCta && b.production.cta !== boardCta;
      if (differs) warnings.push(`call to action differs: brief "${b.production.cta}" · board "${boardCta}"`);
      const read = last?.onScreenText?.[0]?.readSeconds;
      const f = last && frame(last);
      const right = f ? `<div class="pair" style="--ar:${ratio(ctx.board?.meta?.aspectRatio)}"><figure>${f}<figcaption><b>${esc(last.id)}</b>${esc(time(last))}</figcaption></figure></div>` : `<div class="hole">${tok('place_closing_frame')}</div>`;
      return [`${open(s)}\n    <div class="split grow">\n      <div><h2>${W(s)}</h2>\n        <p class="cta">${cta ? `“${esc(cta)}”` : W(s, 'call_to_action')}</p>\n        <p class="muted">${(b.production?.fixedWording || []).includes(cta) ? esc(t.fixed) + ' (brief)' : esc(t.source) + ': ' + esc(b.production?.cta ? t.onlyBrief : t.pano)}${read ? ` · ${esc(t.onScreen)} ${String(read).replace('.', lang === 'tr' ? ',' : '.')} ${esc(t.sec)}` : ''}</p>${differs ? `\n        <p class="gap"><b>${esc(t.ctaDiffers)}</b>${esc(boardCta)}</p>` : ''}</div>\n      ${right}\n    </div>\n    ${src(s)}${close}`];
    },
    placements(s) {
      const p = ctx.brief.production || {}, chans = p.channels || ctx.brief.scope?.channels || [];
      const fmt = [p.durationSec && `${p.durationSec} ${t.sec}`, p.aspectRatio].filter(Boolean).join(' · ') || tok('write_format');
      const body = chans.length ? chans.map(c => tr_([esc(typeof c === 'string' ? c : c.name || c.label || ''), esc(fmt), tok('write_placement_job')])) : [tr_([tok('write_placement'), esc(fmt), tok('write_placement_job')])];
      return [`${open(s)}\n    <h2>${W(s)}</h2>\n    ${table(L(s.columns), body)}\n    ${src(s)}${close}`];
    },
    unverified(s) {
      const b = ctx.brief, li = [];
      const by = (st) => ctx.onRoute.filter(id => id !== 'deck' && ctx.state(id) === st);
      if (ctx.manifest) {
        const nr = by('not-run'), sk = by('skipped'), aw = ctx.onRoute.filter(id => ctx.manifest.stages[id].status === 'awaiting_approval');
        if (nr.length) li.push(`<b>${esc(t.notRun)}:</b> ${esc(nr.map(stageName).join(', '))}`);
        if (sk.length) li.push(`<b>${esc(t.skipped)}:</b> ${esc(sk.map(stageName).join(', '))}`);
        if (aw.length) li.push(`<b>${esc(t.awaiting)}:</b> ${esc(aw.map(stageName).join(', '))} (${esc(t.noPerson)})`);
      } else {
        const ns = [...new Set(def.slides.flatMap(x => x.needs || []))].filter(id => ctx.state(id) === 'not-supplied');
        if (ns.length) li.push(`<b>${esc(t.notSupplied)}:</b> ${esc(ns.map(stageName).join(', '))}`);
      }
      const rights = [...(b.production?.assets || []).map(a => [a.label, a.rights]), ...(ctx.board?.assets || []).map(a => [a.label, a.rightsStatus])].filter(a => OPEN_RIGHTS.test(a[1] || ''));
      if (rights.length) li.push(`<b>${esc(t.rightsOpen)}:</b> ${rights.map(a => `${esc(a[0])} (${esc(a[1])})`).join('; ')}`);
      for (const q of b.openQuestions || []) li.push(`<b>${esc(t.question)}:</b> ${esc(q)}`);
      for (const a of b.assumptions || []) li.push(`<b>${esc(t.assumption)}:</b> ${esc(a)}`);
      li.push(W(s, 'what_else'));
      return [`${open(s)}\n    <h2>${W(s)}</h2>\n    <ul>\n      ${li.map(x => `<li>${x}</li>`).join('\n      ')}\n    </ul>\n    ${src(s)}${close}`];
    },
    assets(s) {
      const b = ctx.brief, body = [];
      for (const a of b.production?.assets || []) body.push(tr_([esc(a.label), esc(a.rights || '—'), esc(t.onlyBrief)]));
      for (const a of ctx.board?.assets || []) body.push(tr_([esc(a.label), esc(a.rightsStatus || '—'), `${esc(t.pano)} ${esc(a.id || '')}`]));
      if (b.constraints?.legal) body.push(tr_([`${esc(t.permit)}: ${esc(b.constraints.legal)}`, '—', esc(t.onlyBrief)]));
      if (b.production?.productionRoute) body.push(tr_([esc(t.route), esc(b.production.productionRoute === 'undecided' ? t.undecided : b.production.productionRoute), esc(t.onlyBrief)]));
      if (!body.length) body.push(tr_([tok('write_need'), tok('write_rights'), tok('write_source')]));
      return [`${open(s)}\n    <h2>${W(s)}</h2>\n    ${table(L(s.columns), body)}\n    ${gap(s)}\n    ${src(s)}${close}`];
    },
    kpi(s) {
      const g = ctx.brief.goal || {}, cols = s.columns ? L(s.columns) : t.metric;
      const body = [g.northStarKpi && [`${esc(g.northStarKpi)} <span class="muted">(${esc(t.northStar)})</span>`], ...(g.secondaryKpis || []).map(k => [esc(k)])].filter(Boolean).map(r => tr_([r[0], tok('write_baseline_or_not_measured'), esc(t.onlyBrief)]));
      if (!body.length) body.push(tr_(cols.map(() => tok('write_cell'))));
      return [`${open(s)}\n    <h2>${W(s)}</h2>\n    ${table(cols, body)}\n    ${gap(s)}\n    ${src(s)}${close}`];
    },
    decisions(s) {
      const roles = (ctx.brief.stakeholders || []).map(x => x.role).filter(Boolean);
      const li = (roles.length ? roles : [null]).map(r => `<li><div>${tok('write_decision')}<small>${esc(t.owner)}: ${r ? esc(r) : tok('write_owner_role')}</small></div></li>`);
      return [`${open(s)}\n    <h2>${W(s)}</h2>\n    <ol class="asks">\n      ${li.join('\n      ')}\n    </ol>\n    ${src(s)}${close}`];
    },
    routes(s) {
      const sel = ctx.json('idea', 'selection.json'), rs = sel?.routes?.length ? sel.routes : [null, null, null];
      const cards = rs.map(r => (r ? `<div class="card"><h3>${esc(r.id)} · ${esc(r.name)}</h3><p class="muted">${esc(t.mechanism)}: ${esc(r.mechanism || '')}</p><p>${tok('write_route_promise')}</p></div>` : `<div class="card"><h3>${tok('write_route_name')}</h3><p class="muted">${esc(t.mechanism)}: ${tok('write_mechanism')}</p><p>${tok('write_route_promise')}</p></div>`));
      return [`${open(s)}\n    <h2>${W(s)}</h2>\n    <div class="grid-3 grow">\n      ${cards.join('\n      ')}\n    </div>\n    ${gap(s)}\n    ${src(s)}${close}`];
    },
    recommended(s) {
      const sel = ctx.json('idea', 'selection.json');
      if (!sel) return [`${open(s, 'statement', 'statement')}\n    <h1>${W(s)}</h1>\n    ${gap(s)}\n    ${src(s)}${close}`];
      const id = sel.chosen || sel.recommended, r = (sel.routes || []).find(x => x.id === id);
      const kick = `${esc(sel.chosen ? t.chosen : t.recommended)}${r ? ` · ${esc(r.id)} · ${esc(r.name)}` : ''}`;
      return [`<!-- ${ctx.type} · recommended · ${def.reference}\n       feeds: ${s.feeds.map(f => comment(ctx.feedPath(f))).join('; ')} -->\n  <section class="slide statement" data-layout="statement" data-role="recommended">\n    <div class="kicker">${kick}</div>\n    <h1>${sel.line ? esc(sel.line) : W(s)}</h1>\n    ${sel.cta ? `<p class="cta">“${esc(sel.cta)}”</p>\n    ` : ''}${sel.chosen ? '' : `<p class="gap"><b>${esc(t.awaiting)}</b>${esc(t.notChosen)}.</p>\n    `}${src(s)}${close}`];
    },
    channels(s) {
      const cv = ctx.json('channels', 'channel-variants.json'), chans = cv?.channels || [];
      const briefCh = ctx.brief.scope?.channels || ctx.brief.production?.channels || [];
      const body = chans.length ? chans.map(c => tr_([esc(c.channel || c.id), fit(c.job, 160, 'write_channel_job'), fit(c.action?.label, CELL_MAX, 'write_channel_action')]))
        : (briefCh.length ? briefCh : [null]).map(c => tr_([c ? esc(typeof c === 'string' ? c : c.name || c.label || '') : tok('write_channel'), tok('write_channel_job'), tok('write_channel_action')]));
      return [`${open(s)}\n    <h2>${W(s)}</h2>\n    ${table(L(s.columns), body)}\n    ${gap(s)}\n    ${src(s)}${close}`];
    },
    claims(s) {
      const sel = ctx.json('idea', 'selection.json'), cl = sel?.claimsNeedingApproval || [];
      const body = cl.length ? cl.map(c => tr_([esc(c.claim), esc(c.owner || '—')])) : [tr_([tok('write_claim'), tok('write_owner_role')])];
      return [`${open(s)}\n    <h2>${W(s)}</h2>\n    ${table(L(s.columns), body)}\n    ${gap(s)}\n    ${src(s)}${close}`];
    },
    figureOf(s, file, prefix) {
      if (!file) return s.optional ? [] : [`${open(s, 'figure', 'figure')}\n    <h2>${W(s)}</h2>\n    <div class="hole grow">${tok(`place_${s.key}_image`)}</div>\n    ${gap(s) || `<p class="gap"><b>${esc(t.noFigure)}</b>${esc(ctx.feedPath(s.feeds[0]))}</p>`}\n    ${src(s)}${close}`];
      return [`${open(s, 'figure', 'figure')}\n    <h2>${W(s)}</h2>\n    <figure class="plate grow"><img data-source="ours" src="${esc(copy(file, `${prefix}-${basename(file)}`))}" alt="${W(s, 'image_in_words')}" /></figure>\n    ${src(s)}${close}`];
    },
    journey(s) { return fills.figureOf(s, ctx.figures.journey, 'journey'); },
    swimlane(s) { return fills.figureOf(s, ctx.figures.swimlane, 'blueprint'); },
    idea(s) {
      // The organising idea, alone and large; the storyboard's describable image (its panel) full bleed behind it.
      const id = ctx.idea, di = ctx.board?.animatic?.describableImage, sh = di && shots.find(x => x.id === di.shotId), f = sh && panelFile(sh);
      const bleed = f ? `\n    <img class="bleed" data-source="ours" src="${esc(copy(f, 'board-' + basename(f)))}" alt="${esc(sh.id)} ${esc(t.panel)}" />` : '';
      return [`<!-- ${ctx.type} · idea · ${def.reference}\n       feeds: ${s.feeds.map(f => comment(ctx.feedPath(f))).join('; ')} -->\n  <section class="slide statement idea${f ? ' has-bleed' : ''}" data-layout="statement" data-role="idea"${id ? ` data-idea="${esc(id.id)}"` : ''}>${bleed}\n    <div class="kicker">${esc(L(s.role))}${id ? ` · ${esc(id.id)}` : ''}</div>\n    <h1>${id?.line ? esc(id.line) : W(s, 'line')}</h1>\n    <p class="idea-image">${id?.image ? esc(id.image) : W(s, 'one_image')}</p>\n    ${id ? '' : gap(s) || `<p class="gap"><b>${esc(t.notSupplied)}: IDEA.md</b>${esc(L(s.ifMissing))}</p>`}\n    ${src(s)}${close}`];
    },
    routeSlides(s) {
      // One slide per route: its signature moment at 60% or more of the slide (deck-qa.md, the work-scale rule).
      const byRoute = new Map();
      for (const c of ctx.conceptScreens()) { if (!byRoute.has(c.route)) byRoute.set(c.route, []); byRoute.get(c.route).push(c); }
      const pick = (cs) => cs.find(c => /^1440-.*home/i.test(basename(c.from))) || cs.find(c => /^1440-/.test(basename(c.from))) || cs[0];
      if (!byRoute.size) return [`${open(s, 'route', 'route')}\n    <h2>${W(s)}</h2>\n    <div class="hole grow">${tok('place_route_signature')}</div>\n    ${gap(s)}\n    ${src(s)}${close}`];
      return [...byRoute.entries()].map(([r, cs]) => {
        const c = pick(cs);
        return `<!-- ${ctx.type} · route ${esc(r)} · ${def.reference}\n       feeds: ${s.feeds.map(f => comment(ctx.feedPath(f))).join('; ')} -->\n  <section class="slide route" data-layout="route" data-role="route" data-route="${esc(r)}">\n    <div class="route-copy">\n      <div class="kicker">${esc(L(s.role))} · ${esc(r)}</div>\n      <h2>${W(s)}</h2>\n      <p>${tok('write_route_idea_and_its_idea_nn')}</p>\n      ${src(s)}\n    </div>\n    <figure class="signature"><img class="shot" data-source="ours" src="${esc(copy(c.from, c.to))}" alt="${tok('write_signature_moment_in_words')}" /></figure>${close}`;
      });
    },
    screens(s) {
      const first = new Map(); for (const c of ctx.conceptScreens()) if (!first.has(c.route)) first.set(c.route, c);
      const rs = [...first.values()].slice(0, 3); while (rs.length < 3) rs.push(null);
      const cards = rs.map(c => (c ? `<div class="card"><img class="shot" data-source="ours" src="${esc(copy(c.from, c.to))}" alt="${tok('write_screen_in_words')}" /><h3>${esc(c.route)}</h3><p>${tok('write_route_idea')}</p></div>` : `<div class="card"><div class="hole">${tok('place_route_screen')}</div><h3>${tok('write_route_name')}</h3><p>${tok('write_route_idea')}</p></div>`));
      return [`${open(s)}\n    <h2>${W(s)}</h2>\n    <div class="grid-3 grow">\n      ${cards.join('\n      ')}\n    </div>\n    ${gap(s)}\n    ${src(s)}${close}`];
    },
  };
  // The system slide shows the Storybook screens (06-system/shots, deck/assets/system-<file>): the first of the widest
  // shots and, when the same screen was shot narrower (390-…), that one beside it. No shots: the placeholder stays.
  const visual = (s) => {
    const d = s.key === 'system' && ctx.proj && join(ctx.proj, ctx.dirOf('system'), 'shots');
    const fs = d && existsSync(d) ? readdirSync(d).filter(f => /\.(png|jpe?g|webp)$/i.test(f)).sort() : [];
    const w = (f) => +(/^(\d+)-/.exec(f)?.[1] || 0), screen = (f) => f.replace(/^\d+-/, '');
    const wide = [...fs].sort((a, b) => w(b) - w(a))[0];
    const narrow = wide && fs.filter(f => screen(f) === screen(wide) && w(f) < w(wide)).sort((a, b) => w(a) - w(b))[0];
    if (!wide) return `<div class="hole">${tok(`place_${s.key}_visual`)}</div>`;
    const img = (f, cls) => `<img class="shot${cls}" data-source="ours" src="${esc(copy(join(d, f), `system-${f}`))}" alt="${tok('write_screen_in_words')}" />`;
    return `<div class="system-shots">${img(wide, ' wide')}${narrow ? img(narrow, ' narrow') : ''}</div>`;
  };
  const layouts = {
    statement: (s) => `${open(s, 'statement', 'statement')}\n    <h1>${W(s)}</h1>\n    ${gap(s)}\n    ${src(s)}${close}`,
    quote: (s) => `${open(s, 'quote', 'quote')}\n    <blockquote>${W(s, 'verbatim_with_its_source')}</blockquote>\n    ${gap(s)}\n    ${src(s)}${close}`,
    split: (s) => `${open(s)}\n    <div class="split grow">\n      <div><h2>${W(s)}</h2><ul><li>${W(s, 'fact')}</li><li>${W(s, 'fact')}</li></ul></div>\n      ${visual(s)}\n    </div>\n    ${gap(s)}\n    ${src(s)}${close}`,
    table: (s) => `${open(s)}\n    <h2>${W(s)}</h2>\n    ${table(L(s.columns) || [tok('write_column')], [tr_((L(s.columns) || ['']).map(() => tok('write_cell')))])}\n    ${gap(s)}\n    ${src(s)}${close}`,
    'grid-3': (s) => `${open(s)}\n    <h2>${W(s)}</h2>\n    <div class="grid-3 grow">\n      ${[1, 2, 3].map(() => `<div class="card"><div class="hole">${tok(`place_${s.key}_image`)}</div><h3>${tok('write_card_title')}</h3><p>${tok('write_card_line')}</p></div>`).join('\n      ')}\n    </div>\n    ${gap(s)}\n    ${src(s)}${close}`,
    timeline: (s) => `${open(s)}\n    <h2>${W(s)}</h2>\n    <div class="timeline grow">\n      ${[1, 2, 3].map(() => `<div class="card"><h3>${tok('write_phase')}</h3><ul><li>${tok('write_step')}</li></ul></div>`).join('\n      ')}\n    </div>\n    ${gap(s)}\n    ${src(s)}${close}`,
    embed: (s) => `${open(s, 'embed', 'embed')}\n    <h2>${W(s)}</h2>\n    <div class="grow"><iframe src="${tok('prototype_path')}" title="${tok('write_prototype_title')}"></iframe></div>\n    ${gap(s)}\n    ${src(s)}${close}`,
    figure: (s) => fills.figureOf(s, null, s.key)[0],
    list: (s) => `${open(s)}\n    <h2>${W(s)}</h2>\n    <ul><li>${W(s, 'item')}</li></ul>\n    ${gap(s)}\n    ${src(s)}${close}`,
  };

  for (const s of def.slides) {
    const made = s.fill ? fills[s.fill](s) : [(layouts[s.layout] || layouts.list)(s)];
    for (const html of made) {
      out.push('  ' + html);
      const feeds = s.feeds.map(f => ctx.feedPath(f).replace(/ \(.*\)$/, '')).filter((v, i, a) => a.indexOf(v) === i).join(', ');
      rows.push({ n: out.length, role: L(s.role), layout: s.layout, feeds, key: s.key });
    }
  }
  return { slides: out.join('\n\n'), copies, rows, warnings, spine: L(def.spine), reference: def.reference };
}

/** DECK_NOTES.md from the template, with the storyline table started: one row per scaffolded slide. */
export function notes(template, ctx, built) {
  const tr = ctx.lang === 'tr';
  const rows = built.rows.map(r => `| ${r.n} | {{${tr ? 'iddia cümlesi' : 'assertion'}: ${r.role}}} | ${r.layout} | ${r.feeds} | {{${tr ? 'görsel ya da yok' : 'asset or none'}}} |`);
  return template.replace('{{Client}}', ctx.clientName).replace(/(\| # \| Assertion title \| Layout \| Evidence ids \| Asset \|\n\|---\|---\|---\|---\|---\|)/, `$1\n${rows.join('\n')}`);
}

/** The storyline of a type as text: what `--storyline <type>` prints. */
export function describe(type) {
  const def = STORY.types[type];
  const dir = (id) => FLOW.stages.find(s => s.id === id)?.dir || id;
  const path = (feed) => { const f = parseFeed(feed); return f ? `${dir(f.stage)}/${f.file}${f.note ? ' ' + f.note : ''}` : feed; };
  return [`${type}: ${def.spine.en} (${def.reference})`, ...def.slides.map((s, i) => `${String(i + 1).padStart(2)}. ${s.key.padEnd(11)} ${s.layout.padEnd(9)} ${s.optional ? '(only when its file exists) ' : ''}← ${s.feeds.map(path).join('; ')}${s.needs ? ` · says so when not run: ${s.needs.join(', ')}` : ''}`)].join('\n');
}
