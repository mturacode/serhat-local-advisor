---
name: as-havas-meaningful-converged
description: Havas Meaningful Brands (Functional/Personal/Collective vs 78% apathy), Converged.AI 4-pillar coverage & Havas Village One-P&L alignment.
license: Apache-2.0
compatibility: claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "4.0.0"
---

# Havas Meaningful Brands™ & Converged.AI

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py`, resolved relative to this skill's directory.*

Flagship operating desk for **Dr. Serhat Akkılıç** (Country CEO, Havas Creative Group Turkey & HAVAS CX Global Delivery VP). Audit brand strategies against Havas's **Meaningful Brands™** equity model (vs. the global **~78% brand apathy** baseline), enforce an automatic **purpose-washing penalty cap** when green slogans lack proof, and verify **Converged.AI** + **Havas Village One-P&L** integration before global EMEA/US investment.

## When to use

- Evaluating whether a brand positioning is strong enough to escape the 78% brand apathy trap before launching in Europe, US, or Turkey.
- Screening sustainability or purpose copy for **greenwashing / purpose-washing** risk.
- Checking whether an account truly operates as a **Havas Village One-P&L** (Creative + Media + CX + PR + Health) with full **Converged.AI** coverage (*Intelligence · Design · Activate · Measurement*).

Do NOT use this skill when:
- You need legal penalty exposure across EU AI Act / FTC / ASA — use `as-eu-us-compliance-shield`.
- You need Istanbul→EU/US delivery pod FX margin modeling — use `as-global-cx-delivery-hub`.

## Workflow

1. **Score & screen for purpose-washing** with `havas-meaningful-audit`:
   ```bash
   $WB havas-meaningful-audit --brand "GlobalAuto" \
     --functional 8 --personal 7 --collective 8 --adaptability 8 \
     --claim-text "100% green carbon neutral future" --proof-count 0
   ```
   If green/purpose claims appear with `--proof-count < 2`, `collective_25pct_effective` is **automatically capped at `5.0`** and `gate` returns `REWORK_MEANINGFUL_GAPS`.
2. **Audit Village One-P&L integration** with `havas-village-pnl`:
   ```bash
   $WB havas-village-pnl --account "GlobalAuto EMEA" \
     --discipline Creative --discipline Media --discipline CX \
     --converged-pillar Intelligence --converged-pillar Design \
     --converged-pillar Activate --converged-pillar Measurement
   ```
   Pass `--separate-pnl-targets` if disciplines protect separate margins; the tool flags `SILO_RISK`.
3. **Remediate weak pillars** using the 90-day action list before presenting to the global CMO or Village board.

## Guardrails

- **No slogan-purpose:** Never approve a `Collective` score above `5.0` on unverified environmental or social claims.
- **No siloed hand-offs:** Fewer than 3 active disciplines or missing Converged.AI pillars triggers `SILO_RISK`.

## Commands

| Command | Purpose |
|---|---|
| `havas-meaningful-audit` | Weighted Meaningful Brands™ score + greenwashing/purpose-washing penalty cap + trust tier + 90-day actions |
| `havas-village-pnl` | Verify >=3 active Village disciplines, all 4 Converged.AI pillars & zero separate-P&L conflict |

## Output expectation

Weighted score vs. 78% apathy baseline, `trust_tier`, explicit `purpose_washing_risk` flags, `next_90_day_actions`, and One-P&L operating blueprint.

## References, Templates & Examples

- `references/havas-meaningful-converged.md` — full scoring rubric, Converged.AI pillars & One-P&L gate.
- `templates/village-one-pnl-brief.md` — fillable account & Converged.AI brief template.
- `examples/global-auto-meaningful-audit.md` — worked EMEA & TR launch example.

## Standalone Script (Structured Brief & Evidence Linter)

Validate an account JSON (`pillars`, `evidence[]`, `claims[]`, `disciplines[]`, `converged_pillars{}`):

```bash
node scripts/meaningful-lint.mjs --brief assets/account.example.json
```

- Automatically caps `Collective` at `5.0` if any green/purpose claim references fewer than `2` valid `evidence_ids`.
- Exits `2` (`REWORK_REQUIRED`) on purpose-washing, score `<65`, `<3` Village disciplines, missing Converged.AI pillars, or `separate_pnl_targets=true`.
