# Worked Example — Istanbul → London & Frankfurt CX Pod

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

## Commands Run
```bash
python3 scripts/workbench.py cx-hub-margin-check \
  --client "EMEA Retail Group" --region EU \
  --bill-rate-eur 95 --delivery-cost-eur 48 \
  --overlap-hours 5 --utilization-pct 76

python3 scripts/workbench.py prosumer-shift-scan \
  --trend "AI-assisted private shopping concierge" \
  --markets EU,US,TR --prosumer-score 8.2 --mainstream-score 5.1
```

## Decision Summary
- **Gross Margin:** **49.5%** (comfortably above 35% floor)
- **Overlap & Utilization:** `5h/day` live overlap · `76%` utilization → **`HUB_MARGIN_HEALTHY`**
- **Prosumer Lead Gap:** **+3.1 points** (`8.2 - 5.1`) → **`MAINSTREAM_READY`** — greenlight a differentiated EU/UK flagship CX pitch now.
