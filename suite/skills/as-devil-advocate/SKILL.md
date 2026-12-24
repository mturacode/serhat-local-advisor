---
name: as-devil-advocate
description: Use for devil's advocate, premortem, şeytanın avukatı, stres testi. Red-team across 13 archetypes: steelman, outside view, bias audit, rival counter & BLOCK/PROCEED gate.
license: Apache-2.0
compatibility: claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.1.0"
---

# Devil's Advocate

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory — an `install.py` install records the same path in the host's rules file (CLAUDE.md / AGENTS.md), and a plugin install carries this copy with it.*

Argue the other side of the user's plan — systematically, on the record, and fairly. The plan gets an honest steelman, its own failure story written in advance, the base rate of everyone who tried the same thing, and severity-graded attacks on its load-bearing assumptions. The unanswered attacks decide the verdict mechanically. This is not "be negative": it is the cheapest point in time to discover the plan is wrong, and every protocol here exists because it catches a failure mode that generic skepticism misses.

## When to use

- The user has a plan, approach, decision or spec they are about to commit to, and asks "what could go wrong", "poke holes in this", "challenge this plan", "run a premortem", "şeytanın avukatlığını yap".
- A spec passed `spec-check`, a decision passed `decision-score`, or an ADR is drafted — and the user wants the adversarial pass before committing.
- The user is too excited: "this is perfect", "too good to be true" energy deserves a challenge session before it becomes an implementation.

Do NOT use when:

- The user must choose between named options — that is `as-decision-review` (score, then come back here to attack the winner).
- The user wants a draft's sources and claims checked — that is `as-evidence-audit`.
- The user asks for code defects in named files — that is `as-code-review`. This skill attacks plans, not code.
- There is no plan yet, only a topic — run `as-local-advisor` or `as-deep-research` first.

## Workflow

1. **Get the attack plan for this kind of plan.** Building, launching, migrating, hiring, buying, process changes, raw ideas, strategies, pricing, pitches and research claims all fail differently; attack in the order that plan type actually breaks:
   `$WB devil-plan --archetype build|launch|migrate|hire|buy|process|idea|strategy|pricing|pitch|research-claim|campaign|agency-pitch`
   Returns the attack order (e.g. a strategy dies on false-kernel and competitor-reaction first; a migration dies on rollback-path), the premortem prompts, the reference class to look up and archetype kill signals. Works before the session opens.

2. **Open the session and steelman first.** State the claim under attack and its best case honestly — an attack on a strawman is worthless:
   `$WB devil-open --claim "the plan in one sentence" --steelman "its best case, stated honestly"`

3. **Run the premortem before the challenges.** It is 12 months later and the plan has failed — write the story. This is not a mood exercise: assuming failure already happened is the only reliably proven way to get people to surface doubts they are politely withholding:
   `$WB devil-premortem --failure-story "..." --cause "..." --cause "..."`
   Concrete, past tense, named causes specific enough that someone could go check whether they are already forming. Turn each cause into a challenge (or an answer).

4. **Take the outside view.** Find the reference class — everyone who has tried something like this — and its base rate, before trusting the plan's own story:
   `$WB devil-outside --reference-class "..." --base-rate 30 --adjustment "none"`
   A base rate of 50% or worse with no argued adjustment auto-opens a SERIOUS optimism-bias challenge: "this case beats the reference class" is now an assumption under attack, not a free premise.

5. **Attack load-bearing assumptions, in archetype order, not surface details.** For each attack say what specifically breaks and what observation would defeat the attack:
   `$WB devil-challenge --assumption "..." --attack "..." --category unfounded-assumption --severity SERIOUS --defeater "..."`
   Pick the category from `references/attack-categories.md`; `FATAL` means "if this stands, the plan dies" — reserve it.

6. **Map second-order effects, audit cognitive biases, and build a rival counter-thesis.**
   - Second-order chains: `$WB devil-consequence --l1 "..." --l2 "..." --l3 "..."` (any level with no owner becomes a challenge).
   - **Cognitive bias audit (`devil-bias`)**: check for active biases (`sunk-cost`, `confirmation-bias`, `planning-fallacy`, `survivorship-bias`, `narrative-fallacy`, `local-maximum`, `authority-bias`, `scope-neglect`, `optimism-bias`, `status-quo-bias`) backed by concrete evidence from the plan and a debiasing test:
     `$WB devil-bias --bias confirmation-bias --evidence "..." --debias-test "..." --severity SERIOUS`
   - **Red-Team rival counter-thesis (`devil-counter`)**: play the smart competitor or simpler alternative — how would they beat this with half the effort?
     `$WB devil-counter --rival-strategy "..." --advantage "..." --vulnerability-exposed "..."`
   See `references/cognitive-biases.md` for bias signals and counter-thesis discipline.

7. **Answer what can be answered.** A sound rebuttal takes a challenge out of the verdict; record what it rests on (evidence, experience, constraint):
   `$WB devil-rebuttal --id C1 --rebuttal "..." --basis "evidence: ..."`
   Do not rebut to clear the count — a rebuttal that waves at the argument is worse than silence.

8. **Let the gate decide, with kill criteria.** Name the observable signal that would falsify the plan later — pre-committed, before enthusiasm returns:
   `$WB devil-verdict --kill-criterion "..." --kill-criterion "..."`
   `BLOCK` while a FATAL challenge stands (exit 2); `PROCEED_WITH_GUARDS` while a SERIOUS one does; `PROCEED` only when every attack is answered. Renders `CHALLENGE.md` with the premortem, the outside view, the consequence chains, guards and kill criteria.

9. **Feed the verdict forward.** A BLOCK goes back into the plan, not into softer wording. Guards become things to watch in delivery; kill criteria go into the ADR's rollback trigger or the spec's acceptance criteria.

## Stop rules

- Never proceed over a BLOCK — answer the FATAL challenge or change the plan.
- No verdict without a premortem on record: the session can still close (the v3.3 contract stands), but the report will carry `premortem_missing` and the next session should fix the habit.
- An attack with no defeater is dogma, not criticism; a rebuttal with no basis is theater, not an answer.
- If every challenge is answered instantly and comfortably, you challenged a strawman — go back to step 5 and find the assumption the plan actually depends on.

## Commands

| Command | Purpose |
|---|---|
| `devil-plan` | Archetype attack plan: what to attack first, premortem prompts, reference class, kill signals |
| `devil-open` | Open the session: claim under attack + honest steelman |
| `devil-premortem` | The failure story, written before the challenges |
| `devil-outside` | Reference class + base rate; auto-flags optimism bias |
| `devil-challenge` | Attack a load-bearing assumption (category, severity, defeater) |
| `devil-consequence` | L1 → L2 → L3 "and then what?" chain for a top risk |
| `devil-bias` | Evidence-backed cognitive bias audit (10 canonical biases + debiasing test) |
| `devil-counter` | Red-Team rival counter-thesis: how a smart rival or simpler approach beats this |
| `devil-rebuttal` | Answer an open challenge; a sound rebuttal exits the verdict |
| `devil-verdict` | Mechanical gate: BLOCK / PROCEED_WITH_GUARDS / PROCEED + kill criteria, renders CHALLENGE.md |

## Files

- `references/challenge-discipline.md` — the rules that make an attack fair and a verdict meaningful.
- `references/attack-categories.md` — the eight attack categories, with what evidence answers each.
- `references/premortem-protocol.md` — how to write a failure story that actually surfaces doubts.
- `references/outside-view.md` — how to pick the reference class and argue (or refuse) an adjustment.
- `references/second-order-effects.md` — the "and then what?" discipline, with worked chains.
- `references/falsification.md` — kill criteria that are observable, and the ones that are theater.
- `references/cognitive-biases.md` — evidence-backed cognitive bias audit and Red-Team rival counter-thesis discipline.
- `templates/challenge-report.md` — fillable verdict skeleton (same fields the CLI emits).
- `examples/monolith-to-microservices.md` — a real run: open, four challenges, one rebuttal, verdict.
- `examples/premortem-tool-adoption.md` — a full protocol run: plan, premortem, outside view, consequences, verdict.
