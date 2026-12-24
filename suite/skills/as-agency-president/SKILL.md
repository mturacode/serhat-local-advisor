---
name: as-agency-president
description: Use for agency president, pitch gate, retainer, COO HHI, QBR, AI contract, ajans başkanı, konkür; from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
license: Apache-2.0
compatibility: claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.1.0"
---

# Agency President Desk (Pitch ROI, Retainers & Marka Takımı)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory.*

Independent agencies rarely die from a lack of creative ideas — they bleed from **unpaid spec-work pitches**, **silent retainer over-servicing**, and **burning out dedicated Brand Teams (Marka Takımları)**. Built for the Agency President desk at Karbonat, this skill puts deterministic arithmetic behind pitch Go/No-Go calls, monthly retainer margin, and low-turnover team balance.

## Workflow

1. **Gate every new-business pitch before burning senior hours (`agency-pitch-gate`).**
   ```bash
   $WB agency-pitch-gate --client "AutoBrand TR" --annual-fee 180000 \
     --pitch-cost 15000 --win-prob 35 --invited-agencies 3 \
     --strategic-value 8 --chemistry 8 --team-load MED
   ```
   Computes probability-weighted **Expected Pitch ROI**, flags 5+ agency unpaid spec traps (`NO_GO_SPEC_TRAP`), and issues `GO` (`PASS`), `CONDITIONAL_GO` (`WARN`), or `NO_GO` (`FAIL`, exit 2).

2. **Audit retainer profitability & scope creep (`agency-retainer-health`).**
   ```bash
   $WB agency-retainer-health --client "FMCG Brand A" --monthly-fee 18000 \
     --monthly-hours-budget 160 --actual-hours 215 \
     --scope-creep "Weekly extra TikTok edits outside SOW" \
     --scope-creep "Unplanned dealer convention deck" \
     --team-morale 5 --renewal-months 4
   ```
   Calculates burn ratio (`>115%` triggers `OVER_SERVICING_ALERT`), effective vs. budgeted hourly rate, and turnover/renewal alerts.

3. **Protect Karbonat's Marka Takımı (Brand Team) model (`agency-team-check`).**
   ```bash
   $WB agency-team-check --team-name "Marka Takimi 2" \
     --brand "Brand A" --brand "Brand B" --brand "Brand C" \
     --utilization-pct 88 --strategy-owner "Ece" --creative-owner "Kaan" --account-owner "Deniz" \
     --burnout-signal "Two consecutive weekend revisions on Brand A"
   ```
   Flags utilization `>85%` (`BURNOUT_RISK`), >4 brands on one team (`BRAND_FRAGMENTATION`), or missing Strategy/Creative/Account discipline leads.

4. **Render the executive dashboard (`agency-brief`).**
   Compiles all evaluated pitches, retainers, and Brand Teams into `PRESIDENT_DESK.md`.

5. **COO Operations, CMO Transition QBR & EU AI Act Art. 50 Contract Shield:**
   - `$WB agency-ops-hhi` — Client revenue HHI (`>20%` fragility), top-1 loss deficit stress test, SPI utilization/EBITDA & `>3` revision-round Change Order gate.
   - `$WB agency-qbr-shield` — Account retention guard (`>=3` senior contacts & `>=5` cold-readable 12-month proofs before CMO turnover).
   - `$WB agency-ai-contract-lint --file msa.txt` — Lints 6 mandatory AI/indemnity/EU AI Act Art. 50 clauses and blocks uncapped indemnity.

## Stop rules

- Never enter a `NO_GO` unpaid spec pitch unless the President consciously overrides with an explicit strategic halo rationale.
- Never let a retainer run above `115%` hour burn for two consecutive months without a scope-reset or fee renegotiation conversation.
- Protect Marka Takımı utilization `<= 85%` to keep Karbonat's low-turnover competitive edge intact.

## Commands

| Command | Purpose |
|---|---|
| `agency-pitch-gate` | Deterministic Pitch Go / No-Go ROI & unpaid spec-trap gate |
| `agency-retainer-health` | Retainer burn %, effective hourly rate, scope-creep & morale audit |
| `agency-team-check` | Marka Takımı utilization, discipline ownership & turnover protection |
| `agency-brief` | Render `PRESIDENT_DESK.md` executive dashboard |

## References

- `references/agency-economics.md` — Independent agency pitch math, over-servicing thresholds, and Marka Takımı stability.
- `templates/president-desk.md` — Executive dashboard template matching `PRESIDENT_DESK.md`.
- `examples/pitch-and-retainer.md` — Real CLI run across pitch gate, retainer audit, and team check.
