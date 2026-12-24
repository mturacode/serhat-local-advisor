// client-deck / lib / deck-qa.mjs: the checks that make a deck sell an idea and show the work bigger than anyone else's
// (references/deck-qa.md §Idea and work scale). staticQa reads deck/index.html; shotQa reads the per-slide
// measurements build-deck.mjs --shoot takes from the rendered slides (shots/deck-qa.json). Both return
// { errors: [{ code, slide, message }], warnings: [...] }.

export const EMPTY_MAX = 0.5;          // a non-statement slide may leave at most half its area empty
export const ROUTE_MIN_AREA = 0.6;     // a route's signature moment fills at least 60% of its slide
export const FREE_LAYOUTS = ['statement', 'cover', 'quote'];  // slides that are meant to be mostly empty
export const SOURCES = ['ours', 'client', 'competitor'];

const sections = (html) => [...String(html).matchAll(/<section\b([^>]*)>([\s\S]*?)<\/section>/g)].map((m, i) => {
  const attr = (n) => (new RegExp(`\\b${n}="([^"]*)"`).exec(m[1]) || [])[1] ?? null;
  const title = (/<h[12][^>]*>([\s\S]*?)<\/h[12]>/.exec(m[2]) || [])[1] || '';
  return { n: i + 1, cls: attr('class') || '', layout: attr('data-layout'), role: attr('data-role'), route: attr('data-route'), idea: attr('data-idea'), body: m[2], title: title.replace(/<[^>]+>/g, '').trim() };
});

/**
 * html: deck/index.html. routes: the concept route folders that have screens (one slide each). idea: parseIdea() of
 * IDEA.md or null. type: the storyline type (the idea and route rules bind the site storyline, where routes exist).
 */
export function staticQa(html, { routes = [], idea = null, type = 'site' } = {}) {
  const errors = [], warnings = [];
  const E = (code, slide, message) => errors.push({ code, slide, message });
  const W = (code, slide, message) => warnings.push({ code, slide, message });
  const ss = sections(html);
  if (type === 'site' && routes.length) {
    const ideaSlide = ss.find((s) => s.role === 'idea');
    if (!ideaSlide) E('DECK_IDEA', null, 'no idea slide (data-role="idea"): after the truth, one slide states the organising idea and its one image');
    else if (idea && ideaSlide.idea !== idea.id && !new RegExp(`\\b${idea.id}\\b`).test(ideaSlide.body)) E('DECK_IDEA_REF', ideaSlide.n, `the idea slide does not cite ${idea.id} from IDEA.md`);
    else if (!idea && !/\bIDEA-\d{2,}\b/.test(ideaSlide.body)) E('DECK_IDEA_REF', ideaSlide.n, 'the idea slide cites no IDEA-NN; write 05-concepts/IDEA.md first (concept-studio step 0a)');
    for (const r of routes) if (!ss.some((s) => s.role === 'route' && s.route === r)) E('DECK_ROUTE_SLIDE', null, `route ${r} has no slide of its own (data-role="route" data-route="${r}"); a comparison grid never replaces it`);
  }
  for (const s of ss) {
    if (/(route|routes|compare)/.test(s.role || '') && /(?<![\p{L}])(aynı|same|alike|benzer)(?![\p{L}])/iu.test(s.title)) W('DECK_ROUTES_ALIKE', s.n, `"${s.title}": a routes slide title says the routes are alike; sell their difference`);
    for (const m of s.body.matchAll(/<img\b[^>]*>/g)) {
      const src = (/\bdata-source="([^"]*)"/.exec(m[0]) || [])[1];
      if (!SOURCES.includes(src)) W('DECK_IMG_SOURCE', s.n, `an image has no data-source (${SOURCES.join(' | ')}): ${(/\bsrc="([^"]*)"/.exec(m[0]) || [])[1] || '?'}`);
    }
  }
  return { errors, warnings };
}

/**
 * measures: [{ slide, role, layout, emptyRatio, area, images: [{ source, area }] }] in CSS pixels of one 1920×1080 slide.
 * Empty area: share of grid cells with no visible content (flat colour), from the rendered pixels.
 */
export function shotQa(measures = []) {
  const errors = [], warnings = [];
  const E = (code, slide, message) => errors.push({ code, slide, message });
  const ours = measures.flatMap((m) => (m.images || []).filter((i) => i.source === 'ours').map((i) => i.area));
  const maxOurs = ours.length ? Math.max(...ours) : 0;
  for (const m of measures) {
    if (!FREE_LAYOUTS.includes(m.layout) && typeof m.emptyRatio === 'number' && m.emptyRatio > EMPTY_MAX) E('DECK_EMPTY', m.slide, `${Math.round(m.emptyRatio * 100)}% of the slide is empty (max ${EMPTY_MAX * 100}% outside statement slides): fill it with the work or split the slide`);
    if (m.role === 'route') {
      const big = Math.max(0, ...(m.images || []).filter((i) => i.source === 'ours').map((i) => i.area));
      if (big < ROUTE_MIN_AREA * m.area) E('DECK_ROUTE_SCALE', m.slide, `the route's signature moment fills ${Math.round((big / m.area) * 100)}% of the slide (min ${ROUTE_MIN_AREA * 100}%)`);
    }
    for (const i of m.images || []) if (['client', 'competitor'].includes(i.source) && i.area > maxOurs) E('DECK_WORK_SCALE', m.slide, `a ${i.source} image (${Math.round(i.area)} px²) is larger than our largest work image in the deck (${Math.round(maxOurs)} px²); cap it and keep its source footer`);
  }
  return { errors, warnings };
}
