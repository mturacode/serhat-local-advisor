# Calibration (orchestrator only)

**Never give this file, `calibration.json`, or any number from them to a critic.** A critic that
knows the gap scores toward it. `scorecard.mjs` reads `calibration.json` so the offset is applied
mechanically and the critic never sees it.

## Craft mode: measured gap
Measured by juliobsz/skills on 2026-10-15, a week after each award, with the same shoot/audit
evidence and one fresh critic. Jury scores from each site's awwwards.com page.

| Site of the Day | | Overall | Design | Usability | Creativity | Content |
|---|---|---|---|---|---|---|
| mariavasilyeva.com (Oct 9 2026) | jury | 7.28 | 7.31 | 7.02 | 7.56 | 7.33 |
| | critic | 6.15 | 6.5 | 5.0 | 7.0 | 6.5 |
| lpas.com (Oct 10 2026) | jury | 7.24 | 7.19 | 7.19 | 7.31 | 7.50 |
| | critic | 6.10 | 6.5 | 5.5 | 6.5 | 5.5 |

- The critic ran about 1.1 below the jury on both. Two winners is a small, biased sample: the gap
  on weaker sites is unmeasured.
- Closest on Design (0.75 below) and Creativity (0.69); furthest on Accessibility (3.2), Semantics
  (3.0) and WPO (2.6), which juries rarely measure. So developer areas get **no** jury estimate.
- Write the estimate as "about 7.3", never with two decimals, and name the basis on the card.
- Leave the critic's scores and fixes as scored: the strict scale is what makes the list useful.

## Adding a craft run
1. A Site of the Day from the last few weeks (the live site must be the one the jury scored), or
   better, an Honorable Mention or an unawarded submission, to test the gap below the winners.
2. Run cx-jury as usual with a fresh critic.
3. Append to `calibration.json` `craft.runs` and recompute `offset` as the mean of (jury − critic).
   Commit with the run date.

## CX mode: uncalibrated, and how to calibrate it
There is no public jury for transactional CX, so `cx.offset` is `null` and the card shows no
estimate. To calibrate against outcomes rather than opinions:
1. Pick 5+ sites in one category where you also have a moderated usability test (≥ 5 participants,
   same task as the journey) or analytics funnel completion for that task.
2. Run cx-jury cx mode on each with a fresh critic.
3. Correlate the critic's Task + Clarity sub-score with observed task success. Report Spearman's ρ.
   Below 0.6, the rubric anchors need work before anyone quotes cx scores to a client.
4. Have two senior designers score the same packs blind with the same rubric; inter-rater
   difference above 1.0 on any criterion means that anchor is ambiguous. Rewrite it.
5. Record each run in `calibration.json` `cx.runs` with date, category, n, ρ, and rater spread.
Until then, cx numbers compare runs and competitors under one protocol; they predict nothing.
