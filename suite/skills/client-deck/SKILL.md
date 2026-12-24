---
name: client-deck
description: Client pitch & review deck craft: storytelling structure, HTML deck template, provenance & QA checks.
---

# Client Deck (stage 09, human gate)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

The presentation that sells the thinking by showing the work: assertion titles, evidence on every slide, the truth on
its own, the recommended route running, and a plan the client can say yes to in the room.

## At a glance
| | |
|---|---|
| Inputs | Everything upstream; key files `04-insight/TRUTH.md`, `05-concepts/CONCEPTS.md` + `screens/`, `06-system/storybook`, `07-content/CONTENT_STRATEGY.md`, `08-plan/PROJECT_PLAN.md`, `00-brief/agency.json` |
| Outputs | `09-deck/deck/index.html` (+ `deck/assets/`), `DECK_NOTES.md`, optional `deck.pdf` |
| Template | `assets/templates/DECK_NOTES.md`; deck shell `assets/deck-template.html` |
| Gate | Human approval after rehearsal |
| Time-box | Storyline 30 minutes; build 60; QA 20 |
| Done when | `references/deck-qa.md` passes on every slide image, `build-deck.mjs --check` exits 0 and `cx.mjs done <slug> deck` passes lint |


## 1. Storyline first (DECK_NOTES.md)
Write the storyline as slide titles that are **assertions**, not topics ("Müşteriler fiyattan değil sürprizden korkuyor",
not "Araştırma bulguları"). The deck sells an idea, not a status report, and our work is the biggest, warmest thing in
it. Use 14–20 slides:
1. Cover: the client, the question we were asked, and the date.
2. What we heard: the brief in the client's words, plus the north-star KPI.
3. What we saw: 3 audit facts, each with a screenshot.
4. What people told us: 2 verbatims and the sentiment-by-journey chart.
5. The market: conventions versus white space.
6. **The truth**: one sentence on one slide.
6b. **The idea** (`data-role="idea"`): the `IDEA-NN` line from `05-concepts/IDEA.md` and its one image, alone; when the
    storyboard names a describable image, its panel runs full bleed. The slide cites the same `IDEA-NN` as the routes
    and the film. No IDEA.md: the slide says so; do not dress the opportunity list up as an idea.
7. The job and the opportunity areas (HMW).
8–10. **The routes**: one slide per route (`data-role="route"`), its signature moment at 60% or more of the slide, the
    line that says how it expresses the idea. A comparison slide (four lenses) may follow; a grid never replaces them.
    A title never says the routes are alike ("aynı"): sell the difference or fix the routes.
11. **Proof**: the recommended route in motion (embed `prototype/index.html` in an iframe or a screen sequence), and the test plan with the kill metric.
    If `05c-storyboard` is done, add the board (`05c-storyboard/exports/storyboard.md`, key frames as text panels) as a second Proof slide, marked TEXT_ONLY when no panel images exist.
12. The system: Storybook screenshots, the token table, and "your team can run this".
13. Content: the mental model gap and the new IA.
14. **The plan**: Now/Next/Later and the gantt.
15. Measurement: the north star and the experiment.
16. Decisions we need today (2–3 bullets).
Speaker notes for each slide go in DECK_NOTES.md: talking points (≤ 3) + evidence ids.

## 2. Build
```bash
node <SKILL_DIR>/scripts/build-deck.mjs --project cx-projects/<slug>
```
This copies `assets/deck-template.html` to `09-deck/deck/index.html`, applies the agency.json deck colors and fonts, and copies
the concept screens to `deck/assets/`. Then write the slides as `<section class="slide">` blocks inside `<main id="deck">`
(examples of each layout are in the template: `cover`, `statement`, `split`, `grid-3`, `quote`, `table`, `embed`, `timeline`).
Keyboard: ←/→, F for fullscreen, N for notes, and `?print` for PDF layout.

Rules: one idea per slide; at most 30 words on statement slides; real screenshots, no stock imagery; every number carries a source
in the footer (`<footer class="src">`); the agency's voice from agency.json; and the client's logo only if it was provided.
Every `<img>` carries `data-source="ours|client|competitor"`. **Work scale:** no client or competitor image is larger than
our largest work image in the deck; competitor imagery goes in at a capped size with its source footer. A slide that is
not a statement, cover or quote leaves at most half its area empty.

## 3. Check and export
- Screenshot every slide at 1920×1080 (`node <SKILL_DIR>/scripts/build-deck.mjs --project … --shoot`). Read each
  image: no overflow, no clipped text, and enough contrast. `--shoot` also measures each slide (`shots/deck-qa.json`):
  empty share from the pixels, image areas by source.
- `node <SKILL_DIR>/scripts/build-deck.mjs --project … --check` must exit 0: idea slide and its `IDEA-NN`, one slide per
  route, the 60% route scale, the work-scale rule and the empty-area rule (`references/deck-qa.md` §Idea and work scale).
- A fresh critic scores the deck shots on the award bar (house-taste); the builder's own deck taste gate is advisory.
  Until the critic scores 3 or more on idea, craft moment and emotional pull, the deck says "çalışan taslak", never
  "show-ready".
- PDF: `--pdf` prints `?print` through Playwright to `09-deck/deck.pdf`.
- PPTX on request: if the host has a pptx skill (Claude's or Codex's office/pptx skill), rebuild from DECK_NOTES.md + screenshots.
- Provenance: every visual in `09-deck/` goes into `<project>/provenance.json` (`scripts/provenance.mjs scan`, `add`,
  `check`); a generated realistic person or place needs a visible label on its slide. See `references/provenance.md`.
- Run `cx.mjs done <slug> deck`. The human approves after the rehearsal.

## Decision rules
- More than 20 slides → move detail to an appendix section after the decisions slide.
- A slide needs two claims → split it.
- The client has a house template → still write DECK_NOTES.md first; rebuild in their format afterwards (pptx skill if available).
- Live embeds might fail in the room → add a screen-sequence fallback slide after each embed.

## Quality bar
- **Good**: the ghost deck test tells the story; every number sourced; real screens; decisions at the end; notes with likely questions.
- **Fails**: topic titles; walls of text; stock imagery; "Teşekkürler" as the last slide; unsourced numbers; no idea slide;
  routes squeezed into one grid; a competitor or client screenshot bigger than our work; half-empty table slides.

## References
- `references/storytelling.md`: SCQA, assertion–evidence, ghost deck test, numbers, closing.
- `references/deck-qa.md`: the checklist to run on every slide image.
- `references/provenance.md`: R16 provenance ledger, agent-draft labels, visible label rule.
