# Insight methods

## What a human truth is (and is not)
A human truth is a statement about **people's motivation or fear in a situation**, true beyond this brand,
that the category currently ignores. It is written in the audience's voice.

| Not a truth | Why | Truth |
|---|---|---|
| "Kullanıcılar hızlı teklif istiyor." | Obvious, a feature wish | "Kasko alırken asıl korktuğum fiyat değil, sonradan bir sürprizle karşılaşmak." |
| "Mobil deneyim kötü." | An observation about the product | "Telefonda karar verdiğimde, bir şeyin eksik olduğunu bilmek beni durduruyor." |
| "Müşteriler güven istiyor." | True of every category on earth | "Bir şirkete güvenmem için önce bana bir şey vermesi gerek, istemesi değil." |
| "Gen Z kişiselleştirme bekliyor." | Demographic cliché, no situation | "İlk kez tek başıma bir şey satın alırken, aptal görünmekten saklanacak bir yer arıyorum." |

Tests (score 0–2 each; ≥ 5 to proceed, recorded in `opportunities.json.truthScores`):
- **Undeniable**: 2 = at least two independent evidence ids, one behavioural (audit finding, journey metric, coded reviews). 1 = one source or attitudinal only. 0 = none.
- **Unignorable**: 2 = names a tension the client lives with (a stakeholder would wince or nod). 1 = true but comfortable. 0 = platitude.
- **Unforgettable**: 2 = acting on it changes the structure of the experience. 1 = changes copy or tone. 0 = changes nothing.

## Affinity mapping (from evidence to themes)
1. Export every candidate fact as a card: `claim | id | stance | strength`. Sources: Key evidence (MARKET.md), sentiment-by-stage
   (REPUTATION.md), audit hand-off list, journey emotions, DF findings.
2. Cluster silently by "what is going on for the person", not by source or page. 6–10 clusters.
3. Name each cluster with a sentence, not a noun ("İnsanlar fiyatı değil, belirsizliği cezalandırıyor", not "Fiyat").
4. For each: consensus (≥ 2 independent sources), tension (sources disagree and why), gap (nobody measured).
5. Write `evidence-matrix.csv`: `theme, claim, source_id, stance (supports|contradicts|nuances), strength (H|M|L), note`.

## Tension mapping
Lay out **what people need** (from VoC and audit) against **what the category does** (MARKET.md conventions).
The truth usually sits where the category convention creates the fear or friction. Example:
| Need | Category convention | Tension |
|---|---|---|
| Know the final price early | Ask for all data before showing a price | "I give everything and still don't trust the number" |

## From truth to opportunities
- Write "How might we…" questions that are **narrow enough to sketch and wide enough to have several answers**.
  - Too wide: "HMW improve the experience?" Too narrow: "HMW add a price badge?" Right: "HMW show a price people believe before we ask for personal data?"
- Each opportunity links ≥ 2 finding or evidence ids, names the lens it moves, an expected impact on the north star (H/M/L) and the assumption that must hold.
- 3–5 opportunities, MECE. If two share most of their evidence, merge them.

## Opportunity scoring
| Factor | 1 | 2 | 3 |
|---|---|---|---|
| Impact on north star | Indirect | Input metric | Directly moves the north star |
| Evidence strength | Low | Medium | High, behavioural |
| Ownability | Table stakes | Few competitors do it | No one does it well (MARKET.md white space) |
| Feasibility | Needs new platform | Needs integration | Front-end and content only |
Sum 4–12. Rank; the top 2–3 drive concept routes. Record the ranking in TRUTH.md.

## North star and inputs
- The north star is the brief's KPI unless the evidence shows it measures the wrong thing; if you change it, say why.
- 2–3 input metrics the team can move weekly (e.g. "fiyat görülmeden önce istenen alan sayısı ↓").
- Every metric has a definition and a data source, or "source to be agreed" with an owner.

## Design principles
3–5, each a decision rule a designer can apply without asking: "Fiyat ilk ekranda, son ekranda aynı."
Bad: "Kullanıcı odaklı ol." Principles become constraints in concept-studio and content-strategy.
