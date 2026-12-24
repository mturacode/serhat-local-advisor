# Example: Reklam Kurulu Greenwashing & Fine Exposure Check

```bash
$WB tr-reklam-audit --campaign "Eco Pack Launch" --channel internet-social --copy-text "100% geri donusturulebilir doga dostu yeni paketimiz" --green-claim
```

```json
{
  "status": "FAIL",
  "reklam_audit": {
    "campaign": "Eco Pack Launch",
    "channel": "internet-social",
    "fine_exposure_tl": {
      "min_tl": 1083706,
      "max_tl": 10837065,
      "sanction": "Stop order + corrective ad + 24h access block"
    },
    "gate": "REKLAM_KURULU_FINE_RISK"
  }
}
```
