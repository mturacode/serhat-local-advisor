---
name: as-creative-director-review
description: Use for creative director review, logo swap, hybrid/full AI ad, RÖK check, kreatif direktör, reklam filmi. 6-axis scoring, AI tier & RÖK gate; from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
license: Apache-2.0
compatibility: claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.1.0"
---

# Creative Director Review (Craft, AI/Hybrid Production & RÖK Gate)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory.*

Built for Creative Direction at Karbonat — where **AI accelerates human ideas rather than replacing them**, and campaigns run across three real production tiers (**Full Shoot / Global ATL**, **Hybrid Shoot + AI CGI**, and **Zero-Set Full-AI / 3D**). Evaluates creative routes across 6 weighted axes + the logo-swap test, validates production tier economics & visual-realism risk, runs a **RÖK (Reklam Özdenetim Kurulu) & AI IP/likeness pre-flight**, and renders a mechanical `GREENLIGHT` / `REWORK_CRAFT` / `KILL_CONCEPT` verdict.

## Workflow

1. **Open the CD review (`cd-open`).**
   ```bash
   $WB cd-open --campaign "Bahsin Adı — Season Launch" --brand "Nesine" \
     --platform-idea "Real stadium emotion amplified with impossible AI-CGI transitions" \
     --production-tier hybrid-ai --target-audience "Sports fans 21-45 across Turkey"
   ```

2. **Score each creative route across 6 CD axes (`cd-score`).**
   ```bash
   $WB cd-score --route-name "Route A: Hybrid Stadium Pulse" \
     --insight-sharpness 8 --brand-fit 9 --scroll-stop 9 \
     --craft-bar 8 --commercial-pull 8 --channel-stretch 8
   ```
   Pass `--logo-swap-failed` if swapping the client logo for a rival still works — a logo-swap failure mechanically triggers `KILL_CONCEPT`.

3. **Validate the production tier (`cd-production`).**
   ```bash
   $WB cd-production --tier hybrid-ai --shoot-cost 250000 --proposed-cost 145000 \
     --timeline-days 18 --brand-safety-risk MED --visual-realism-need HIGH \
     --product-3d-locked \
     --rationale "Live-action human performances preserve emotional authenticity while AI-CGI handles surreal stadium transitions at 42% lower cost"
   ```

4. **Run RÖK & AI IP/likeness pre-flight (`cd-rok-check`).**
   ```bash
   $WB cd-rok-check --regulated-category --legal-review-note "Betting regulatory disclaimers and age gates approved by legal" \
     --ip-likeness-clear --ai-disclosure-needed
   ```

5. **Let the mechanical CD gate decide (`cd-verdict`).**
   `GREENLIGHT` (`PASS`), `REWORK_CRAFT` (`WARN`), `KILL_CONCEPT` / `BLOCK_ROK_COMPLIANCE` (`FAIL`, exit 2) → renders `CD_REVIEW.md`.

## Stop rules

- Never `GREENLIGHT` a route that failed `--logo-swap-failed` or scored below 6.0 weighted.
- Never approve Full-AI on `HIGH` visual-realism product packshots without `--product-3d-locked`.
- Never skip `cd-rok-check` on comparative claims, regulated categories, or AI-generated likeness/voice/music.

## Commands

| Command | Purpose |
|---|---|
| `cd-open` | Open campaign CD review with platform idea and target production tier |
| `cd-score` | Score creative route on 6 weighted axes (0-10) + logo-swap test |
| `cd-production` | Evaluate Full-Shoot vs Hybrid AI-CGI vs Full-AI cost, realism & brand-safety fit |
| `cd-rok-check` | RÖK (Reklam Özdenetim Kurulu) & AI IP/likeness compliance pre-flight |
| `cd-verdict` | Mechanical `GREENLIGHT` / `REWORK_CRAFT` / `KILL_CONCEPT` / `BLOCK_ROK_COMPLIANCE` gate → `CD_REVIEW.md` |

## References

- `references/production-and-rok.md` — Karbonat 3-tier AI/Hybrid/Shoot production guide and RÖK/IP checklist.
- `templates/cd-review.md` — Fillable CD scorecard matching `CD_REVIEW.md`.
- `examples/hybrid-campaign-review.md` — Real CLI run ending in `GREENLIGHT`.
