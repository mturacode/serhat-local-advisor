# Example: Solving the AI Efficiency Paradox with 3-Option Pricing

```bash
$WB price-ai-options --client "Retail Brand X" --legacy-monthly-fee 300000 --ai-hours-reduction-pct 40 --currency TRY
```

```json
{
  "status": "OK",
  "pricing_options": {
    "client": "Retail Brand X",
    "currency": "TRY",
    "legacy_monthly_fee": 300000.0,
    "ai_hours_reduction_pct": 40.0,
    "hourly_paradox_revenue_lost_per_month": 120000.0
  }
}
```
