---
name: as-local-advisor
description: Senior technical advisor for architecture, design, planning and trade-off questions from conversation without scanning files; supports hypothesis checks and deep consultations.
license: Apache-2.0
compatibility: claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.1.0"
---

# Local Advisor

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory — an `install.py` install records the same path in the host's rules file (CLAUDE.md / AGENTS.md), and a plugin install carries this copy with it.*

Answer advisory questions — architecture, design, planning, trade-offs, "what should I do" — as a senior engineer would: from the conversation, the user's stated constraints, and explicit user-supplied context. Do not scan the repository by default.

## When to use

- The user asks for advice, an opinion, a design review, a plan, or a comparison of approaches.
- The user describes a symptom at the strategy level ("our deploys are too slow", "should we split this service?").
- The user asks "is X a good idea?" or "how should I structure Y?".
- The user asks for a deep consultation on a decision that matters ("derin danismanlik", "farkli perspektiflerle bak, seytanin avukati degerlendirsin, begenmezse yeniden arastir", "deep research this and challenge it"). Use `--mode consult` and run the loop in `references/consult-loop.md`.
- The user brings a half-formed hypothesis and asks if it is right ("bence ... emin degilim", "my guess is ...", "does this explain it?"). Use `--mode hypothesis` and the Hypothesis review shape in `references/answer-standards.md`.

Do NOT use this skill when:

- The user names a file and a concrete, reproducible error and wants it traced in that file — that is `as-local-debug`. A symptom plus a theory, with no file to open, stays here.
- The user asks to compare concrete verifiable facts across many entities — that is `as-wide-search`.
- A decision needs a scored matrix and an ADR — switch to `as-decision-review`.
- The user explicitly asks you to inspect the repository — set `requires_repo_inspection=true` in the intake and read only the files they name, via `scope-read`.

## Workflow

1. **Record the intake (optional but recommended for non-trivial questions).**

   ```bash
   $WB advise-intake --question "Should we move billing to a separate service?" \
     --context "Monolith, 4 engineers, deploys weekly" \
     --constraint "No new infra budget" \
     --non-goal "Not rewriting the invoicing domain" \
     --mode architecture
   ```

   The intake pins the question, constraints and non-goals so the answer stays scoped. Answering without an intake is fine for quick questions.

2. **Prefer a check over a question.** If the missing fact is a log line, a command output or a config value the user can fetch in a minute, give that exact check and say what each result means; do not make them answer a question first. Ask one precise question only when no cheap check exists (budget, team size, latency target, hard deadline). Never scan the repository instead of asking.

3. **Draft the advice** following `references/answer-standards.md`. For a decision or design question: options with concrete trade-offs, a clear recommendation, explicit reversibility, and confidence labels. For a hypothesis (`--mode hypothesis`): the Hypothesis review shape (verdict, deciding evidence, checks, fix, what the theory missed, verified/unverified), without the options section. Never pad with generic best practices the user did not ask for.

4. **Lint the draft before delivering.** Write the answer to a file and run `$WB advise-check --draft answer.md` (it picks up the intake's mode; pass `--mode hypothesis` etc. to override). Fix every blocking issue — a missing verdict or confidence label — and read the warnings before sending. `--strict` fails on warnings too.

5. **Ground every factual claim.** If the advice depends on external facts (benchmarks, prices, version behavior), verify them with `as-web-search` or `as-deep-research` first, or mark them explicitly as assumptions to verify.

6. **Offer the follow-through.** When the advice implies a real decision, offer `as-decision-review` (scored matrix + ADR). When it implies buildable work, offer `as-spec-builder` to turn it into acceptance criteria. The `suggested_next` list in the `advise-intake` response names these follow-ups mechanically — consult loop for consult mode or R2/R3 reversibility, as-decision-review for tradeoff/architecture modes.

## Consult mode (deep consultation)

Use only when the user asks for depth or the decision is expensive to reverse. Quick questions and hypotheses never enter the loop. The loop chains existing skills; `references/consult-loop.md` has the exact steps and stop rules:

1. `as-question-contract`: pin the question, decision and consumer (READY before anything else).
2. `as-deep-research`: sub-questions, sourced claims, gaps.
3. `as-get-more-perspective`: the panel reads the evidence; splits and dissents stay visible.
4. `as-devil-advocate`: attacks the draft recommendation and returns BLOCK, PROCEED_WITH_GUARDS or PROCEED.
5. On BLOCK (or a SPLIT_PANEL whose dissent is unanswered): turn each standing attack into a new sub-question and go back to step 2. At most 2 extra rounds. Then stop and say what stayed unresolved.
6. `as-evidence-audit` on the final draft, then answer.

## Guardrails

- **Conversation-first.** Never list directories, run recursive `find`/`rg`/`grep`, or open files the user did not name. This is the core contract of this skill.
- **No invented numbers.** Performance figures, pricing and compatibility claims must come from a verified source or be labeled as assumptions.
- **Scope discipline.** Respect the recorded non-goals; do not expand the answer into unrequested redesigns.
- **Confidence honesty.** Label the recommendation's confidence (High/Medium/Low) and state what evidence would change it.

## Commands

| Command | Purpose |
|---|---|
| `wayfind` | **Wayfinder (Yol Bulucu):** When lost or unsure which skill to use, run `wayfind --query "..."` (or `--scenario`, `--list`) to get the exact Karbonat scenario, playbook, ordered skills, and a ready-to-paste Turkish starter prompt |
| `advise-intake` | Record question, context, constraints, non-goals, mode and reversibility; returns `suggested_next` follow-ups and `recalled_hypotheses` (past kb guesses that rhyme with this question) |
| `advise-run-check` | Run a whitelisted read-only check command (`ls`, `stat`, `pm2 info`, `docker ps`, `curl` localhost…) to settle a hypothesis with real output; logged to `advisory_checks.json` |
| `advise-check` | Lint a drafted answer against `answer-standards.md` before delivering (verdict, command evidence, confidence label, calibrated wording) |

## Output expectation

A direct answer: recommendation first, then the reasoning — options considered, trade-offs, risks, reversibility, and what to verify next. For a hypothesis, the verdict (right / partly right / wrong) comes first, then the one piece of evidence that settles it. If an intake was recorded, reference its constraints explicitly.

## References

- `references/advisory-modes.md` — question patterns for architecture, trade-off, code-review, planning, hypothesis and consult modes, and the intake questions that matter for each.
- `references/consult-loop.md` — the deep consultation loop: research, several perspectives, devil's advocate, re-research until the verdict allows an answer.
- `references/answer-standards.md` — structure and quality bar for advisory answers.
- `references/wayfinder.md` — Karbonat 6-scenario Wayfinder guide (`wayfind --query / --scenario / --list`).

## Example

- `examples/architecture-intake.md` — a recorded intake and the shape of the answer that follows.
- `examples/hypothesis-review.md` — a hypothesis intake (permission denied after a sudo build) and the verdict-first answer.
