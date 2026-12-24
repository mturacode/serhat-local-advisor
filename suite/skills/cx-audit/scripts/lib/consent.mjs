/**
 * cx-audit / lib/consent.mjs — pure part of consent-check.mjs (R4). No browser, no dependencies.
 *
 * Measures the cookie panel against the KVKK Çerez Uygulamaları Hakkında Rehber; it never states legal conformity.
 * Each check names the guide page and reports MATCH, GAP or NOT_MEASURED with the measured values.
 */

export const GUIDE = 'KVKK Çerez Uygulamaları Hakkında Rehber';
export const GUIDE_URL = 'https://www.kvkk.gov.tr/SharedFolderServer/CMSFiles/fb193dbb-b159-4221-8a7b-3addc083d33f.pdf';
export const STATUS = { MATCH: 'MATCH', GAP: 'GAP', NOT_MEASURED: 'NOT_MEASURED' };

export const CHECKS = {
  C1: { page: '30, 55', rule: "'kabul et', 'reddet' ve 'tercihler' eşit derecede (renk, büyüklük, punto) sunulur" },
  C2: { page: '55', rule: 'ilk katmanda kabul ve ret butonlarının her ikisi de yer alır' },
  C3: { page: '30, 55', rule: "ilk katmanda 'tercihler' (ayrı rıza) butonu yer alır" },
  C4: { page: '31', rule: 'açık rıza gerektiren çerezler yönetim panelinde ilk elde pasif gelir' },
  C5: { page: '29', rule: 'açık rıza çerezler yerleştirilmeden önce alınır (rızadan önce üçüncü taraf istek yok)' },
};

// Tolerances for "eşit": same colours and font, height within 2 px, width ratio ≥ 0.8 (labels differ in length).
export const TOL = { fontPx: 0.5, heightPx: 2, widthRatio: 0.8 };

const REJECT = /redd|reject|decline|deny|kabul etm|yaln[ıi]zca? (zorunlu|gerekli)|sadece (zorunlu|gerekli)|only (necessary|essential)|necessary only/i;
const PREFS = /tercih|ayar|y[öo]net|[öo]zelle[şs]tir|yap[ıi]land[ıi]r|settings|preferences|customi[sz]e|manage/i;
const ACCEPT = /kabul|accept|izin ver|onayla|allow|agree|tamam/i;

/** Button label → role. Reject is tested first: "Kabul etmiyorum" is a refusal. */
export function classify(text) {
  const t = String(text || '').replace(/\s+/g, ' ').trim();
  if (!t) return null;
  if (REJECT.test(t)) return 'reject';
  if (PREFS.test(t)) return 'prefs';
  if (ACCEPT.test(t)) return 'accept';
  return null;
}

/** Visual differences of button b from the accept button a (both from measure()). */
export function compare(a, b) {
  const d = [];
  if (a.bg !== b.bg) d.push(`arka plan ${b.bg} / ${a.bg}`);
  if (a.color !== b.color) d.push(`yazı rengi ${b.color} / ${a.color}`);
  if (Math.abs(a.fontSize - b.fontSize) > TOL.fontPx) d.push(`punto ${b.fontSize}px / ${a.fontSize}px`);
  if (String(a.fontWeight) !== String(b.fontWeight)) d.push(`kalınlık ${b.fontWeight} / ${a.fontWeight}`);
  if (Math.abs(a.h - b.h) > TOL.heightPx) d.push(`yükseklik ${b.h}px / ${a.h}px`);
  const ratio = Math.min(a.w, b.w) / Math.max(a.w, b.w || 1);
  if (!(ratio >= TOL.widthRatio)) d.push(`genişlik ${b.w}px / ${a.w}px`);
  return d;
}

/** Registrable domain, enough for first/third-party: last two labels, three for com.tr-style suffixes. */
export function site(host) {
  const p = String(host || '').toLowerCase().replace(/\.$/, '').split('.').filter(Boolean);
  if (p.length <= 2) return p.join('.');
  const second = /^(com|org|net|gov|edu|gen|co|ac|bel|k12|biz|info|web|av|dr|bbs|name|tel|tv)$/;
  return (p.at(-1).length === 2 && second.test(p.at(-2)) ? p.slice(-3) : p.slice(-2)).join('.');
}

// Consent tools load from their own CDN to show the panel; those requests are not counted as tracking.
export const CMP_HOSTS = ['cookielaw.org', 'onetrust.com', 'cookiebot.com', 'usercentrics.eu', 'didomi.io', 'trustarc.com', 'consentmanager.net', 'iubenda.com', 'cookieyes.com', 'quantcast.com'];

/** Requests made before any consent click that go to another site (and are not the consent tool itself). */
export function thirdParty(urls, pageUrl) {
  let own = '';
  try { own = site(new URL(pageUrl).hostname); } catch {}
  const out = [];
  for (const u of urls) {
    let h;
    try { const x = new URL(u); if (!/^https?:$/.test(x.protocol)) continue; h = x.hostname; } catch { continue; }
    const s = site(h);
    if (own && s === own) continue;
    if (CMP_HOSTS.includes(s)) continue;
    out.push(u);
  }
  return [...new Set(out)];
}

const check = (id, status, detail) => ({ id, page: CHECKS[id].page, rule: CHECKS[id].rule, status, detail });

/**
 * m = { banner: bool, buttons: [{ role, text, visible, bg, color, fontSize, fontWeight, w, h }],
 *       toggles: [{ label, checked, disabled }], requests: [url], pageUrl }
 * toggles are the consent checkboxes/switches seen on the first layer or after opening preferences.
 */
export function judge(m) {
  const tp = thirdParty(m.requests || [], m.pageUrl);
  const c5 = tp.length
    ? check('C5', STATUS.GAP, `rızadan önce ${tp.length} üçüncü taraf istek: ${tp.slice(0, 3).map(u => new URL(u).hostname).join(', ')}`)
    : check('C5', STATUS.MATCH, 'rızadan önce üçüncü taraf istek yok');
  if (!m.banner) {
    const nm = (id) => check(id, STATUS.NOT_MEASURED, 'çerez paneli bulunamadı');
    return { banner: false, checks: [nm('C1'), nm('C2'), nm('C3'), nm('C4'), c5], thirdParty: tp };
  }
  const first = (role) => (m.buttons || []).find(b => b.role === role && b.visible);
  const acc = first('accept'), rej = first('reject'), pref = first('prefs');
  const checks = [];
  if (!acc) checks.push(check('C1', STATUS.NOT_MEASURED, 'ilk katmanda kabul butonu bulunamadı'));
  else {
    const diffs = [rej && ['reddet', compare(acc, rej)], pref && ['tercihler', compare(acc, pref)]].filter(Boolean).filter(([, d]) => d.length);
    if (!rej && !pref) checks.push(check('C1', STATUS.NOT_MEASURED, 'karşılaştırılacak ret ya da tercihler butonu yok'));
    else checks.push(diffs.length
      ? check('C1', STATUS.GAP, diffs.map(([n, d]) => `${n}: ${d.join(', ')}`).join('; ') + ' (ölçülen / kabul)')
      : check('C1', STATUS.MATCH, 'renk, punto ve büyüklük kabul butonuyla aynı'));
  }
  const hiddenRej = (m.buttons || []).some(b => b.role === 'reject' && !b.visible);
  checks.push(rej ? check('C2', STATUS.MATCH, `ret butonu ilk katmanda: "${rej.text}"`)
    : check('C2', STATUS.GAP, hiddenRej ? 'ret butonu yalnız ilk katmanda görünmeyen bir yerde (gizli ret)' : 'ilk katmanda ret butonu yok'));
  checks.push(pref ? check('C3', STATUS.MATCH, `tercihler butonu: "${pref.text}"`) : check('C3', STATUS.GAP, 'ilk katmanda tercihler butonu yok'));
  const pre = (m.toggles || []).filter(t => t.checked && !t.disabled);
  if (!(m.toggles || []).length) checks.push(check('C4', STATUS.NOT_MEASURED, 'onay kutusu ya da anahtar bulunamadı'));
  else checks.push(pre.length
    ? check('C4', STATUS.GAP, `ön-işaretli: ${pre.map(t => t.label || '?').join(', ')} (kilitli zorunlu kutular sayılmaz)`)
    : check('C4', STATUS.MATCH, `${m.toggles.length} kutu, değiştirilebilir olanların hepsi pasif`));
  checks.push(c5);
  return { banner: true, checks, thirdParty: tp };
}

const TITLES = {
  C1: 'Çerez panelinde ret ve tercihler butonları kabul butonundan farklı sunuluyor',
  C2: 'Çerez panelinin ilk katmanında ret butonu yok',
  C3: 'Çerez panelinin ilk katmanında tercihler butonu yok',
  C4: 'Çerez panelinde açık rıza gerektiren kutular ön-işaretli geliyor',
  C5: 'Rıza verilmeden önce üçüncü taraf istekler yükleniyor',
};
const RECS = {
  C1: 'Kabul, ret ve tercihler butonlarını aynı renk, punto ve boyutta tek bir düğme varyantıyla göster',
  C2: "İlk katmana kabul butonuyla eşit bir 'Reddet' butonu ekle",
  C3: "İlk katmana ayrı rıza için 'Tercihler' butonu ekle",
  C4: 'Zorunlu olmayan çerez kutularını varsayılan olarak kapalı getir',
  C5: 'Üçüncü taraf etiketleri yalnız ilgili rıza verildikten sonra yükle',
};
const SEV = { C1: 2, C2: 3, C3: 2, C4: 3, C5: 3 };

/** GAP checks → findings.json rows (method measured). ids: ids already used; evidence: path of consent.json. */
export function toFindings(result, { ids = [], journey, evidence = 'consent/consent.json', url = '' } = {}) {
  let n = Math.max(0, ...ids.map(i => /^CX-(\d+)$/.exec(i)?.[1]).filter(Boolean).map(Number));
  return result.checks.filter(c => c.status === STATUS.GAP).map(c => ({
    id: `CX-${String(++n).padStart(2, '0')}`,
    lens: 'personal',
    category: 'trust',
    title: TITLES[c.id],
    ...(journey ? { journey } : {}),
    step: null,
    evidence: `${evidence} ${c.id}: ${c.detail}; ${GUIDE} s. ${c.page} ile ölçülen fark (uygunluk beyanı değildir)`,
    severity: SEV[c.id],
    severityBy: 'rule',
    frequency: 'every visit',
    confidence: 'High',
    recommendation: RECS[c.id],
    effort: 'S',
    method: 'measured',
    status: 'open',
    retest: `node cx-audit/scripts/consent-check.mjs 03-audit/consent ${url || '<url>'} → ${c.id} MATCH`,
  }));
}

/** Replace earlier consent-check rows, keep the rest. */
export function merge(existing, rows) {
  const keep = existing.filter(f => !/consent-check\.mjs/.test(f.retest || ''));
  const used = keep.map(f => f.id);
  const renum = toFindingsIds(rows, used);
  return [...keep, ...renum];
}
function toFindingsIds(rows, used) {
  let n = Math.max(0, ...used.map(i => /^CX-(\d+)$/.exec(i)?.[1]).filter(Boolean).map(Number));
  return rows.map(r => ({ ...r, id: `CX-${String(++n).padStart(2, '0')}` }));
}

const CLAIM = /(kvkk|gdpr|çerez|cookie|rıza|consent)[^.]{0,60}\b(uyumlu|uygundur|uygun(dur)?\s*(ol|bul)|compliant|conform)/i;

/** Lint: findings that quote consent-check must point at a consent.json; no legal conformity claims; every GAP has a row. */
export function lintConsent(findings, consent, { hasFile = () => true } = {}) {
  const errors = [], warnings = [];
  for (const f of findings || []) {
    const text = [f.title, f.recommendation].concat(f.evidence).join(' ');
    if (CLAIM.test(text)) errors.push(`${f.id} states legal conformity; write the measured gap and the guide page instead`);
    if (/consent-check\.mjs/.test(f.retest || '')) {
      const path = /(\S*consent\.json)/.exec([].concat(f.evidence).join(' '))?.[1];
      if (f.method !== 'measured') errors.push(`${f.id} comes from consent-check.mjs but method is not "measured"`);
      if (!path) errors.push(`${f.id} comes from consent-check.mjs but cites no consent.json`);
      else if (!hasFile(path)) errors.push(`${f.id} cites ${path}, which does not exist`);
    }
  }
  if (consent?.checks) {
    const rows = (findings || []).filter(f => /consent-check\.mjs/.test(f.retest || '')).map(f => [].concat(f.evidence).join(' '));
    const open = consent.checks.filter(c => c.status === STATUS.GAP && !rows.some(e => e.includes(` ${c.id}:`)));
    if (open.length) warnings.push(`consent gap(s) ${open.map(c => c.id).join(', ')} have no finding (consent-check.mjs --write)`);
  }
  return { errors, warnings };
}
