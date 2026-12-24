# Example: Share-of-Model Audit & Princeton Proof-Block Check

```bash
$WB geo-audit --brand "Fakir" --category "small home appliances" --engine chatgpt --client-som-pct 22 --leader-name "Dyson" --leader-som-pct 61 --dominant-citation-surface "Wikipedia + editorial reviews"
$WB geo-proof-check --text "\"Quiet motors drive repeat kitchen adoption,\" notes Dr. Selin Ak (Kantar 2025). Independent tests show 34% lower noise and 2x filter life across 1,200 Turkish households (https://example.com/study)."
```

```json
{
  "status": "PASS",
  "proof_check": {
    "geo_readiness_score": 100,
    "has_expert_quotes": true,
    "has_statistics": true,
    "has_citations": true,
    "max_keyword_density_pct": 4.35,
    "blockers": [],
    "warnings": []
  }
}
```
