---
name: as-design-asset-studio
description: Use for infographic, poster, social graphic, theme palette, infografik, afiş. HTML/CSS/SVG 21x21 assets & 11 themes; from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
license: Apache-2.0
compatibility: claude-desktop, cowork, claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.3.0"
---

# Design Asset Studio (Social, Posters, 21×21 Infographics & Themes)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory.*

Adapted for **Claude Desktop Artifacts** and Karbonat's social, digital, and brand design craft (synthesizing MIT/Apache-2.0 systems from `design-asset-studio`, `baoyu-infographic` 21×21 layout/style taxonomy, and `theme-factory`'s 10 curated palettes + Karbonat's `klein-swiss-editorial` anti-AI-slop system).

## Workflow

1. **Select a curated theme palette (`asset-theme`).**
   ```bash
   $WB asset-theme --list
   $WB asset-theme --theme klein-swiss-editorial
   ```
   Emits exact hex tokens, font pairings, and ready-to-paste `:root` CSS variables across 11 curated palettes (`klein-swiss-editorial`, `modern-minimalist`, `midnight-galaxy`, `sunset-boulevard`, `golden-hour`, `botanical-garden`, `desert-rose`, `forest-canopy`, `ocean-depths`, `arctic-frost`, `tech-innovation`).

2. **Plan the exact pixel canvas & 21×21 infographic pair (`asset-plan`).**
   ```bash
   $WB asset-plan --title "Q3 Category Attention Map" --asset-type infographic \
     --format instagram-4x5 --theme klein-swiss-editorial \
     --layout bento-grid --style bold-graphic
   ```
   Locks platform dimensions (`instagram-4x5` 1080×1350, `story-9x16` 1080×1920, `linkedin-16x9` 1920×1080, `square-1x1` 1080×1080, `poster-a3` 1754×2480, `infographic-tall` 1200×2400).

3. **Author self-contained HTML/CSS or SVG.**
   Build at exact pixel dimensions with inlined CSS/SVG so the asset renders identically inside Claude Desktop Artifacts and exports cleanly with zero external CDN failures. See `references/profiles-social-poster.md` and `references/infographic-21x21-matrix.md`.

4. **Audit before delivery (`asset-check`).**
   ```bash
   $WB asset-check --file poster.html
   ```
   Blocks leftover placeholders and missing SVG `viewBox`; warns on fragile external CDN links.

## Stop rules

- Never ship HTML/SVG assets with leftover placeholders or broken CDN dependencies.
- Never distort aspect ratios or squash brand logos; use explicit canvas dimensions and `viewBox`.
- Reject generic "AI-slop" rounded-card clutter and blue-purple neon gradients unless the client brand genuinely owns them.

## Commands

| Command | Purpose |
|---|---|
| `asset-theme` | List or emit hex palette, font pairing & CSS `:root` variables for 11 curated themes |
| `asset-plan` | Lock exact pixel dimensions, theme, and 21×21 infographic `layout × style` combination |
| `asset-check` | Audit HTML/CSS/SVG file for placeholders, inline portability & SVG `viewBox` |

## References

- `references/profiles-social-poster.md` — Authoring profiles for social carousels, posters, infographics, packshot cards, and documents.
- `references/infographic-21x21-matrix.md` — All 21 layouts × 21 visual styles and content-to-layout matching rules.
- `references/theme-palettes.md` — Exact hex palettes and font pairings for all 11 curated themes.
- `templates/asset-brief.md` — Visual asset brief skeleton.
- `examples/social-infographic.md` — Real CLI run planning and auditing an infographic asset.
