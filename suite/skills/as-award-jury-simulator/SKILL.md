---
name: as-award-jury-simulator
description: Use for Effie, Felis, Kristal Elma, Brandverse, award case, ödül başvurusu, vaka filmi. Scores official rubrics, catches Effie blind leaks & case-film DQs; from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
license: Apache-2.0
compatibility: claude-desktop, cowork, claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.4.0"
---

# Award Jury Simulator (Effie Türkiye · Felis · Kristal Elma · Brandverse)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory.*

Convert commercially strong Karbonat campaigns into **jury-winning Effie, Felis, Kristal Elma, and Brandverse submissions** — engineered to grow Karbonat's 189-award Ödül Müzesi (38 Felis, 24 Kristal Elma, 10 Brandverse, 2 Effie) with zero avoidable disqualifications.

## Procedure

1. **Open the award entry** with `$WB award-open --campaign "..." --brand "..." --program effie|felis|kristal-elma|brandverse --category "..." --air-dates "YYYY-MM..YYYY-MM"`.
2. **Log verifiable baseline-to-result evidence** via `$WB award-evidence --metric "..." --baseline "..." --result "..." --source "..." --confounder "..." --isolation-method "..."`. Never submit vanity-only impressions without commercial, behavioral, or brand-lift proof.
3. **Simulate the official jury rubric** with `$WB award-score`:
   - `effie`: `--challenge N --insight N --execution N --results N` (exact 23.3% / 23.3% / 23.3% / 30.0% weights; Bronze 50 / Silver 60 / Gold 70).
   - `kristal-elma`: `--prejury-avg F` (`>= 1.80`) + `--main-score N` (60-base: Bronz 70 / Gümüş 80 / Kristal 90).
   - `felis`: `--strategy N --creativity N --reach N --results N` (4 core axes).
   - `brandverse`: `--positive-vote-pct N` (`>= 60%`) + `--final-score F` (`>= 6.0/10` floor).
4. **Run the disqualification & jury-trap linter** via `$WB award-audit --draft-file draft.md [--has-case-video] [--has-creative-samples] [--word-limit N] [--originality-cleared]`.
   - On `effie`, attaching a case video (`--has-case-video`) or leaking `"Karbonat"` / `karbonat.com` into the written form triggers a hard **FAIL (exit 2)**.
5. **Pack the deliverable** with `$WB award-pack` to emit `AWARD_CASE.md` (either an Effie-compliant blind 4-section blueprint or a 2-minute beat-by-beat Felis/Kristal Elma/Brandverse Case-Film Script).

## References & Templates
- Read [references/award-rubrics-turkey.md](references/award-rubrics-turkey.md) for verified Effie Türkiye, Kristal Elma, Felis, and Brandverse rules and common jury rejection traps.
- Use [templates/award-case.md](templates/award-case.md) when structuring submission drafts and case-film scripts.

## Stop Rules
- Never file an Effie form if `award-audit` returns `DISQUALIFICATION_RISK` (exit 2).
- Never fabricate baselines, research sources, or attribution claims.
