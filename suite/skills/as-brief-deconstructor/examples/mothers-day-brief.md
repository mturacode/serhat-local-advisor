# Example: Deconstructing a Seasonal Brand Campaign Brief

```bash
$WB brief-open --client "Acme Appliances" --brand "Acme Home" --category electronics \
  --raw-brief "We want an emotional viral Mother's Day commercial across TV and social" \
  --business-problem "Defend premium small-appliance share in Q2 gift season without margin-eroding discounts" \
  --kpi "Q2 gift-season branded search +20% and sell-through lift"

$WB brief-tension \
  --human-truth "Every child's first word is mom, yet adulthood reduces Mother's Day to routine gifts" \
  --brand-truth "Acme has lived inside multi-generational homes for 40 years" \
  --consumer-tension "Buyers cringe at cliché appliance ads that celebrate chores instead of maternal bonds" \
  --platform-idea "First Word, Forever Bond — emotional memory over product specs"

$WB brief-scope --deliverable "Hero 45s film + 15s cutdowns + social KV set" \
  --channel ATL --channel digital --channel social --channel ai-video \
  --out-of-scope "No bespoke retail POS adaptations without separate project fee"

$WB brief-check
```

```json
{
  "status": "PASS",
  "gate": "READY_FOR_CREATIVE",
  "missing": [],
  "report": ".local-workbench/CREATIVE_BRIEF.md"
}
```
