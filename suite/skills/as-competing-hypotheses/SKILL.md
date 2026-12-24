---
name: as-competing-hypotheses
description: Use for competing hypotheses, ACH matrix, rakip hipotezler, çürütme matrisi. CIA ACH disconfirmation ranking & linchpins.
license: Apache-2.0
compatibility: claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.1.0"
---

# Competing Hypotheses (CIA ACH Disconfirmation Matrix)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory — an `install.py` install records the same path in the host's rules file (CLAUDE.md / AGENTS.md), and a plugin install carries this copy with it.*

When several explanations or strategic theses compete ("Why did enterprise churn spike?", "Which market shift actually explains slowing demand?"), intuition falls straight into confirmation bias: picking one favorite theory and collecting confirming anecdotes. **Analysis of Competing Hypotheses (ACH)** — pioneered by Richards Heuer in CIA Structured Analytic Techniques — inverts that habit: list mutually exclusive hypotheses, weigh all evidence across **every** hypothesis at once, and rank by **least inconsistent evidence** (actively trying to *disprove* each theory).

## When to use

- Multiple mutually exclusive explanations or causal theories compete ("which theory is true?", "rakip hipotezler", "neden oluyor olabilir?").
- Strategic uncertainty where two or more market theses must be tested against messy, mixed-reliability evidence before choosing a strategy.
- Confirmation bias risk is high and the team is arguing over cherry-picked anecdotes.

Do NOT use when:

- The user is choosing between *actions/options* on weighted criteria — use `as-decision-review`.
- The user has a concrete bug in a named code file — use `as-local-debug`.
- The user wants a plan attacked adversarially — use `as-devil-advocate` (or send the surviving ACH leader there next).

## Workflow

1. **Formulate mutually exclusive hypotheses (`ach-init`).** Include at least two — ideally 3–5 — genuinely distinct hypotheses, including a null/status-quo explanation:
   ```bash
   $WB ach-init --question "Why did Q3 mid-market churn double from 4% to 8%?" \
     --hypothesis "H1: The July pricing tier hike pushed price-sensitive cohorts out" \
     --hypothesis "H2: A competitor's migration campaign poached accounts after our v4 outage" \
     --hypothesis "H3: Onboarding quality dropped after support shifted to self-serve in May"
   ```

2. **Register all relevant evidence with reliability (`ach-evidence`).** Include observed facts, *absent* expected evidence, and counter-signals — each tagged `HIGH | MED | LOW`:
   ```bash
   $WB ach-evidence --reliability HIGH --source "billing-export-q3" \
     --description "65% of churned accounts were on legacy grandfathered plans unaffected by the July price hike"
   ```

3. **Rate every evidence item across ALL hypotheses (`ach-rate`).** Work row by row (one evidence item across H1, H2, H3) rather than column by column, using Heuer codes `CC` (`++` strongly consistent), `C` (`+` consistent), `N` (`0` neutral), `I` (`-` inconsistent), `II` (`--` strongly inconsistent; pass `--rating II` or `--rating=--`):
   ```bash
   $WB ach-rate --evidence-id E1 --hypothesis-id H1 --rating II
   $WB ach-rate --evidence-id E1 --hypothesis-id H2 --rating C
   $WB ach-rate --evidence-id E1 --hypothesis-id H3 --rating C
   ```

4. **Check diagnosticity & linchpins (`ach-sensitivity`).** Identify non-diagnostic noise (`diagnosticity = 0`, consistent with every theory equally) and `linchpin_evidence` — the single evidence item whose removal or reversal would flip the leading hypothesis:
   ```bash
   $WB ach-sensitivity
   ```
   Double-check the primary source reliability of every linchpin item before trusting the ranking.

5. **Render the mechanical disconfirmation ranking (`ach-report`).** Ranks hypotheses by **lowest weighted inconsistency penalty** (ties broken by consistency) and renders `ACH.md`. If zero `-` or `--` ratings exist anywhere in the matrix, `CONFIRMATION_BIAS_WARNING` fires mechanically:
   ```bash
   $WB ach-report
   ```

## Stop rules

- Never rank by counting confirming anecdotes — the mechanical ranking orders strictly by **least inconsistent evidence**.
- Never ignore a `CONFIRMATION_BIAS_WARNING` (zero `-`/`--` ratings means nobody tried to disprove anything).
- Always re-verify the primary source of any `linchpin_evidence` item returned by `ach-sensitivity`.

## Commands

| Command | Purpose |
|---|---|
| `ach-init` | Start an ACH matrix with >=2 mutually exclusive hypotheses |
| `ach-evidence` | Register an evidence item with reliability (`HIGH`/`MED`/`LOW`) and source anchor |
| `ach-rate` | Rate one evidence × hypothesis cell (`++`, `+`, `0`, `-`, `--`) |
| `ach-sensitivity` | Measure per-evidence diagnosticity and linchpin flip-risk |
| `ach-report` | Rank by least inconsistent evidence, flag confirmation bias / gaps, render `ACH.md` |

## References

- `references/ach-protocol.md` — Heuer's ACH discipline, disconfirmation math, and diagnosticity.
- `templates/ach-matrix.md` — Fillable ACH matrix skeleton matching `ACH.md`.
- `examples/churn-spike-ach.md` — Real CLI run diagnosing a Q3 churn spike.
