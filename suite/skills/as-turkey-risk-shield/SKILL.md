---
name: as-turkey-risk-shield
description: Use for Reklam Kurulu, greenwashing, dark pattern, linç riski, kriz masası, 10 Kasım. 2026 6502 fine & crisis shield; from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
license: Apache-2.0
compatibility: claude-desktop, cowork, claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.5.0"
---

# Turkey Legal & Cultural Risk Shield (1 Aug 2026 Reklam Kurulu + Social "Linç" Pre-Flight)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory.*

Protect Karbonat clients from **multi-million TL Ticaret Bakanlığı Reklam Kurulu fines** (249M+ TL in 2026) and **48-hour Turkish social media "Linç" / boycott crises** before a single frame goes live.

## Procedure

1. **Audit statutory compliance & exact 2026 TL fine exposure** with `$WB tr-reklam-audit --campaign "..." --channel internet-social|national-tv|national-print|national-radio|sms|ooh --copy-text "..."` plus applicable claim flags (`--uses-ai-deepfake`, `--uses-synthetic-model`, `--green-claim`, `--discount-claim`, `--dark-pattern-flag`, `--health-claim`).
2. **Scan Turkish social media "Linç" & cultural backlash triggers** with `$WB tr-linc-scan --campaign "..." --special-day none|10-kasim|8-mart|anneler-gunu|29-ekim|ramazan-bayram [--has-commercial-cta] [--global-mismatch-risk] [--obvious-ai-slop] [--shrinkflation-or-price-hike] [--defensive-crisis-tone]`.
3. **Render the release sign-off report** via `$WB tr-shield-report` (`TURKEY_RISK_SHIELD.md`).
4. **If a live crisis erupts, run the Active Moral-Contagion De-Escalation Desk** via `$WB tr-crisis-playbook --brand "..." --incident "..." --severity S1|S2|S3|S4 --draft-reply "..." [--acknowledges-emotion] --concrete-remediation "..."` (`CRISIS_PLAYBOOK.md` — blocks Patiswiss-style defensive replies & Brady et al. `+20%/word` moral-emotional fuel, enforces Lieberman Affect Labeling).

## References & Templates
- Read [references/reklam-kurulu-2026-and-linc.md](references/reklam-kurulu-2026-and-linc.md) for the 1 Aug 2026 Resmî Gazete No. 33297 overhaul, exact 6502 Madde 77/12 fine bands, and 2023–2026 verified Turkish backlash precedents.
- Use [templates/turkey-risk-shield.md](templates/turkey-risk-shield.md) for pre-air sign-offs.

## Stop Rules
- Never air a campaign while `tr-reklam-audit` returns `REKLAM_KURULU_FINE_RISK` or `tr-linc-scan` returns `HALT_CRISIS_RISK` (exit 2).
- Never allow commercial discount CTAs on `10 Kasım` or unsubstantiated `"ChatGPT'ye göre en iyi"` claims.
