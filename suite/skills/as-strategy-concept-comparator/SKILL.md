---
name: as-strategy-concept-comparator
description: Use for compare concepts, Bradley-Terry, Pugh matrix, WWHTBT, fikir/strateji karşılaştır. Position-swapped ranking; from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
license: Apache-2.0
compatibility: claude-desktop, cowork, claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.6.0"
---

# Strategy & Concept Comparator (Position-Swapped Bradley-Terry · Pugh · WWHTBT)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory.*

Compare **3–6 competing strategies, campaign concepts, or global-vs-local agency approaches** side-by-side without Likert compression, verbosity bias, or position bias — using **Zheng et al. (NeurIPS 2023) Position-Swapping**, pure offline **Bradley-Terry MLE**, **Pugh Matrix (`+ / 0 / -` vs. Datum)**, **Wardley Evolution**, and **Roger Martin's WWHTBT**.

## Procedure

1. **Open the tournament** with `$WB cmp-open --question "..." --datum-id C1`.
2. **Add normalized candidates** via `$WB cmp-add --name "..." --summary "..." --tradeoff "..." --wardley-stage genesis|custom|product|commodity --wwhtbt "..." --cheapest-test "..."`. Keep summaries comparable in word count to prevent verbosity bias.
3. **Record position-swapped pairwise matches** via `$WB cmp-match --candidate-a C1 --candidate-b C2 --criterion originality|strategic-advantage|cultural-consonance|feasibility --order-ab-winner A|B|TIE --order-ba-winner A|B|TIE`. Order flips neutralize to `0.5–0.5` and increment Position-Flip Rate.
4. **Compute Bradley-Terry MLE, Pugh Matrix & Pareto-Diverse Parents** via `$WB cmp-rank` (`CONCEPT_COMPARISON.md`) — automatically nominating **Parent A** (BT #1) and **Parent B** (strongest on A's weakest axis) for `as-integrative-synthesizer`.

## References & Templates
- Read [references/debiased-comparison-protocol.md](references/debiased-comparison-protocol.md) for Bradley-Terry MLE, position-flip diagnostics, Pugh Matrix hybridization triggers, and WWHTBT falsifiability.
- Use [templates/concept-comparison.md](templates/concept-comparison.md) for client comparison scorecards.

## Stop Rules
- Never declare a winner from raw 1–10 Likert scores without position-swapped pairwise verification.
- If Position-Flip Rate exceeds `25%`, sharpen candidate contrast before advancing to synthesis.
