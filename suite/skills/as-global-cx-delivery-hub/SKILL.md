---
name: as-global-cx-delivery-hub
description: HAVAS CX Global Delivery (TR->EU/US near-shore margin, FX & timezone overlap) plus Prosumer (top 15-20% early-adopter) cultural scanner.
license: Apache-2.0
compatibility: claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "4.0.0"
---

# Global CX Delivery Hub & Prosumer Radar

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py`, resolved relative to this skill's directory.*

Built for **Dr. Serhat Akkılıç**'s **HAVAS CX Global Delivery VP** mandate: CFO-grade near-shore **Turkey → Europe / UK / US** P&L & FX stress testing paired with **Prosumer** (top 15–20% early-adopter) cultural tension foresight.

## When to use

- Pricing or reviewing a multi-FTE Istanbul delivery pod serving London, Frankfurt, Paris, Amsterdam, or New York clients.
- Stress-testing fixed EUR/USD rate cards against **+15% / +25% / +40% TRY wage/FX shocks**.
- Quantifying **annual client savings vs. onshore agency benchmarks** for a global procurement pitch.
- Testing whether a cultural trend is genuinely Prosumer-led (`MAINSTREAM_READY`) or already cliché.

Do NOT use this skill for single-project creative pricing without a delivery pod — use `as-agency-pricing-architect`.

## Workflow

1. **Run the pod P&L & FX stress test** with `cx-hub-margin-check`:
   ```bash
   $WB cx-hub-margin-check --client "EMEA Retail Group" --region EU \
     --team-size 12 --bill-rate-eur 95 --delivery-cost-eur 48 \
     --overlap-hours 5 --utilization-pct 76
   ```
   Review `fx_wage_stress_test`: if gross margin drops below `35%` at `+25%` local cost shock, mandate a quarterly FX indexation clause in the MSA.
2. **Validate the trend window** with `prosumer-shift-scan`:
   ```bash
   $WB prosumer-shift-scan --trend "AI private shopping concierge" \
     --markets EU,US,TR --prosumer-score 8.2 --mainstream-score 5.1
   ```
3. **Lock SLA & async handoff** before staffing FTEs; never run sustained utilization above `88%`.

## Guardrails

- **Margin floor:** `< 35%` gross triggers `HUB_REVIEW_REQUIRED`.
- **Attrition circuit breaker:** `> 88%` utilization flags senior talent burnout risk.
- **Timezone floor:** `< 3h/day` live overlap requires formal async handoff protocols.

## Commands

| Command | Purpose |
|---|---|
| `cx-hub-margin-check` | Blended margin, break-even utilization, annual GP, onshore savings & `+0/+15/+25/+40%` FX stress matrix |
| `prosumer-shift-scan` | Prosumer vs. mainstream lead gap (`MAINSTREAM_READY` / `EARLY_SIGNAL` / `SATURATED_OR_FLAT`) |

## Output expectation

CFO-ready EUR P&L summary, onshore client savings, 4-scenario FX/wage stress matrix, utilization/overlap flags, and Prosumer timing verdict.

## References, Templates & Examples

- `references/global-cx-prosumer.md` — near-shore unit economics & Prosumer lead thresholds.
- `templates/cx-hub-pod-brief.md` — fillable TR→EU/US delivery pod & FX brief template.
- `examples/emea-cx-hub-and-prosumer.md` — worked Istanbul→London/Frankfurt CX pod example.

## Standalone Script (Multi-Role Pod P&L & FX Simulator)

Model a multi-role Istanbul → EU/UK/US delivery pod roster JSON:

```bash
node scripts/hub-pnl.mjs --pod assets/pod.example.json
```

- Outputs role-level margins, blended rate, annual GP, client savings vs onshore benchmark, break-even utilization, and `+0/+15/+25/+40%` local wage/FX stress tests.
- Exits `2` when blended gross margin falls below `35%`.
