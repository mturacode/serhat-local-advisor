# Example: Diagnosing a Q3 Churn Spike via CIA ACH

## 1. Initialize mutually exclusive hypotheses & register evidence

```bash
$WB ach-init --question "Why did Q3 mid-market churn double from 4% to 8%?" \
  --hypothesis "July pricing tier hike pushed price-sensitive cohorts out" \
  --hypothesis "Competitor migration campaign poached accounts after our v4 outage" \
  --hypothesis "Onboarding quality dropped after switching to self-serve support in May"

$WB ach-evidence --reliability HIGH --source "billing-q3-export" \
  --description "65% of churned accounts were on legacy grandfathered plans unaffected by the July price hike"

$WB ach-evidence --reliability HIGH --source "cohort-retention-sql" \
  --description "Churn rose 3.2x exclusively among cohorts onboarded after May self-serve cutover; older cohorts stayed flat"
```

## 2. Rate horizontally & run sensitivity + report

```bash
$WB ach-rate --evidence-id E1 --hypothesis-id H1 --rating II
$WB ach-rate --evidence-id E1 --hypothesis-id H2 --rating C
$WB ach-rate --evidence-id E1 --hypothesis-id H3 --rating C

$WB ach-rate --evidence-id E2 --hypothesis-id H1 --rating I
$WB ach-rate --evidence-id E2 --hypothesis-id H2 --rating I
$WB ach-rate --evidence-id E2 --hypothesis-id H3 --rating CC

$WB ach-sensitivity
$WB ach-report
```

```json
{
  "status": "PASS",
  "leading_hypothesis": "H3",
  "ranking": [
    {
      "id": "H3",
      "inconsistency_penalty": 0.0,
      "consistency_score": 4.5,
      "inconsistent_count": 0
    },
    {
      "id": "H2",
      "inconsistency_penalty": 1.5,
      "consistency_score": 1.5,
      "inconsistent_count": 1
    },
    {
      "id": "H1",
      "inconsistency_penalty": 4.5,
      "consistency_score": 0.0,
      "inconsistent_count": 2
    }
  ],
  "warnings": [],
  "report": ".local-workbench/ACH.md"
}
```
