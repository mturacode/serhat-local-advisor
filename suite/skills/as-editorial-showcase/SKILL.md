---
name: as-editorial-showcase
description: Use for editorial report, photo magazine, brand book, campaign microsite, dergi raporu, vaka kitabı, mikrosite. Magazine spreads & HTML prototypes; from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
license: Apache-2.0
compatibility: claude-desktop, cowork, claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.3.0"
---

# Editorial Magazine & Campaign Microsite Showcase

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory.*

Builds two agency-grade visual deliverables directly as zero-dependency, single-file HTML prototypes ready for **Claude Desktop Artifacts** or client browser previews (adapted from `photo-magazine`, `landing-page-scaffold`, and `design-system-builder`, MIT License):
1. **Magazine-Quality Editorial Spreads (`magazine-spread`)**: landscape brand books, campaign case studies, annual agency recaps, and executive research magazines with question-driven storytelling, bold typography, and big-number bands.
2. **Self-Contained Campaign Microsites (`campaign-microsite`)**: 5-section interactive HTML prototypes (`Hero → Social Proof → Features/Story → Offer/Mechanism → CTA`) with inlined CSS and zero external dependencies.

## Workflow

1. **Scaffold the single-file HTML showcase (`editorial-scaffold`).**
   ```bash
   $WB editorial-scaffold --mode campaign-microsite \
     --brand "Karbonat x EuroLeague" \
     --title "Every Year Matters" \
     --tagline "Celebrating 25 years of European basketball legends across 100+ countries." \
     --theme klein-swiss-editorial --cta "Watch the Anthem Film" \
     --output euroleague-showcase.html
   ```
   Use `--mode magazine-spread` for landscape case-study reports and brand books.

2. **Customize narrative, photography & brand tokens.**
   Replace default narrative blocks with real campaign KPIs, photography slots, or extracted client design tokens (see `references/editorial-magazine-system.md` and `references/microsite-and-design-tokens.md`).

3. **Validate portability & craft (`editorial-check`).**
   ```bash
   $WB editorial-check --file euroleague-showcase.html
   ```
   Mechanically verifies responsive viewport meta, inlined CSS, clear `<h1>` hierarchy, and zero leftover placeholders (`PASS` / `FAIL`).

## Stop rules

- Never present an HTML prototype that fails `editorial-check` or relies on external CDN libraries to render.
- Keep editorial spreads free of generic rounded-card clutter — use strong grid lines, typographic scale contrast, and generous whitespace.

## Commands

| Command | Purpose |
|---|---|
| `editorial-scaffold` | Generate a zero-dependency single-file HTML `magazine-spread` or `campaign-microsite` |
| `editorial-check` | Validate viewport meta, inlined CSS, `<h1>` hierarchy & zero placeholders |

## References

- `references/editorial-magazine-system.md` — Question-driven narrative spreads, big-number telemetry bands & landscape art direction.
- `references/microsite-and-design-tokens.md` — 5-section campaign microsite craft & extracting design tokens from client brand screenshots.
- `templates/editorial-brief.md` — Editorial / microsite planning brief.
- `examples/campaign-microsite.md` — Real CLI run generating and validating a campaign microsite.
