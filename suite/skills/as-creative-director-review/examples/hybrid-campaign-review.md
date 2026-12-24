# Example: Hybrid AI-CGI Campaign CD Review

```bash
$WB cd-open --campaign "Season Launch — Hybrid Anthem" --brand "Nesine" \
  --platform-idea "Real stadium emotion amplified with surreal AI-CGI match transitions" \
  --production-tier hybrid-ai

$WB cd-score --route-name "Route A: Stadium Pulse" \
  --insight-sharpness 8 --brand-fit 9 --scroll-stop 9 \
  --craft-bar 8 --commercial-pull 8 --channel-stretch 8

$WB cd-production --tier hybrid-ai --shoot-cost 250000 --proposed-cost 145000 \
  --timeline-days 18 --brand-safety-risk MED --visual-realism-need HIGH \
  --product-3d-locked \
  --rationale "Live-action talent keeps human authenticity while AI-CGI cuts surreal transition costs by 42%"

$WB cd-rok-check --regulated-category \
  --legal-review-note "Regulatory age-gate and disclaimer supers approved by legal counsel" \
  --ip-likeness-clear

$WB cd-verdict
```

```json
{
  "status": "PASS",
  "verdict": "GREENLIGHT",
  "leader_route": "CR1",
  "leader_score": 8.28,
  "rok_blockers": [],
  "production_warnings": [],
  "report": ".local-workbench/CD_REVIEW.md"
}
```
