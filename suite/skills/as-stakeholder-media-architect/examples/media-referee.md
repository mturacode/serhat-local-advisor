# Example: Cross-Media Reach Deduplication & Retail-Media Referee

```bash
$WB media-attention-referee --channel-reach "tv:65" --channel-reach "digital:55" --channel-reach "retail-media:20" --claimed-total-reach-pct 87 --performance-share-pct 40 --avg-frequency 4.2 --retail-media-dba-match-score 9
```

```json
{
  "status": "PASS",
  "naive_reach_sum_pct": 140.0,
  "estimated_dedup_reach_pct": 87.4,
  "gate": "MEDIA_PLAN_SOUND",
  "blockers": [],
  "warnings": []
}
```
