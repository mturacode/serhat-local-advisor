# Example: Position-Swapped Match & Bradley-Terry Ranking

```bash
$WB cmp-open --question "Select Q2 flagship campaign route" --datum-id C1
$WB cmp-match --candidate-a C1 --candidate-b C2 --criterion originality --order-ab-winner B --order-ba-winner B --rationale "C2 uses inverted consequences cleanly"
```

```json
{
  "status": "OK",
  "match": {
    "a": "C1",
    "b": "C2",
    "criterion": "originality",
    "order_ab_winner": "B",
    "order_ba_winner": "B",
    "score_a": 0.0,
    "score_b": 1.0,
    "position_flipped": false
  },
  "position_flipped": false
}
```
