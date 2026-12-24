# Example: Effie Türkiye Blind-Form Audit & Medal Simulation

```bash
$WB award-open --campaign "Kiran Kirana Mucadele" --brand "PizzaLazza" --program effie --category "QSR & Fast Food" --air-dates "2025-09..2026-02"
$WB award-evidence --metric "Mobile App Orders" --baseline "18,400/mo avg" --result "+41% incremental orders" --source "Client ERP Q4 2025" --confounder "Holiday coupon promo" --isolation-method "Holdout store geo-comparison (+34% net)"
$WB award-score --challenge 80 --insight 85 --execution 80 --results 85
$WB award-audit --draft-file effie_blind_draft.md --has-creative-samples --word-limit 2000
```

```json
{
  "status": "OK",
  "score": {
    "program": "effie",
    "weights": {
      "challenge": 0.233,
      "insight": 0.233,
      "execution": 0.233,
      "results": 0.3
    },
    "sections": {
      "challenge": 80,
      "insight": 85,
      "execution": 80,
      "results": 85
    },
    "weighted_score": 82.59,
    "predicted_outcome": "GOLD_EFFIE"
  },
  "next": "Run award-audit to check disqualification traps before award-pack."
}
```
