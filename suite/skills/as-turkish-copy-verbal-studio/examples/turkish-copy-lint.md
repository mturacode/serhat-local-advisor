# Example: Verbal Identity Setup & OOH Copy Lint

```bash
$WB copy-verbal-init --brand "Egepen" --addressing siz --tone "Sharp, confident Turkish architectural precision" --ban-cliche "hayatiniza deger"
$WB copy-lint --brand "Egepen" --format ooh --copy-text "Egepen ile gurultu tartismaya kapali."
```

```json
{
  "status": "PASS",
  "format": "ooh",
  "word_count": 5,
  "est_read_sec": 2.0,
  "cliche_hits": [],
  "cliche_pct": 0.0,
  "gate": "COPY_APPROVED",
  "blockers": []
}
```
