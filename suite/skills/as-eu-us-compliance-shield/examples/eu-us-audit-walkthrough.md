# Worked Example — Blocked vs. Cleared EU/US AI Influencer Launch

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

## Case A — Blocked (Missing Disclosure & Consent)
```bash
python3 scripts/workbench.py eu-us-ad-audit \
  --campaign "EMEA-US AI Avatar Drop" \
  --markets EU,US,UK,TR \
  --uses-ai \
  --uses-client-data-for-training
```
**Expected Gate:** `COMPLIANCE_BLOCKED` (exit `2`)
- `BLOCKER [EU AI Act Art. 50]`: Visible/audible disclosure & watermark missing (up to EUR 15M / 3% turnover).
- `BLOCKER [US FTC Section 5]`: Synthetic avatar endorsement lacks clear & conspicuous disclosure.
- `BLOCKER [GDPR/CCPA]`: Model training on client/personal data lacks verified consent.

## Case B — Cleared (Remediated Before Air)
```bash
python3 scripts/workbench.py eu-us-ad-audit \
  --campaign "EMEA-US AI Avatar Drop" \
  --markets EU,US,UK,TR \
  --uses-ai --ai-disclosed --human-reviewed
```
**Expected Gate:** `CROSS_BORDER_CLEARED` (exit `0`) — eligible for legal sign-off and release.
