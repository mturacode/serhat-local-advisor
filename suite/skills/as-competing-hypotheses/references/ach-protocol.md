# Analysis of Competing Hypotheses (ACH) Protocol

Derived from Richards J. Heuer Jr.'s *Psychology of Intelligence Analysis* (CIA Structured Analytic Techniques), ACH is designed specifically to counter **confirmation bias**, **satisficing** (stopping at the first plausible story), and **vividness bias**.

## 1. Why Disconfirmation Beats Confirmation

- Evidence consistent with a hypothesis proves very little if it is *also* consistent with three rival hypotheses (low diagnosticity).
- Evidence **inconsistent** (`-` or `--`) with a hypothesis directly refutes or weakens it.
- Therefore, `ach-report` ranks hypotheses primarily by **lowest reliability-weighted inconsistency penalty**:
  - Reliability multipliers: `HIGH = 1.5`, `MED = 1.0`, `LOW = 0.5`.
  - Inconsistency penalty: `-` adds `1 × weight`; `--` adds `2 × weight`.
  - Consistency score (`+` = `1 × weight`, `++` = `2 × weight`) serves only as a secondary tie-breaker.

## 2. Work Horizontally (Row by Row), Never Vertically

When rating (`ach-rate`), evaluate **one evidence item across every hypothesis** before moving to the next evidence item. Working vertically (one hypothesis at a time) invites unconscious confirmation bias; working horizontally exposes immediately when an evidence item has zero diagnosticity.

## 3. Diagnosticity & Linchpin Sensitivity

`ach-sensitivity` computes two crucial signals for every evidence item `E`:

- **Diagnosticity**: `max(rating_values) - min(rating_values)` across hypotheses. An item with `diagnosticity == 0` is **non-diagnostic noise** — remove it from your mental weight even if it feels dramatic.
- **Linchpin Flip-Risk**: Whether removing `E` flips the #1 hypothesis. Any item flagged in `linchpin_evidence` is a load-bearing assumption: audit its primary source via `as-deep-research` or `as-evidence-audit` before acting on the conclusion.

## 4. Don't Forget Absence of Evidence

If Hypothesis H2 predicts an observable side effect ("we should see competitor migration tickets in Zendesk") and zero tickets exist, log that **absence** explicitly as an `ach-evidence` item and rate it `-` or `--` against H2.
