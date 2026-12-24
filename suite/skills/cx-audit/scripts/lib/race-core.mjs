// race-core.mjs: pure, browser-free logic for journey-race.mjs (scoring, field classes, prices, outcomes).
// Kept separate so the rules are unit-tested without a browser.

const fold = s => String(s || '').toLocaleLowerCase('tr-TR').normalize('NFKD').replace(/[\u0300-\u036f]/g, '').replace(/ı/g, 'i');

// Personal-data classes. Order matters: the first match wins. Each class is something a person hands over about
// themselves (or their car, which identifies them in TR: plate + ruhsat). "Value" before any of these is the point.
export const PERSONAL = [
  ['nationalId', /\b(tc|t\.c\.?|tckn|kimlik|national.?id|identity|vkn|vergi)\b|tc.?kimlik|kimlik.?no/],
  ['phone', /telefon|phone|gsm|cep|mobile|tel\b/],
  ['email', /e-?posta|e-?mail|mail\b/],
  ['name', /\bad\b|\bsoyad|ad.?soyad|isim|full.?name|first.?name|last.?name|\bname\b/],
  ['birthDate', /dogum|birth|\bdob\b/],
  ['plate', /plaka|plate|license.?plate/],
  ['vehicleDoc', /ruhsat|tescil|registration|belge.?seri|asbis/],
  ['address', /adres|address|posta.?kodu|zip|postcode/],
  ['card', /kart.?no|card.?number|cvv|cvc|son.?kullanma|expiry/],
];
const AUTOCOMPLETE = { tel: 'phone', email: 'email', name: 'name', 'given-name': 'name', 'family-name': 'name', bday: 'birthDate',
  'street-address': 'address', 'postal-code': 'address', 'cc-number': 'card', 'cc-csc': 'card', 'cc-exp': 'card' };

/** field = { label, name, id, placeholder, autocomplete, type, ariaLabel } → personal class or null */
export function classifyField(f) {
  const ac = String(f.autocomplete || '').split(/\s+/).pop();
  if (AUTOCOMPLETE[ac]) return AUTOCOMPLETE[ac];
  // The words beat the input type: TR sites often use type="tel" for TCKN, dates and captchas (numeric keypad).
  const hay = fold([f.label, f.ariaLabel, f.placeholder, f.name, f.id].filter(Boolean).join(' | '));
  if (/guvenlik|captcha|dogrulama kodu|security code/.test(hay)) return null;
  for (const [k, re] of PERSONAL) if (re.test(hay)) return k;
  if (/^\s*\d{11}\s*$/.test(f.placeholder || '')) return 'nationalId';           // "12345678901": TCKN sample
  if (/^[\s0(]*5[_x\d]{2}/i.test(f.placeholder || '')) return 'phone';          // "0 (5__) ___ ____"
  if (/^(gg|dd)[./-](aa|mm)[./-]/i.test(f.placeholder || '')) return 'birthDate';   // "GG.AA.YYYY" only if nothing else said otherwise
  if (f.type === 'email') return 'email';
  if (f.type === 'tel' && !hay.trim()) return 'phone';
  return null;
}

// Prices: Turkish (₺1.234,56 / 1.234 TL / 1234,00 TRY) and common foreign formats ($12/mo, €9,99, £5).
const PRICE = /(?:₺|\bTL\b|\bTRY\b)\s?\d[\d.,]*|\d[\d.,]*\s?(?:₺|TL\b|TRY\b)|[$€£]\s?\d[\d.,]*(?:\s?\/\s?(?:mo|month|ay|yr|year))?/gi;
// A threshold is not a price: "750 TL ve üzeri siparişlerde ücretsiz kargo", "1250 TL üzeri alışverişte", "free shipping
// over $50", "min. 100 TL", "200 TL indirim". Promo bars carry these on every page, so they would read as a price at 0 clicks.
const AFTER_THRESHOLD = /^[\s.,:;!)–-]*(?:ve\s+)?(?:üzer|uzer|üstü|ustu|ve\s+fazla|altı|alti|indirim|hediye|and\s+(?:over|up|above)|or\s+more|\+)/i;
const BEFORE_THRESHOLD = /(?:\b(?:over|above|orders?\s+of|min\.?|minimum|en\s+az|sepette|sepet\s+tutarı)\s*)$/i;
const SHIPPING = /kargo|teslimat|gönderim|gonderim|shipping|delivery/i;
/** Returns price strings in text that look like a real amount (≥ 2 digits, not a year or phone, not a threshold). */
export function findPrices(text) {
  const out = [];
  const t = String(text || '');
  for (const m of t.matchAll(PRICE)) {
    const digits = m[0].replace(/\D/g, '');
    if (digits.length < 2 || digits.length > 9) continue;
    const before = t.slice(Math.max(0, m.index - 40), m.index), after = t.slice(m.index + m[0].length, m.index + m[0].length + 40);
    if (AFTER_THRESHOLD.test(after) || BEFORE_THRESHOLD.test(before)) continue;
    // a free-shipping line names its amount next to the word kargo / shipping (in the same sentence)
    if (SHIPPING.test(after.slice(0, 30).split(/[.!?|•·]/)[0]) || SHIPPING.test(before.slice(-25).split(/[.!?|•·]/).pop())) continue;
    out.push(m[0].trim());
  }
  return [...new Set(out)];
}

/** Intent keywords from a phrase: "kasko teklifi al" → folded stems, plus the default quote vocabulary. */
export function intentWords(phrase, extra = []) {
  const base = fold(phrase).split(/[^a-z0-9]+/).filter(w => w.length > 2).map(w => w.slice(0, Math.max(4, w.length - 2)));
  return [...new Set([...base, ...extra.map(fold)])];
}
export const QUOTE_WORDS = ['teklif', 'fiyat', 'hesapla', 'sorgula', 'hemen al', 'satin al', 'quote', 'price', 'get started', 'check price', 'basla'];

/**
 * cand = { text, href, ariaLabel, inFooter, inNav, primary, inViewport, area } → score (higher = more likely the
 * next step of the task). 0 = not a candidate.
 */
export function intentScore(cand, words, stop) {
  const text = fold([cand.text, cand.ariaLabel].filter(Boolean).join(' '));
  const href = fold(cand.href || '');
  if (!text && !href) return 0;
  if (stop && stop.test(cand.text || '')) return 0;
  if (/^(tel|mailto|javascript):/.test(href) || /\.(pdf|docx?|xlsx?)(\?|$)/.test(href)) return 0;
  if (/cerez|cookie|kvkk|gizlilik|privacy|aydinlatma|login|giris yap|uye ol|sign in|log in|kariyer|career|blog|haber|news|basin|press|iletisim|contact/.test(text)) return 0;
  let s = 0;
  for (const w of words) { if (text.includes(w)) s += 3; if (href.includes(w)) s += 2; }
  for (const w of QUOTE_WORDS) { const fw = fold(w); if (text.includes(fw)) s += 2; if (href.includes(fw.replace(/ /g, '-'))) s += 1; }
  if (!s) return 0;
  if (cand.primary) s += 2;
  if (cand.inViewport) s += 1;
  if (cand.inFooter) s -= 3;
  if (cand.inNav && !cand.primary) s -= 1;
  if (text.length > 60) s -= 1;
  return Math.max(0, s);
}

/** Pick the best unvisited candidate. Ties: in viewport, then larger area, then DOM order. */
export function pickNext(cands, words, stop, visited = new Set()) {
  let best = null;
  cands.forEach((c, i) => {
    const key = c.href ? c.href.replace(/#.*$/, '') : `btn:${fold(c.text)}`;
    if (visited.has(key)) return;
    const sc = intentScore(c, words, stop); if (!sc) return;
    const r = [sc, c.inViewport ? 1 : 0, c.area || 0, -i];
    const better = !best || (() => { for (let j = 0; j < r.length; j++) if (r[j] !== best.r[j]) return r[j] > best.r[j]; return false; })();
    if (better) best = { c, r, key, score: sc };
  });
  return best;
}

export const PERSONAL_TR = { nationalId: 'TC kimlik', phone: 'telefon', email: 'e-posta', name: 'ad soyad', birthDate: 'doğum tarihi', plate: 'plaka', vehicleDoc: 'ruhsat', address: 'adres', card: 'kart' };
export const personalTr = k => PERSONAL_TR[k] || k;

// Outcomes, in the order a visitor would care about them.
export const OUTCOMES = {
  VALUE: 'Fiyat görüldü',
  DATA_WALL: 'Fiyattan önce kişisel veri istendi',
  DEAD_END: 'Görevi sürdürecek bir bağlantı bulunamadı',
  MAX_STEPS: 'Adım sınırına ulaşıldı',
  BLOCKED: 'Site otomatik erişimi engelledi',
  ERROR: 'Sayfa açılamadı',
};

/** Summarise one site's steps into the race metrics. */
export function summarize(steps, outcome, { wpm = 200 } = {}) {
  const until = steps;
  const personal = [...new Set(until.flatMap(s => (s.fields || []).filter(f => f.personal).map(f => f.personal)))];
  const fieldsBefore = until.reduce((a, s) => a + (s.fields || []).length, 0);
  const words = until.reduce((a, s) => a + (s.viewportWords || 0), 0);
  return {
    outcome, outcomeLabel: OUTCOMES[outcome],
    steps: steps.length,
    clicks: steps.filter(s => s.clicked).length,
    fieldsSeen: fieldsBefore,
    personalAsked: personal,
    choicesMedian: median(steps.map(s => s.choices || 0)),
    wordsInView: words,
    readMinutes: +(words / wpm).toFixed(1),
    price: outcome === 'VALUE' ? (steps[steps.length - 1].prices || [])[0] || null : null,
    cookieBanner: steps.some(s => s.cookie && s.cookie.seen),
    a11yHints: steps.reduce((a, s) => a + (s.unlabeled || 0), 0),
  };
}
const median = xs => { const a = xs.filter(Number.isFinite).sort((x, y) => x - y); return a.length ? a[Math.floor((a.length - 1) / 2)] : 0; };

/** Rank sites: VALUE first by fewest clicks, then others by how far they got before the wall. */
export function rank(sites) {
  const order = { VALUE: 0, DATA_WALL: 1, MAX_STEPS: 2, DEAD_END: 3, BLOCKED: 4, ERROR: 5 };
  return [...sites].sort((a, b) => (order[a.summary.outcome] - order[b.summary.outcome])
    || (a.summary.clicks - b.summary.clicks) || (a.summary.personalAsked.length - b.summary.personalAsked.length) || (a.summary.wordsInView - b.summary.wordsInView));
}

/**
 * Draft findings from measured facts only. Each is a draft until a person reviews it (status: "draft").
 * Never states why a site does something, only what was measured.
 */
export function draftFindings(sites, clientName) {
  const out = []; const client = sites.find(s => s.name === clientName); if (!client) return out;
  const others = sites.filter(s => s !== client && !['BLOCKED', 'ERROR'].includes(s.summary.outcome));
  const cs = client.summary; let n = 1; const id = () => `RACE-${String(n++).padStart(2, '0')}`;
  const valueOthers = others.filter(o => o.summary.outcome === 'VALUE');
  if (cs.outcome !== 'VALUE' && valueOthers.length) out.push({ id: id(), status: 'draft', metric: 'outcome',
    title: `${clientName} fiyatı göstermeden duruyor (${cs.outcomeLabel}); ${valueOthers.map(o => o.name).join(', ')} fiyata ulaşıyor`,
    evidence: [client.steps[client.steps.length - 1]?.screenshot, ...valueOthers.map(o => o.steps[o.steps.length - 1]?.screenshot)].filter(Boolean) });
  if (cs.personalAsked.length) {
    const fewer = others.filter(o => o.summary.personalAsked.length < cs.personalAsked.length);
    out.push({ id: id(), status: 'draft', metric: 'personalAsked',
      title: `${clientName} ${cs.steps}. adımda ${cs.personalAsked.length} tür kişisel veri istiyor (${cs.personalAsked.map(personalTr).join(', ')})${fewer.length ? `; ${fewer.map(o => `${o.name}: ${o.summary.personalAsked.length}`).join(', ')}` : ''}`,
      evidence: [client.steps[client.steps.length - 1]?.screenshot].filter(Boolean) });
  }
  const best = others.length ? Math.min(...others.map(o => o.summary.wordsInView)) : null;
  if (best !== null && cs.wordsInView > best * 1.5 && cs.wordsInView - best > 80) out.push({ id: id(), status: 'draft', metric: 'wordsInView',
    title: `${clientName} yolunda ekranda okunacak ${cs.wordsInView} kelime var; en az olan rakipte ${best}`, evidence: client.steps.map(s => s.screenshot).filter(Boolean) });
  const bestChoices = others.length ? Math.min(...others.map(o => o.summary.choicesMedian)) : null;
  if (bestChoices !== null && cs.choicesMedian > bestChoices * 1.5 && cs.choicesMedian - bestChoices >= 8) out.push({ id: id(), status: 'draft', metric: 'choicesMedian',
    title: `${clientName} her adımda ortanca ${cs.choicesMedian} tıklanabilir seçenek gösteriyor; en sade rakipte ${bestChoices} (Hick: seçenek arttıkça karar süresi artar)`, evidence: client.steps.map(s => s.screenshot).filter(Boolean) });
  if (cs.cookieBanner && others.some(o => !o.summary.cookieBanner)) out.push({ id: id(), status: 'draft', metric: 'cookieBanner',
    title: `${clientName} ilk ekranda çerez bandıyla açılıyor; ${others.filter(o => !o.summary.cookieBanner).map(o => o.name).join(', ')} açılmıyor`, evidence: [client.steps[0]?.screenshot].filter(Boolean) });
  return out;
}

/**
 * Executable promises. targets = [{ id, site, task?, outcome: "VALUE", maxClicks?, maxPersonal?, maxWordsInView? }]
 * site: a site name or "client". Returns [{ id, site, status: PASS|FAIL|NOT_RUN, checks: [{ what, want, got, ok }] }].
 * NOT_RUN when the site is missing, blocked or errored: a promise is never marked kept without a measurement.
 */
export function checkTargets(race, targets) {
  return (targets || []).map(t => {
    const name = t.site === 'client' ? race.client : t.site;
    const s = (race.sites || []).find(x => x.name === name);
    if (!s || ['BLOCKED', 'ERROR'].includes(s.summary.outcome) || (t.task && t.task !== race.task)) return { id: t.id, site: name, status: 'NOT_RUN', checks: [] };
    const m = s.summary, checks = [];
    if (t.outcome) checks.push({ what: 'outcome', want: t.outcome, got: m.outcome, ok: m.outcome === t.outcome });
    if (t.maxClicks != null) checks.push({ what: 'clicks', want: `≤ ${t.maxClicks}`, got: m.clicks, ok: m.clicks <= t.maxClicks });
    if (t.maxPersonal != null) checks.push({ what: 'personalAsked', want: `≤ ${t.maxPersonal}`, got: m.personalAsked.length, ok: m.personalAsked.length <= t.maxPersonal });
    if (t.maxWordsInView != null) checks.push({ what: 'wordsInView', want: `≤ ${t.maxWordsInView}`, got: m.wordsInView, ok: m.wordsInView <= t.maxWordsInView });
    return { id: t.id, site: name, status: checks.every(c => c.ok) ? 'PASS' : 'FAIL', checks };
  });
}
