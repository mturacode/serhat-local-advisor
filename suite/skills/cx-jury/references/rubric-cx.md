# CX rubric (transactional sites)

For sites whose job is a task: get a quote, open an account, file a claim, change a tariff, buy.
Craft still matters, but the visitor came to finish something. Scale 1 to 10, start every
criterion at 6, and let the evidence earn each point above it. This rubric is ours and is
**uncalibrated** against any external jury (see `calibration.md`); its numbers compare runs
and competitors under one protocol, they do not predict an award.

Weighted overall = 0.30 Task + 0.20 Clarity + 0.15 Trust + 0.15 Accessibility + 0.10 Performance + 0.10 Content.

## Evidence map

| Criterion | Pack evidence |
|---|---|
| Task success | `journeys/journey.json` (steps, fields, required, unlabeledFields, errors, competingCtaSteps, refused), `journeys/<viewport>/NN-*.png` |
| Clarity & orientation | `d-01-hero`, `m-01-hero`, nav frames, `report.json#desktop.h1`, `competingCtaSteps`, crawl `summary.json` |
| Trust & reassurance | hero and journey frames (price transparency, licence/regulator line, contact, reviews, security cues), audit (HTTPS, legal pages, 404) |
| Accessibility | `report.json#a11y`, `#keyboard`, `k-*`, `r-*`, `#reduced`, `unlabeledFields`, `smallTargets` |
| Performance | `report.json#mobile.vitals` (throttled), `#mobile.loaderMs`, `#mobile.scrollFps`, audit heaviest page |
| Content & microcopy | hero, form and error frames; audit placeholder and AI-copy lines |

Without `journeys/`, Task success is capped at 6 and the card says "no journey walked".

## Anchors

**Task success (30%)**
- 4: the main task cannot be started from the home page, or a step errors (`errors > 0`).
- 6: the task can be done but needs hunting: the entry CTA competes with 3+ others, or a step asks for data the visitor will not have at hand.
- 7: a visible entry on `m-01`, steps ≤ the category norm (quote flows: ≤ 4 screens before a price), no unlabeled fields.
- 8: all of 7, plus progressive disclosure (only what is needed now), inline validation shown in frames, a save or resume cue, and the price or answer visible before personal data is asked.
- 9: the task feels shorter than the visitor expected; a competitor benchmark shows fewer steps and fields for the same outcome.

**Clarity & orientation (20%)**
- 6: the hero says what the company is, not what the visitor can do here.
- 7: in `d-01` and `m-01` a stranger can name the offer and the next action within 3 seconds; one primary CTA per screen.
- 8: navigation labels in the visitor's words (from content inventory or search terms), location always visible, no dead ends on the crawl (404 helps back).

**Trust & reassurance (15%)**
- 6: generic badges, stock photography of smiling families, no price cue.
- 7: concrete reassurance at the point of doubt: claim time, cancellation terms, regulator or licence line (SEDDK, BDDK, TSRSB), real contact routes.
- 8: proof is specific and dated (real numbers, named reviews or ratings with a source), and legal text is legible where the decision happens, not buried.

**Accessibility (15%)** — same floor as the craft developer area: 0 serious or critical axe violations, a skip link first, every focus stop visible, nothing still moving under reduced motion, every field labelled, tap targets ≥ 24 px. Each miss costs a point or more from 8.

**Performance (10%)** — throttled mobile LCP < 2.5 s, CLS < 0.05, no blocking loader, page under 3 MB. A transactional site does not get the "theatre" allowance a portfolio gets.

**Content & microcopy (10%)**
- 6: brochure copy; error messages say "Hatalı giriş".
- 7: plain language, numbers and dates in the locale (₺1.250,00; 3 Aralık 2026), errors say what to do next.
- 8: one voice from hero to error state, terms explained where they are used (muafiyet, teminat), no placeholder or machine-translated lines.

## Findings worth more than their weight
Flag these at the top of the fix list regardless of score gained: a dark pattern (pre-ticked
consent, hidden cancellation), a consent banner without a reject option of equal weight (KVKK and
GDPR expectation), a payment or identity step without a visible security and data-use line.
