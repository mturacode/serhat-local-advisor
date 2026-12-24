# Journey walkthrough protocol

One journey = one job from a trigger to the last safe step. Walk it as the primary audience on a mid-range
phone first (390 × 844), then desktop (1440 × 900).

## Prepare
1. Take the journeys from `brief.scope.journeys`. Write the start URL, the user's goal in their words, and the
   last safe step (never submit payment, final applications, claims or messages).
2. Write `03-audit/journeys/<slug>.json` for `scripts/journey-walk.mjs`. Put irreversible labels in `stopBefore`.
3. Use realistic but fake inputs (plaka 34 ABC 123, test e-mail on example.com). Never use real personal data.

## Walk
```bash
node <SKILL_DIR>/scripts/journey-walk.mjs 03-audit/journeys/<slug>.json 03-audit/journeys/<slug> --viewports mobile,desktop
```
The script writes screenshots and per-step metrics (fields, required fields, unlabelled fields, primary CTAs,
errors shown, settle time). If the site needs interaction the script cannot express, walk it manually with
Playwright and save the same files.

## Record per step
| Column | Ask yourself |
|---|---|
| User intent | What is the person trying to do here, in their words? |
| What the UI asks | Inputs, decisions, reading. Count them. |
| Friction | Unclear next action, unexpected cost, a field that is not needed yet, jargon, lost state on back/refresh, error that blames the user, competing CTAs |
| Emotion | Confident / unsure / anxious / annoyed (1–5 score for the Mermaid journey) |
| Evidence | Screenshot path, journey.json metric, DF/E ids |

## Friction metrics to report
- Steps to the last safe step, form fields total, fields asked before value is shown (e.g. before a price),
  unlabelled fields, steps with more than 2 primary-styled CTAs, error messages encountered, settle time > 3 s.
- Compare with one competitor on the same journey when time allows: the delta is a powerful finding.

## Stop conditions
- Login wall, CAPTCHA you should not bypass, payment, final submit, or anything that would create a real record.
  Note where you stopped and why; that is part of the finding set.
