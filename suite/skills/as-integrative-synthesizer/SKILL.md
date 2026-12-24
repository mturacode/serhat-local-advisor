---
name: as-integrative-synthesizer
description: Use for synthesize ideas, hidden gem, hybrid concept, fikir sentezle, strateji sentezle. A+B->C anti-compromise gate; from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
license: Apache-2.0
compatibility: claude-desktop, cowork, claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.6.0"
---

# Integrative Concept & Strategy Synthesizer (A + B → Verified Hybrid C)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory.*

Synthesize **Parent A + Parent B into a breakaway Hybrid Concept C** without degenerating into a watered-down compromise — implementing **Roger Martin & Jennifer Riel's 3 Integrative Pathways** (*Hidden Gem*, *Double Down*, *Decomposition*) plus a mechanical **Anti-Compromise Circuit Breaker** (`syn-verify`).

## Procedure

1. **Pin Parent A, Parent B & the Either/Or Tension** via `$WB syn-open --parent-a "..." --parent-b "..." --core-tension "..."` (ideally using the Pareto-diverse parents nominated by `as-strategy-concept-comparator`).
2. **Draft candidate hybrids** along one or more pathways via `$WB syn-draft --pathway hidden-gem|double-down|decomposition --title "..." --gem-from-a "..." --gem-from-b "..." --unifying-mechanism "..." --porter-tradeoff "..."`. Every hybrid must declare an explicit Porter trade-off (`>= 4` words).
3. **Run the Anti-Compromise Circuit Breaker** via `$WB syn-verify --hybrid-id HC1 --win-rate-vs-a N --win-rate-vs-b N [--rumelt-consistent] [--new-fatal-flaw]`.
   - **Graduation Rule:** Hybrid C graduates (`SYNTHESIS_GRADUATED`) **ONLY** if it achieves strict net win `> 50%` against **BOTH** Parent A and Parent B with Rumelt consistency intact and zero fatal flaws — otherwise returns `COMPROMISE_REJECTED_KEEP_PARENT_A` (exit 2).
4. **Emit the lineage report** via `$WB syn-report` (`INTEGRATIVE_SYNTHESIS.md`).

## References & Templates
- Read [references/integrative-synthesis-protocol.md](references/integrative-synthesis-protocol.md) for Martin & Riel's 3 synthesis pathways and the Anti-Compromise Circuit Breaker.
- Use [templates/integrative-synthesis.md](templates/integrative-synthesis.md) for executive synthesis reviews.

## Stop Rules
- Never ship a "split-the-difference" hybrid that loses to either Parent A or Parent B; keep Parent A intact if no hybrid graduates.
