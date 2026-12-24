# Example: Pitch Go/No-Go, Retainer Audit & Marka Takımı Check

```bash
$WB agency-pitch-gate --client "AutoBrand TR" --annual-fee 180000 \
  --pitch-cost 15000 --win-prob 35 --invited-agencies 3 \
  --strategic-value 8 --chemistry 8 --team-load MED

$WB agency-retainer-health --client "FMCG Brand A" --monthly-fee 18000 \
  --monthly-hours-budget 160 --actual-hours 170 --team-morale 8 --renewal-months 9

$WB agency-team-check --team-name "Marka Takimi 1" \
  --brand "FMCG Brand A" --brand "Home Brand B" \
  --utilization-pct 78 --strategy-owner "Ece" --creative-owner "Kaan" --account-owner "Deniz"

$WB agency-brief
```

```json
{
  "status": "OK",
  "pitch_count": 1,
  "retainer_count": 1,
  "brand_team_count": 1,
  "report": ".local-workbench/PRESIDENT_DESK.md"
}
```
