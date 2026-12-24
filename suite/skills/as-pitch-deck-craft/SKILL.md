---
name: as-pitch-deck-craft
description: Use for pitch deck, slide deck, pptx, visual QA, sunum hazırla, konkür sunumu, slayt. Anti-AI-slop deck blueprint, word guard & visual QA; from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
license: Apache-2.0
compatibility: claude-desktop, cowork, claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.2.0"
---

# Pitch Deck & Client Document Craft (Claude Desktop Edition)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory.*

An Agency President & Creative Director wins or loses in the deck room. Built specifically for **Claude Desktop / Cowork** (where decks, HTML slide prototypes, `.pptx`, `.docx`, and `.pdf` proposals are built and visually inspected directly), this skill enforces agency-grade narrative pacing, **anti-wall-of-text density (<=65 words per pitch slide)**, **aspect-ratio preservation**, **leftover placeholder scanning**, and a **ruthless Visual QA bug-hunt loop** — never declare a deck done on the first render.

## Workflow

1. **Pin audience, format, palette & slide budget (`deck-init`).**
   ```bash
   $WB deck-init --title "Karbonat x AutoBrand 2027 Pitch" --audience creative-pitch \
     --format pptx --target-slides 16 \
     --palette "Obsidian #111111, Warm Ivory #F7F4EE, Karbonat Amber #E89B2D" \
     --typography "Geometric Sans display + clean body sans"
   ```

2. **Blueprint every slide with an assertion headline (`deck-slide`).**
   Headlines state the point ("Category ads all look identical — here is the open space"), never generic labels ("Market Overview"). Pitch/CMO/board slides above 65 words automatically trigger `WALL_OF_TEXT_WARNING`:
   ```bash
   $WB deck-slide --number 3 --role tension \
     --headline "EV buyers fear charging anxiety less than looking foolish at the dealership" \
     --key-visual "Split comparison: 4 competitor spec-heavy ads vs. real human moment" \
     --word-count 42
   ```

3. **Render slides & run the Visual QA bug-hunt loop (`deck-qa`).**
   **Assume there are problems.** Convert slides to images (or inspect rendered Artifacts/PDF pages) and hunt explicitly for: `overlap`, `overflow`, `contrast`, `aspect-ratio` (never stretch images — preserve natural aspect ratio!), `placeholder`, `margins` (>=0.5" slide edges, >=0.3" gaps), `alignment`, and `style-consistency`:
   ```bash
   $WB deck-qa --slide-number 3 --check overlap --status FAIL \
     --finding "Two-line title collides with accent divider rule at y=1.3in"
   # Fix, re-render, and re-verify!
   $WB deck-qa --slide-number 3 --check overlap --status PASS
   ```

4. **Gate client delivery (`deck-check`).**
   Scans optional exported deck text for leftover placeholders (`xxxx`, `lorem ipsum`, `TBD`, `TODO`, `{{...}}`), confirms zero open QA `FAIL` entries, and renders `DECK_QA.md` (`READY_FOR_CLIENT` / `NEEDS_VISUAL_QA` / `BLOCKED_DEFECTS`).

## Stop rules

- Never declare a deck ready without at least one full render → inspect → fix → re-verify pass (`NEEDS_VISUAL_QA`).
- Never ship a slide with stretched aspect ratios, `<0.5"` margins, low-contrast text, or leftover placeholder copy (`BLOCKED_DEFECTS`, exit 2).
- Never drop a 200-word essay onto a pitch slide — split the thought or move detail into speaker notes / appendix.

## Commands

| Command | Purpose |
|---|---|
| `deck-init` | Pin pitch deck audience, format (`pptx|pdf|docx|html-slides`), palette, typography & slide count |
| `deck-slide` | Plan assertion-led slides with automatic >65-word wall-of-text & placeholder guard |
| `deck-qa` | Log per-slide visual QA bug-hunt findings (`PASS`/`FAIL`) across 8 visual checks |
| `deck-check` | Mechanical client-readiness gate + placeholder scan → `DECK_QA.md` |

## References

- `references/deck-visual-qa.md` — Pitch narrative arc, image aspect-ratio math, typography/spacing discipline, and `.pptx`/`.docx`/`.pdf` QA checklist.
- `references/brand-creative-decks.md` — Anti-AI-slop brand & creative pitch deck direction (no default cards, asymmetric grids, Klein Blue Swiss editorial system).
- `templates/deck-qa.md` — Deck blueprint & QA report skeleton matching `DECK_QA.md`.
- `examples/pitch-deck-qa.md` — Real CLI run catching and fixing a visual overlap before `READY_FOR_CLIENT`.
