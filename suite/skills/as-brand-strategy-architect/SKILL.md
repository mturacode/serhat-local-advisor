---
name: as-brand-strategy-architect
description: Use for brand architecture, positioning, CEP, DBA, Ehrenberg-Bass, marka stratejisi, marka mimarisi. Maps CEPs, DBAs & 4 pillars; from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
license: Apache-2.0
compatibility: claude-desktop, cowork, claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.4.0"
---

# Brand Strategy Architect (Head of Strategy Desk — Ehrenberg-Bass × Karbonat)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory.*

Built specifically for **Dr. Serhat Akkılıç's Head of Strategy seat** and Karbonat's Pillar #1 (*Marka Stratejisi ve Konumlandırma*). Translates **Ehrenberg-Bass Marketing Science** — Category Entry Points (CEPs) and Jenni Romaniuk's Distinctive Brand Assets (Fame × Uniqueness) — into boardroom-ready Turkish brand architecture across Karbonat's 4 real service pillars.

## Procedure

1. **Open the brand strategy** with `$WB strat-open --brand "..." --category "..." --business-ambition "..." --current-perception "..." --desired-territory "..."`.
2. **Map Category Entry Points (Mental Availability)** via `$WB strat-cep --situation "..." --cue-type when|where|why|with-whom --category-size HIGH|MED|LOW --brand-link-pct N --rival-owner "..." --priority-tier CORE|GROWTH|DEFEND` (`>= 3` CEPs, including at least one `GROWTH` whitespace buying situation).
3. **Audit Distinctive Brand Assets (Fame × Uniqueness Grid)** via `$WB strat-dba --asset "..." --asset-type color|sonic|character|tagline|shape|pack|typography --fame-pct N --uniqueness-pct N --proposed-action keep|invest|retire` (`>= 2` DBAs). Retiring a `USE_OR_LOSE` asset (`fame >= 50` and `uniqueness >= 50`) automatically triggers a **`PREMATURE_REBRAND_TRAP`** blocker.
4. **Cascade into Karbonat's 4 Pillars** via `$WB strat-architecture --pillar-strategy "..." --pillar-imc "..." --pillar-film "..." --pillar-social-ai "..." --cultural-tension "..." --positioning-statement "..."`.
5. **Run the mechanical strategy gate** with `$WB strat-check` to detect hollow clichés, validate CEP/DBA coverage, and render `BRAND_ARCHITECTURE.md`.
6. **Persist institutional memory in Local Brand Brain** (Hebbian associative memory — Chen et al., 2015 *JMR*) via `$WB brand-init --brand "..." --category "..." --voice-tone "..." --dba "..." --ban-cliche "..."`, `$WB brand-load --brand "..."`, and `$WB brand-log-win --brand "..." --campaign "..." --outcome WIN|LOSS|MIXED --lesson "..."`.
7. **Map Category Visual & Cultural Semiotic Codes** via `$WB strat-semiotics-codes --category "..." --residual "..." --dominant "..." --emergent "..."` (`SEMIOTIC_CODES.md`).

## References & Templates
- Read [references/ehrenberg-bass-strategy.md](references/ehrenberg-bass-strategy.md) for CEP prioritization, Jenni Romaniuk's DBA Grid, and Karbonat's 4-pillar translation rules.
- Use [templates/brand-architecture.md](templates/brand-architecture.md) for client strategy workshops.

## Stop Rules
- Never cascade a positioning deck into creative briefs if `strat-check` fails (`STRATEGY_NEEDS_SHARPENING`, exit 2).
- Never retire a `USE_OR_LOSE` asset merely because the internal team is bored with it.
