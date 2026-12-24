---
name: as-stakeholder-media-architect
description: Use for B2B2C matrix, COM-B barrier, retail media, media plan audit, çok paydaşlı, usta bayi, perakende medya, medya planı denetle; from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
license: Apache-2.0
compatibility: claude-desktop, cowork, claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.8.0"
---

# B2B2C Stakeholder Matrix & Cross-Media Attention Referee

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory.*

Solves Karbonat's multi-stakeholder B2B2C invisible-product challenge (Egepen Deceuninck, Kuzeyboru, Payten: homeowner + installer/*usta* + architect + contractor + dealer/*bayi*) and independently audits media-agency plans across TV, CTV, digital, radio, and Turkey's **6B+ TL Retail Media** market.

## Procedure

1. **Validate the B2B2C Decision Chain & COM-B Barrier** via `$WB b2b2c-matrix-check --brand "..." --brand-promise "..." --behavior-barrier capability|opportunity|motivation --proposed-tactic awareness-film-only|integrated-channel-enablement|price-trial-incentive --stakeholder "Role|ProofPoint|Channel"` (`>= 3` stakeholders). Blocks awareness-only films when the real bottleneck is an `opportunity` barrier (`B2B2C_STAKEHOLDER_MATRIX.md`).
2. **Audit external media-agency plans** via `$WB media-attention-referee --channel-reach "tv:65" --channel-reach "digital:55" --claimed-total-reach-pct N --performance-share-pct N --avg-frequency N --retail-media-dba-match-score 1..10`. Catches naive `> 100%` reach addition errors, narrow-cohort frequency waste, WARC performance-plateau drift, and retail-media DBA disconnects.

## References & Templates
- Read [references/b2b2c-and-media-referee.md](references/b2b2c-and-media-referee.md) for Karbonat's B2B2C chain, COM-B barrier matching, WARC Multiplier Effect (2025), and Sainsbury reach deduplication.
- Use [templates/b2b2c-stakeholder-matrix.md](templates/b2b2c-stakeholder-matrix.md) for workshop briefs.

## Stop Rules
- Never approve a B2B2C campaign missing the installer/dealer link or a media plan claiming `> 100%` undeduplicated reach.
