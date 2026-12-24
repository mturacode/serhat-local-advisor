---
name: as-eu-us-compliance-shield
description: Cross-border EU AI Act Art. 50 (€15M/3%), US FTC Endorsement Guides, UK ASA CAP & GDPR/CCPA campaign compliance gate for global launches.
license: Apache-2.0
compatibility: claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "4.0.0"
---

# EU, US, UK & Turkey Cross-Border Compliance Shield

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py`, resolved relative to this skill's directory.*

Pre-flight legal exposure engine for AI-assisted, synthetic-media, influencer, or biometric campaigns launching across **Europe, the United States, the United Kingdom, and Turkey**.

## When to use

- Before approving any campaign using GenAI visuals, avatars, synthetic voices, or client data across `EU`, `US`, `UK`, or `TR`.
- Checking statutory exposure (**EUR 15M or 3% global turnover** under EU AI Act Art. 50; **4% global turnover** under GDPR; US **FTC Section 5** & **Illinois BIPA** biometric risk).
- Scanning copy for unsubstantiated superlatives or generic greenwashing claims.

Do NOT use this skill as a substitute for signed outside legal counsel; it is a pre-flight risk gate that catches blockers before spend is committed.

## Workflow

1. **Run the cross-border audit** with `eu-us-ad-audit`:
   ```bash
   $WB eu-us-ad-audit --campaign "EMEA-US AI Launch" \
     --markets EU,US,UK,TR \
     --annual-turnover-eur 800000000 \
     --copy-text "Best in Europe and 100% green" \
     --uses-ai --uses-voice-or-face-clone
   ```
2. **Clear every `BLOCKER` finding** (exit code `2`):
   - Missing EU AI Act Art. 50 visible/audible disclosure + C2PA watermark.
   - Missing US FTC Section 5 synthetic endorsement disclosure.
   - Missing written biometric release for voice/face cloning (US BIPA).
   - Missing GDPR/CCPA consent for training models on personal/client data.
3. **Copy exact disclosure snippets** from `ready_to_paste_disclosures` (`EU_EN`, `US_FTC`, `TR`) into production specs and re-run until `CROSS_BORDER_CLEARED`.

## Guardrails

- **Hard stop:** Never greenlight launch while `blocker_count > 0` (`COMPLIANCE_BLOCKED`).
- **Extraterritoriality:** UK-origin campaigns targeting EU audiences still trigger EU AI Act Article 50.

## Commands

| Command | Purpose |
|---|---|
| `eu-us-ad-audit` | Multi-jurisdiction blocker/warning scanner, exact EUR penalty exposure, claim redlines & ready-to-paste disclosures |

## Output expectation

`COMPLIANCE_BLOCKED` or `CROSS_BORDER_CLEARED`, exact EUR statutory exposure ceilings, structured `findings[]` (`severity`, `jurisdiction`, `issue`, `exposure`, `fix`), and localized disclosure text.

## References, Templates & Examples

- `references/eu-us-compliance.md` — 2026 EU AI Act Art. 50, FTC, ASA, GDPR/CCPA & TR 6502 matrix.
- `templates/cross-border-signoff.md` — pre-launch cross-border asset & rights sign-off sheet.
- `examples/eu-us-audit-walkthrough.md` — worked blocked vs. cleared EU/US AI influencer example.

## Standalone Script (Structured Per-Asset Auditor)

Audit a multi-asset campaign JSON against EU AI Act Art. 50, US FTC Section 5, US IL BIPA biometric, GDPR/CCPA, UK ASA CAP, and TR 6502:

```bash
node scripts/compliance-audit.mjs --campaign assets/campaign.example.json --write findings.json
```

- Exits `0` (`CROSS_BORDER_CLEARED`) only when zero severity-4 blockers exist.
- Exits `2` (`COMPLIANCE_BLOCKED`) with structured `COMP-XX` findings and exact EUR statutory exposure.
