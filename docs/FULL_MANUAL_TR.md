# Serhat Local Advisor v5.9.0 — Tam Türkçe Kullanım Kılavuzu (Karbonat Full-Agency OS)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

**42 Uzman Skill · 175 Çevrimdışı CLI Komutu · 22 Uçtan Uca Playbook · 6 Wayfinder Senaryosu · 0 Vendor Kilidi**

- **Canlı Şifreli Tanıtım Portalı:** https://serhat-local-advisor-showcase.vercel.app *(Şifre: `Karbonat2027`)*
- **GitHub Reposu:** https://github.com/mturacode/serhat-local-advisor
- **Son Release:** https://github.com/mturacode/serhat-local-advisor/releases/tag/v5.9.0

---

## 1. Hızlı Kurulum

### Claude Desktop / Cowork (Önerilen)
1. GitHub Release sayfasından `serhat-local-advisor-v5.9.0.zip` dosyasını indir.
2. **Claude Desktop → Plugins → Upload Plugin** ile yükle.
3. İlk mesajda doğrudan Türkçe konuş: *"Nereden başlayacağımı bilmiyorum, bana Wayfinder çalıştır."*

### CLI / Codex / Cursor / Claude Code
```bash
git clone https://github.com/mturacode/serhat-local-advisor.git
cd serhat-local-advisor/suite
python3 install.py
python3 workbench.py doctor --project-root .
```

---

## 2. 🧭 Wayfinder — Yolunu Kaybedersen İlk Çalıştıracağın Komut

42 skill arasında hangisini seçeceğini bilemiyorsan tek komut yeter:

```bash
# Tüm 6 senaryoyu listele
python3 suite/workbench.py wayfind --list

# Serbest Türkçe/İngilizce durum yaz
python3 suite/workbench.py wayfind --query "müşteri revizyonda logo büyütelim dedi"

# Doğrudan senaryo ID ver
python3 suite/workbench.py wayfind --scenario production
```

| Senaryo | Başlık | Önerilen Playbook | İlk Skill Zinciri |
|---|---|---|---|
| `start` | İlk kullanım / Yolumu kaybettim | `decide` | `as-prompt-fixer`, `as-question-contract`, `as-local-advisor` |
| `pitch` | Konkür / Yeni müşteri kazanma | `win-pitch` | `as-agency-president`, `as-brief-deconstructor`, `as-pitch-deck-craft`, `as-newbiz-chemistry-radar` |
| `strategy` | Marka stratejisi, CFO bütçe & GEO | `architect-brand` | `as-brand-strategy-architect`, `as-cfo-effectiveness-lab`, `as-stakeholder-media-architect`, `as-geo-share-of-model` |
| `creative` | Yaratıcı fikir, kıyaslama & sentez | `diverge-compare-synthesize` | `as-idea-divergence-engine`, `as-strategy-concept-comparator`, `as-integrative-synthesizer` |
| `production` | Film, ünlü, ses, metin & ödül | `produce-hero-film` | `as-talent-sonic-production`, `as-turkish-copy-verbal-studio`, `as-award-jury-simulator`, `as-creative-director-review` |
| `shield` | Hukuk, linç, revizyon & COO kalkanı | `shield-turkey-launch` | `as-turkey-risk-shield`, `as-brief-deconstructor`, `as-agency-president`, `as-agency-pricing-architect` |

### 3 Adımda Toparlanma Protokolü
1. Ne yapmak istediğini tek cümleyle yaz ve `wayfind --query "..."` çalıştır.
2. Dönen `starter_prompt_tr` metnini Claude Desktop'a yapıştır veya önerilen playbook zincirindeki ilk skill'i çalıştır.
3. Her skill'in **Stop Kuralı** geçmeden "bitti" deme.

---

## 3. Tüm 42 Skill Kataloğu (Canlı Test Onaylı)

### Yönetim, COO & Fiyatlama (4 Skill)

#### `as-agency-president` — ✓ PASS (exit 0, 306 ms)
- **Ne işe yarar:** Ajans Başkanı masası: Konkür/Pitch Go-NoGo ROI kapısı, retainer kârlılık/kapsam kayması ve Marka Takımı kapasite koruması
- **3 Adımlı Döngü:** 1) Gate pitches on Expected ROI, spec-work trap and team load (agency-pitch-gate). 2) Audit retainer burn %, effective hourly rate and scope creep (agency-retainer-health). 3) Protect Marka Takimi balance & low turnover (agency-team-check) and render PRESIDENT_DESK.md.
- **İlk Komut:** `agency-pitch-gate --client "..." --annual-fee ... --pitch-cost ... --win-prob ...`
- **Stop Kuralı:** never enter a NO_GO unpaid spec trap or ignore >115% retainer over-servicing / >85% Marka Takimi burnout

#### `as-newbiz-chemistry-radar` — ✓ PASS (exit 0, 354 ms)
- **Ne işe yarar:** Proaktif CMO tanışma toplantısı, kategori körlüğü (sea of sameness) analizi ve Karbonat'ın 189 ödüllü arşivinden kanıt eşleştirici
- **3 Adımlı Döngü:** 1) Pin prospect trigger & category sea-of-sameness cliché (biz-scan). 2) Match verified Karbonat Ödül Müzesi proof points (biz-proof-match). 3) Pass Anti-Free-Spec gate (biz-chemistry) and emit CMO_DOOR_OPENER.md.
- **İlk Komut:** `biz-scan --prospect "..." --category "..." --rival-cliche "..." --whitespace-angle "..." --trigger-event "..."`
- **Stop Kuralı:** biz-chemistry must pass Anti-Free-Spec gate (zero unpaid campaign concepts given away in chemistry meetings)

#### `as-cfo-effectiveness-lab` — ✓ PASS (exit 0, 328 ms)
- **Ne işe yarar:** CFO/CMO bütçe savunması: IPA 60/40 kategori oranları, eSOV pazar payı modeli, Going Dark kaybı ve System1 reklam ön-testi
- **3 Adımlı Döngü:** 1) Benchmark category Brand:Activation split & Going Dark decay (eff-budget). 2) Model eSOV market-share growth (eff-esov). 3) Audit concept on System1 Star/Right-Brain & 3s Brand Fluency (eff-pretest) and emit CFO_EFFECTIVENESS_MEMO.md.
- **İlk Komut:** `eff-budget --brand "..." --category finance --current-brand-pct 35 --going-dark-years 1`
- **Stop Kuralı:** eff-pretest must PASS (Star >= 2.5 and early 3s DBA branding) before committing full shoot & media budget

#### `as-agency-pricing-architect` — ✓ PASS (exit 0, 494 ms)
- **Ne işe yarar:** AI verimlilik paradoksu çözümü, AMI 55/25/20 AGI kârlılığı, Blair Enns 3 seçenekli değer fiyatlaması ve Türkiye TÜFE/kur retainer sözleşmesi
- **3 Adımlı Döngü:** 1) Stress-test Account AGI on AMI 55/25/20 (price-agi). 2) Convert hourly scopes to Blair Enns 3-Option AI-Velocity pricing (price-ai-options) & TÜFE/FX MSA clauses (price-inflation-msa). 3) Stage value-anchored renewal (price-renegotiate).
- **İlk Komut:** `price-agi --client "..." --gross-revenue 500000 --pass-throughs 100000 --delivery-cost 240000 --overhead-cost 100000`
- **Stop Kuralı:** price-renegotiate strictly blocks internal-cost excuses (rent/salaries/overhead); anchor exclusively on client outcomes & velocity

### Strateji, Fikir & GEO (7 Skill)

#### `as-brief-deconstructor` — ✓ PASS (exit 0, 321 ms)
- **Ne işe yarar:** Müşteri brief'ini gerçek iş problemi, tüketici içgörüsü, platform fikri ve Marka Takımı kapsamına ayırma
- **3 Adımlı Döngü:** 1) Separate raw client ask from commercial problem (brief-open). 2) Pin human truth, brand truth, consumer tension and platform idea (brief-tension). 3) Lock deliverables, channels and out-of-scope boundaries (brief-scope) and gate via brief-check.
- **İlk Komut:** `brief-open --client "..." --brand "..." --raw-brief "..." --business-problem "..."`
- **Stop Kuralı:** brief-check returns NEEDS_CLIENT_PUSHBACK (exit 2) until commercial KPI, consumer tension, platform idea and out-of-scope are pinned

#### `as-brand-strategy-architect` — ✓ PASS (exit 0, 330 ms)
- **Ne işe yarar:** Head of Strategy masası: Ehrenberg-Bass Kategori Giriş Noktaları (CEP), Ayırt Edici Marka Varlıkları (DBA) ve Karbonat 4 sütunlu marka mimarisi
- **3 Adımlı Döngü:** 1) Pin commercial ambition & perception shift (strat-open). 2) Map >=3 CEPs and audit >=2 DBAs on Fame x Uniqueness to block premature rebrands. 3) Map positioning across Karbonat's 4 pillars and pass strat-check.
- **İlk Komut:** `strat-open --brand "..." --category "..." --business-ambition "..." --current-perception "..." --desired-territory "..."`
- **Stop Kuralı:** strat-check must return BOARDROOM_READY (>=3 CEPs with GROWTH whitespace, >=2 DBAs, zero unapproved premature rebrand traps)

#### `as-idea-divergence-engine` — ✓ PASS (exit 0, 313 ms)
- **Ne işe yarar:** LLM klişelerini kırarak Goldenberg 6/16 ödüllü reklam şablonları, Koestler bisosiasyon ve yenilik taramasıyla özgün yaratıcı alanlar üretme
- **3 Adımlı Döngü:** 1) Open morphological box with banned clichés (idea-box). 2) Generate >=3 orthogonal seeds across distinct Goldenberg templates & distant Koestler matrices with tail p<0.20 (idea-seed). 3) Pass idea-novelty deduplication gate.
- **İlk Komut:** `idea-box --brand "..." --brief-tension "..." --ban-cliche "..."`
- **Stop Kuralı:** idea-novelty must return ORTHOGONAL_PASS (>=3 distinct Goldenberg templates, zero Jaccard >=0.50 hivemind collisions); zero-shot ungrounded demographic personas are blocked

#### `as-strategy-concept-comparator` — ✓ PASS (exit 0, 319 ms)
- **Ne işe yarar:** 3-6 strateji veya kampanya fikrini önyargısız karşılaştırma: konum-değişmeli ikili turnuva, Bradley-Terry sıralaması, Pugh Matrisi ve WWHTBT
- **3 Adımlı Döngü:** 1) Open comparison with Datum (cmp-open) and add normalized candidates with Porter trade-off, Wardley stage & WWHTBT (cmp-add). 2) Record position-swapped pairwise matches (cmp-match). 3) Compute Bradley-Terry MLE, Pugh Matrix & Pareto-diverse Parents A/B (cmp-rank).
- **İlk Komut:** `cmp-open --question "..." --datum-id C1`
- **Stop Kuralı:** Every pair must be evaluated in both orders (A,B) and (B,A); position-flip rate >25% flags weak contrast before synthesis

#### `as-integrative-synthesizer` — ✓ PASS (exit 0, 390 ms)
- **Ne işe yarar:** İki güçlü strateji/fikri sulandırmadan sentezleme (A + B -> C): Hidden Gem, Double Down, Decomposition ve Anti-Uzlaşma devre kesicisi
- **3 Adımlı Döngü:** 1) Pin Parent A, Parent B & their either/or tension (syn-open). 2) Draft candidate hybrids along Hidden Gem, Double Down or Decomposition with explicit Porter trade-offs (syn-draft). 3) Gate via syn-verify (must beat BOTH parents >50%) before syn-report.
- **İlk Komut:** `syn-open --parent-a "..." --parent-b "..." --core-tension "..."`
- **Stop Kuralı:** syn-verify rejects any mushy compromise unless Hybrid C beats BOTH Parent A and Parent B (>50%) with Rumelt consistency intact

#### `as-geo-share-of-model` — ✓ PASS (exit 0, 512 ms)
- **Ne işe yarar:** Yapay zeka arama görünürlüğü (GEO/AEO · Share of Model™) rakip karşılaştırması, Princeton KDD 2024 kanıt bloğu denetimi ve marka stratejisi yol haritası
- **3 Adımlı Döngü:** 1) Benchmark client vs category leader across >=2 AI engines (geo-audit). 2) Audit copy for quotes (+40.9%), stats (+30.6%), citations (+27.5%) & keyword stuffing (-8.3%) via geo-proof-check. 3) Emit GEO_SHARE_OF_MODEL.md via geo-playbook.
- **İlk Komut:** `geo-audit --brand "..." --category "..." --engine chatgpt --client-som-pct 15 --leader-name "..." --leader-som-pct 48`
- **Stop Kuralı:** geo-proof-check blocks legacy keyword stuffing (>4.5% density) and requires multi-engine verification (conversational vs citation-first AI engines share only ~11% domains)

#### `as-stakeholder-media-architect` — ✓ PASS (exit 0, 306 ms)
- **Ne işe yarar:** Çok paydaşlı B2B2C mesaj matrisi (ev sahibi/usta/mimar/bayi), COM-B davranış bariyeri ve perakende medya / CTV erişim hakemi
- **3 Adımlı Döngü:** 1) Validate >=3 decision stakeholders + COM-B barrier match (b2b2c-matrix-check). 2) Audit media agency plans for >100% deduplication errors, frequency waste & retail-media DBA coherence (media-attention-referee). 3) Resolve all blocked gaps before client media sign-off.
- **İlk Komut:** `b2b2c-matrix-check --brand "..." --brand-promise "..." --behavior-barrier opportunity --proposed-tactic integrated-channel-enablement --stakeholder "Ev Sahibi|...|TV" --stakeholder "Usta|...|Dealer" --stakeholder "Bayi|...|B2B"`
- **Stop Kuralı:** b2b2c-matrix-check rejects awareness-film-only tactics on Opportunity barriers; media-attention-referee blocks naive >100% reach sums

### Kreatif, Prodüksiyon, Ses, Metin & Ödül (5 Skill)

#### `as-creative-director-review` — ✓ PASS (exit 0, 322 ms)
- **Ne işe yarar:** Kreatif Direktör değerlendirmesi: 6 eksenli kampanya puanlama, Çekim / Hibrit AI-CGI / Full-AI prodüksiyon kararı ve RÖK kontrolü
- **3 Adımlı Döngü:** 1) Open campaign review (cd-open) and score routes across 6 axes + logo-swap test (cd-score). 2) Validate production tier — full-shoot vs hybrid-ai vs full-ai (cd-production). 3) Run RÖK & AI IP/likeness pre-flight (cd-rok-check) and let cd-verdict gate GREENLIGHT vs REWORK vs KILL.
- **İlk Komut:** `cd-open --campaign "..." --platform-idea "..." --production-tier hybrid-ai`
- **Stop Kuralı:** cd-verdict blocks on logo-swap failure, score <6.0 or open RÖK / AI IP-likeness blockers

#### `as-award-jury-simulator` — ✓ PASS (exit 0, 328 ms)
- **Ne işe yarar:** Effie Türkiye, Felis, Kristal Elma ve Brandverse jürilerini resmi ağırlıklar, diskalifiye kontrolleri ve 2 dk vaka filmi senaryosuyla simüle etme
- **3 Adımlı Döngü:** 1) Open program & log sourced baseline/result/confounder metrics (award-open + award-evidence). 2) Score on official rubric (award-score). 3) Run award-audit to catch Effie blind leaks or forbidden case videos before award-pack.
- **İlk Komut:** `award-open --campaign "..." --brand "..." --program effie --category "..." --air-dates "2026-01..2026-06"`
- **Stop Kuralı:** award-audit must return SUBMISSION_READY (zero Effie blind leaks, zero forbidden case videos, sourced baselines & confounders addressed) before filing

#### `as-turkey-risk-shield` — ✓ PASS (exit 0, 333 ms)
- **Ne işe yarar:** Yayın öncesi Türkiye hukuk & linç kalkanı: 1 Ağustos 2026 Reklam Kurulu ceza hesabı (6502) ve sosyal medya linç / kültürel kriz tarayıcısı
- **3 Adımlı Döngü:** 1) Audit ad copy & channel against 1 Aug 2026 Reklam Kurulu overhaul (tr-reklam-audit). 2) Scan special-day, AI-slop, shrinkflation & crisis-tone backlash risks (tr-linc-scan). 3) Render TURKEY_RISK_SHIELD.md.
- **İlk Komut:** `tr-reklam-audit --campaign "..." --channel internet-social --copy-text "..."`
- **Stop Kuralı:** tr-reklam-audit (LEGAL_CLEAR) and tr-linc-scan (CLEAR_TO_AIR) must both PASS before airing

#### `as-talent-sonic-production` — ✓ PASS (exit 0, 320 ms)
- **Ne işe yarar:** Ünlü vampir etkisi testi, 3 yapım şirketi teklif kıyaslama (Triple-Bid), PPM çekim öncesi denetimi ve radyo/jingle sonic branding kontrolü
- **3 Adımlı Döngü:** 1) Gate celebrity fit & vampire risk (talent-vampire-check). 2) Audit radio/audio pacing & early brand mention (sonic-audio-audit). 3) Normalize 3 production bids (prod-triple-bid) & verify PPM sign-offs (prod-ppm-lint).
- **İlk Komut:** `talent-vampire-check --talent "..." --brand "..." --brand-congruence 8 --other-brand-deals-12m 1 --scandal-risk 2 --idea-survives-without-celebrity`
- **Stop Kuralı:** Never greenlight celebrity fees if talent-vampire-check returns REJECT_VAMPIRE_RISK or shoot if prod-ppm-lint fails

#### `as-turkish-copy-verbal-studio` — ✓ PASS (exit 0, 333 ms)
- **Ne işe yarar:** Metin yazarı masası: markaya özel Türkçe sözlü kimlik, açıkhava 7 kelime sınırı, %15 klişe tarayıcısı ve regüle iddia güvenlik kapısı
- **3 Adımlı Döngü:** 1) Pin brand addressing (sen/siz), tone & banned clichés (copy-verbal-init). 2) Lint TV/Reels/OOH/social copy for pacing, cliché ratio & regulated claims (copy-lint). 3) Rewrite flagged lines until copy-lint returns COPY_APPROVED.
- **İlk Komut:** `copy-verbal-init --brand "..." --addressing sen --tone "..." --regulated-category none`
- **Stop Kuralı:** copy-lint must return COPY_APPROVED (OOH <=7 words, cliché <=15%, zero prohibited regulated claims)

### Görsel, Sunum & Editoryal (4 Skill)

#### `as-ai-visual-director` — ✓ PASS (exit 0, 311 ms)
- **Ne işe yarar:** Claude Desktop için AI görsel ve video yönetmenliği: kod-vs-üretim seçimi, referans-öncelikli tutarlılık, storyboard hattı ve görsel doğruluk QA
- **3 Adımlı Döngü:** 1) Route asset type via vis-route (exact text/charts/storyboards -> HTML/CSS code; real people -> reference-first). 2) Lock canonical characters/3D packshots via vis-anchor. 3) Stage shots/videos with natural prose (vis-shot) and verify rendered pixels before shipping (vis-verify).
- **İlk Komut:** `vis-route --asset-type storyboard --recurring-subject`
- **Stop Kuralı:** never trust raw image models with exact copy/numbers (build in HTML/CSS) and never ship unverified shots

#### `as-pitch-deck-craft` — ✓ PASS (exit 0, 334 ms)
- **Ne işe yarar:** Claude Desktop için konkür sunumu, slayt ve müşteri teklif tasarımı: anlatı iskeleti, duvar-yazısı uyarısı, yer tutucu taraması ve görsel QA
- **3 Adımlı Döngü:** 1) Pin deck audience, format, palette and slide count (deck-init). 2) Map assertion-led slides keeping pitch density <=65 words (deck-slide) using brand-creative anti-AI-slop rules. 3) Render & inspect slides assuming defects exist (deck-qa) and pass deck-check before client delivery.
- **İlk Komut:** `deck-init --title "..." --audience creative-pitch --format pptx --target-slides 15`
- **Stop Kuralı:** never deliver a deck with open visual QA failures, leftover placeholders, or zero rendered visual inspections

#### `as-design-asset-studio` — ✓ PASS (exit 0, 494 ms)
- **Ne işe yarar:** Sosyal medya görselleri, afiş, 21x21 infografik ve marka tema paletlerini HTML/CSS/SVG ile piksel hassasiyetinde üretme
- **3 Adımlı Döngü:** 1) Select theme tokens (asset-theme) and plan exact canvas + 21x21 infographic layout x style (asset-plan). 2) Author self-contained HTML/CSS or SVG directly for Claude Desktop Artifacts. 3) Run asset-check to verify zero placeholders or broken external links.
- **İlk Komut:** `asset-plan --title "..." --asset-type infographic --format instagram-4x5 --theme klein-swiss-editorial`
- **Stop Kuralı:** never ship HTML/SVG assets with leftover placeholders, broken CDN links or unverified viewBox dimensions

#### `as-editorial-showcase` — ✓ PASS (exit 0, 313 ms)
- **Ne işe yarar:** Dergi kalitesinde editoryal vaka kitapları, marka kitapları ve tek dosyalık kampanya mikrosite HTML prototipleri üretme
- **3 Adımlı Döngü:** 1) Pick magazine-spread or campaign-microsite mode and curated theme (editorial-scaffold). 2) Customize narrative spreads, photography slots and big-number cards without rounded-card clutter. 3) Validate responsive single-file portability via editorial-check.
- **İlk Komut:** `editorial-scaffold --mode campaign-microsite --brand "..." --title "..." --tagline "..." --output showcase.html`
- **Stop Kuralı:** editorial-check must PASS (responsive viewport, inlined CSS, H1 hierarchy, zero placeholders) before client preview

### Çekirdek Düşünme, Araştırma & Evrim (22 Skill)

#### `as-prompt-fixer` — ✓ PASS (exit 0, 610 ms)
- **Ne işe yarar:** Dağınık, hatalı veya parçalı prompt'u onarıp anlaşılan işi yürütme
- **3 Adımlı Döngü:** 1) Extract intent, context, scope and the implicit expectation — read meaning, not syntax. 2) Close small gaps with stated assumptions; ask only the ONE question that changes the deliverable. 3) Write the corrected brief, critique it once, then route to the skill the understanding names and execute.
- **İlk Komut:** `prompt-fix --prompt ...`
- **Stop Kuralı:** ask at most the questions that change the deliverable; everything else is assumed, marked and proceeded

#### `as-local-advisor` — ✓ PASS (exit 0, 305 ms)
- **Ne işe yarar:** Danışma, tasarım incelemesi, 'ne yapmalıyım', mimari/planlama yardımı
- **3 Adımlı Döngü:** 1) Restate the ask as a decision or design question. 2) Answer from what is already in the conversation: recommendation first, then the top risk and the one fact that would change it. 3) If stakes are high or two options are close, hand off to as-decision-review instead of padding the answer.
- **İlk Komut:** `advise-intake --question ... --context ... --mode planning`
- **Stop Kuralı:** ask one precise question when context is missing; do not scan files by default

#### `as-decision-review` — ✓ PASS (exit 0, 515 ms)
- **Ne işe yarar:** Seçenekler arasında seçim, ADR, ödünleşim matrisi, ön-ötüp
- **3 Adımlı Döngü:** 1) List the options and the hard constraints. 2) Score the top 2-3 options on 3-5 weighted criteria. 3) Name the reversibility class and the single criterion whose score could flip the winner.
- **İlk Komut:** `decision-score --spec-file decision.json`
- **Stop Kuralı:** the decision is not final until the ADR passes adr-check

#### `as-local-debug` — ✓ PASS (exit 0, 378 ms)
- **Ne işe yarar:** İsimlendirilmiş bir dosyada hata, düşen test veya stack trace
- **3 Adımlı Döngü:** 1) Reproduce with the smallest case; read only the named file. 2) State one falsifiable hypothesis and test it. 3) Two failed hypotheses → stop, run debug-report, ask for the missing information.
- **İlk Komut:** `debug-hypothesis --symptom ... --target-file ... --repro ...`
- **Stop Kuralı:** stop after 2 falsified hypotheses; run debug-report and ask for the missing information

#### `as-web-search` — ✓ PASS (exit 0, 387 ms)
- **Ne işe yarar:** 1-3 kaynak gerektiren tek bilgisel cevap (sürüm, fiyat, limit, tarih)
- **3 Adımlı Döngü:** 1) Search once for the exact fact. 2) Open one authoritative page and quote it verbatim. 3) Answer with quote + link, or declare the gap — never cite from memory.
- **İlk Komut:** `none (use the host's own search tool, then log the query)`
- **Stop Kuralı:** cite a page only after opening it; quote it verbatim in the log

#### `as-deep-research` — ✓ PASS (exit 0, 388 ms)
- **Ne işe yarar:** Birden çok kaynak ve sentez gerektiren araştırma
- **3 Adımlı Döngü:** 1) Split the topic into 3-5 sub-questions with a query budget. 2) For each: search, open the page, register source + claim with its quote. 3) Synthesize only from registered claims; what is missing stays a declared gap.
- **İlk Komut:** `research-init --topic ... --sub-question ... --max-queries 8`
- **Stop Kuralı:** stop at the query budget; record remaining gaps instead of continuing silently

#### `as-wide-search` — ✓ PASS (exit 0, 290 ms)
- **Ne işe yarar:** Birden çok varlığı aynı alanlarda tablo olarak karşılaştırma
- **3 Adımlı Döngü:** 1) Fix the entity × field matrix before searching. 2) Fill each cell from a page you actually opened. 3) Every remaining '?' becomes a sourced value or a declared gap.
- **İlk Komut:** `research-init --mode wide-matrix --entity ... --field ...`
- **Stop Kuralı:** a ? cell is not acceptable in the final matrix — search, or declare a gap

#### `as-evidence-audit` — ✓ PASS (exit 0, 346 ms)
- **Ne işe yarar:** Bir taslağın kaynaklarını, sayılarını ve iddialarını denetleme
- **3 Adımlı Döngü:** 1) Extract every claim and number from the draft. 2) Check each against an opened source (link + verbatim quote). 3) Verdict is PASS only when every claim is grounded; otherwise list exactly what to fix.
- **İlk Komut:** `audit-report --report-file FILE`
- **Stop Kuralı:** deliver only on PASS; a FAIL lists exactly what must be fixed

#### `as-delivery-verify` — ✓ PASS (exit 0, 3124 ms)
- **Ne işe yarar:** 'Bitti' demeden önce değişikliğin çalıştığını kanıtlama
- **3 Adımlı Döngü:** 1) Pick the verification level the claim requires. 2) Run the real command and capture its output. 3) Report at the observed level only — 'tested' means the test ran.
- **İlk Komut:** `verify-delivery --check L2:... --command ...`
- **Stop Kuralı:** never say 'done' or 'tested' above the level you observed

#### `as-artifact-studio` — ✓ PASS (exit 0, 339 ms)
- **Ne işe yarar:** Rapor, ADR, yönetici özeti, sunum iskeleti veya veri şeması yazma
- **3 Adımlı Döngü:** 1) Pick the template matching the artifact type. 2) Fill every section from logged facts. 3) No invented content — sections without material stay marked TODO with the reason.
- **İlk Komut:** `artifact-new --type ... --title ... --output ...`
- **Stop Kuralı:** no pre-written content — the template provides structure, you provide substance

#### `as-session-handoff` — ✓ PASS (exit 0, 1370 ms)
- **Ne işe yarar:** Oturumu bitirme, araç değiştirme, devretme veya kaldığı yerden devam
- **3 Adımlı Döngü:** 1) List the state: done / in flight / blocked, each with file paths and the next command. 2) Write the handoff pack. 3) Reader test: the next agent must be able to start without asking anything.
- **İlk Komut:** `handoff-pack --title ... --session-status ...`
- **Stop Kuralı:** a handoff that forces the reader to ask 'where is the context?' has failed

#### `as-spec-builder` — ✓ PASS (exit 0, 348 ms)
- **Ne işe yarar:** Bir talebi kabul kriterli, sınanabilir bir tarif dosyasına çevirme
- **3 Adımlı Döngü:** 1) Write goal and non-goals as one-liners. 2) Turn stories into Given/When/Then criteria. 3) Break into tasks that each verify at least one criterion; spec-check must pass before code.
- **İlk Komut:** `spec-new --goal ... --story ... --non-goal ...`
- **Stop Kuralı:** spec-check must PASS before implementation starts

#### `as-code-review` — ✓ PASS (exit 0, 356 ms)
- **Ne işe yarar:** İsimlendirilmiş dosyaların veya diff'in yapılandırılmış, dereceli incelemesi
- **3 Adımlı Döngü:** 1) Read the diff only. 2) Report findings with file:line, severity and the fix. 3) The verdict stays FAIL while a BLOCKING finding is open.
- **İlk Komut:** `review-init --title ... --target ...`
- **Stop Kuralı:** the verdict is FAIL while any BLOCKING finding is open

#### `as-knowledge-capture` — ✓ PASS (exit 0, 308 ms)
- **Ne işe yarar:** Yeniden kullanılabilir proje bilgisini kaynaklı soru-cevap olarak saklama
- **3 Adımlı Döngü:** 1) Write the question as the future user will phrase it. 2) Answer in ≤5 sentences, sourced or explicitly marked assumed. 3) Verify findability: kb-search must hit on the obvious keywords.
- **İlk Komut:** `kb-add --question ... --answer ... --source-url ...`
- **Stop Kuralı:** entries are sourced or explicitly marked assumed — never present an assumption as fact

#### `as-data-analysis` — ✓ PASS (exit 0, 315 ms)
- **Ne işe yarar:** Kullanıcının verdiği veri dosyasını (CSV, TSV, JSON, log) izlenebilir sayılarla analiz
- **3 Adımlı Döngü:** 1) Register the dataset (hash + question). 2) Log every number as a finding with the command or formula that produced it. 3) Answer only with logged findings; declare gaps instead of guessing.
- **İlk Komut:** `data-register --path FILE --question ...`
- **Stop Kuralı:** never present a number that is not a logged finding — compute it or declare a gap

#### `as-devil-advocate` — ✓ PASS (exit 0, 355 ms)
- **Ne işe yarar:** Bir planı, kararı veya spesifikasyonu taahhüt öncesi stres testine sokma — advers ikinci görüş
- **3 Adımlı Döngü:** 1) Steelman the plan honestly. 2) Attack the 2-3 load-bearing assumptions, each with severity and what would defeat it. 3) The verdict is mechanical: BLOCK while a FATAL stands, GUARDS while a SERIOUS stands.
- **İlk Komut:** `devil-plan --archetype build|launch|migrate|hire|buy|process|idea|strategy|pricing|pitch|research-claim, then devil-open --claim "..." --steelman "..."`
- **Stop Kuralı:** the verdict is BLOCK while any FATAL challenge is unanswered — answer it or change the plan

#### `as-question-contract` — ✓ PASS (exit 0, 300 ms)
- **Ne işe yarar:** Sorunun gerçekte ne olduğunu sabitleme — hangi karara girdi verecek, kim okuyacak, bütçe ne — araştırma/analiz/yapım öncesi
- **3 Adımlı Döngü:** 1) Restate the ask as the question, the decision it informs and who consumes the answer. 2) Scan for vague terms; ask the ONE question that would most change the answer, if any. 3) Proceed with qc-assume'd stated assumptions when nobody can answer; never silently guess scope.
- **İlk Komut:** `qc-pin --question "..." --decision "what this answer will inform"`
- **Stop Kuralı:** never answer a question whose decision and consumer are unpinned; proceed with qc-assume'd assumptions when the user cannot answer

#### `as-decision-journal` — ✓ PASS (exit 0, 321 ms)
- **Ne işe yarar:** Kararları çürütülebilir tahmin ve güven düzeyiyle kaydetme, gerçeğe göre sonuçlandırma, kalibrasyon raporu okuma
- **3 Adımlı Döngü:** 1) Log the decision, its falsifiable prediction, your confidence (0-100) and a review date. 2) On the review date, resolve it HIT/MISS/PARTIAL with the lesson. 3) Read journal-report: confidence minus hit rate over 15 points means you are overconfident — spread your confidences.
- **İlk Komut:** `journal-log --decision ... --prediction ... --confidence N --review-by YYYY-MM-DD`
- **Stop Kuralı:** resolve on evidence, not on hope; an overdue OPEN entry is a debt to reality

#### `as-get-more-perspective` — ✓ PASS (exit 0, 351 ms)
- **Ne işe yarar:** Bir karar, strateji veya ikilem üzerine bağımsız uzman bakış açılarından panel
- **3 Adımlı Döngü:** 1) Convene the panel (--preset board|strategy|idea|temporal|hats or custom --roles/--lens). 2) Table evidence before skeptic/finance speak. 3) Independent voices + cross-exam + optional Delphi R2 (panel-revise) + blindspot audit (panel-blindspot). 4) panel-synth decides mechanically without manufacturing agreement.
- **İlk Komut:** `panel-open --question "..." --context "..." --preset board|strategy|idea|temporal|hats`
- **Stop Kuralı:** the synthesis is forbidden from manufacturing agreement — a split verdict is a valid answer, not a failed panel

#### `as-skill-evolve` — ✓ PASS (exit 0, 369 ms)
- **Ne işe yarar:** Orijinal SKILL.md dosyasına dokunmadan skilli gelen talebe göre evrimleştirme ve kapılı overlay belleği yönetme
- **3 Adımlı Döngü:** 1) Pin canonical SKILL.md SHA-256 and emit a request-scoped evolved brief via evolve-adapt (never weaken base stop rules). 2) Execute the routed skill from that evolved brief. 3) Optionally log repeatable failure fixes via evolve-reflect and promote only after evolve-probe passes 0-regression + strict held-out gain inside the 5-slot cap.
- **İlk Komut:** `evolve-adapt --skill <name> --prompt "..." --domain ... --stakes medium`
- **Stop Kuralı:** canonical SKILL.md is strictly immutable; never weaken base stop rules or promote ties/regressions or exceed 5 active slots

#### `as-grill-improve` — ✓ PASS (exit 0, 322 ms)
- **Ne işe yarar:** Ham bir fikri, konuyu veya stratejiyi Sokratik sorgulama, varsayım haritası, Double Crux ve diyalektik sentezle v2+'ya yükseltme
- **3 Adımlı Döngü:** 1) Open with thesis + Rumelt kernel (grill-open) and map HIGH-impact/LOW-certainty assumptions (grill-node). 2) Ask the active frontier in rounds (grill-frontier -> grill-answer) until danger-zone branches settle. 3) Pin the Double Crux (grill-crux) and synthesize a hardened v2+ thesis (grill-synthesize).
- **İlk Komut:** `grill-open --kind strategy --thesis "..."`
- **Stop Kuralı:** do not call an idea HARDENED while DANGER_ZONE nodes stay open, Double Crux is unpinned, or a killed core premise lacks a pivot

#### `as-competing-hypotheses` — ✓ PASS (exit 0, 332 ms)
- **Ne işe yarar:** Rakip açıklamaları, nedensel teorileri veya stratejik tezleri CIA ACH çürütme matrisiyle değerlendirme
- **3 Adımlı Döngü:** 1) List >=2 mutually exclusive hypotheses (ach-init) and all evidence with reliability (ach-evidence). 2) Rate every evidence x hypothesis cell (ach-rate), actively hunting for disconfirmations ('-' / '--'). 3) Run ach-sensitivity to spot linchpins and ach-report to rank by least inconsistent evidence.
- **İlk Komut:** `ach-init --question "..." --hypothesis "..." --hypothesis "..."`
- **Stop Kuralı:** rank by least inconsistent evidence, never confirming anecdotes; zero '-'/'--' ratings trigger a confirmation-bias warning

---

## 4. Tüm 22 Uçtan Uca Playbook

| Playbook | Amaç | Zincir (Skill → Gate) |
|---|---|---|
| `decide` | Options on the table, a commitment to make — from vague ask to journaled decision |  |
| `investigate` | A question that needs evidence, not opinion — from topic to cited synthesis |  |
| `build` | Make a thing — from request to delivered, verified work |  |
| `launch` | Put something in front of real users — with the failure story written first |  |
| `debug` | Something is broken — from symptom to fixed, proven, and learned-from |  |
| `forge-idea` | Turn a raw idea, topic or strategy into a hardened, battle-tested v2+ thesis |  |
| `stress-test-strategy` | Pressure-test an existing strategy under uncertainty, rival moves and cognitive biases |  |
| `evolve-and-run` | Execute any complex request with non-destructive runtime skill evolution and gated learning |  |
| `win-pitch` | Karbonat new-business pitch chain — Go/No-Go ROI gate -> deconstructed brief -> sharpened platform idea -> pitch panel -> red-team |  |
| `launch-campaign` | Karbonat integrated campaign chain — brief -> creative & AI/hybrid/shoot production + RÖK gate -> agency panel -> red-team -> journal |  |
| `protect-retainer` | Protect long-term client partnerships & Karbonat's low-turnover Marka Takimi model |  |
| `build-pitch-deck` | Claude Desktop agency pitch deck pipeline — deconstruct brief -> sharpen thesis -> AI hero visuals/storyboards -> slide craft & visual QA -> pitch red-team |  |
| `win-award` | Convert a successful Karbonat campaign into a jury-winning Effie / Felis / Kristal Elma / Brandverse submission with zero disqualification risk |  |
| `architect-brand` | Cenk's Head of Strategy pipeline — Ehrenberg-Bass CEPs & Distinctive Brand Assets mapped into Karbonat's 4-pillar architecture |  |
| `hunt-newbiz` | Proactive outbound CMO chemistry pipeline — win CMOs with category whitespace & verified 189-award proof before an unpaid 6-agency RFP exists |  |
| `defend-cfo-budget` | Win the CFO/CMO brand-budget debate in inflation/downturns using IPA category splits, eSOV math, Going Dark erosion & System1 pre-testing |  |
| `shield-turkey-launch` | Pre-air Turkish legal & cultural shield — 1 Aug 2026 Reklam Kurulu fine bands + social media 'Linç' backlash check + RÖK Madde 23/A |  |
| `reprice-ai-retainer` | Solve the AI Efficiency Paradox & high-inflation fee erosion — AMI 55/25/20 AGI audit, Blair Enns 3-option value ladder & TÜFE/FX MSA guardrails |  |
| `diverge-compare-synthesize` | End-to-end global-leapfrog creative & strategy pipeline: break LLM mode collapse -> debiased Bradley-Terry tournament -> verified A+B->C hybrid synthesis |  |
| `win-ai-search-geo` | Turn Turkey's 74% CMO GEO/AEO demand into a high-margin brand strategy retainer: Share-of-Model™ competitive audit -> Princeton proof-blocks -> earned consensus |  |
| `produce-hero-film` | End-to-end Karbonat hero film & audio production chain: celebrity vampire check -> Turkish copy & sonic pacing -> triple-bid normalization -> PPM sign-off -> AI contract lint |  |
| `defend-account-ops` | Protect Karbonat's 7.3yr independent tenure & low-turnover Marka Takımı: COO HHI/burnout check -> QBR CMO transition shield -> procurement Give-Get room |  |

---

## 5. Mimari İlkeler ve Güvenlik Sınırları

- **%100 Çevrimdışı & Sıfır Vendor Kilidi:** Dış API anahtarı, bulut veritabanı veya satıcı bağımlılığı yoktur; `workbench.py selfcheck` bunu otomatik doğrular.
- **Claude Desktop Uyumlu:** `bin/`, `hooks/`, `.mcp.json` içermez; tüm 42 skill açıklama bütçesi `< 8.000` karakter sınırı altındadır.
- **Doğrulanabilir Çıktı:** Tüm skorlama, HHI, Triple-Bid, sonic tempo, Türkçe klişe oranı ve ceza bantları deterministik Python hesaplarıyla üretilir.
- **Orijinal Skill Koruması:** `as-skill-evolve` orijinal `SKILL.md` dosyalarını değiştirmez; yalnızca kapılı overlay belleğini günceller.

---

*from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*
