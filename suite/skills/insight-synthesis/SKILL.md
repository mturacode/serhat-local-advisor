---
name: insight-synthesis
description: Turn research/audit evidence into 1 human truth, JTBD, north-star KPI, HMWs & synthesis matrix.
---

# Insight Synthesis (stage 04, human gate)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

The stage that turns a pile of evidence into one sharp human truth and a short list of opportunities. Everything
creative after this point is judged against it, so it must be evidenced, uncomfortable and actionable.

## At a glance
| | |
|---|---|
| Inputs | `00-brief/brief.json`, `02-research/*.md` + `evidence.json`, `03-audit/findings.json` + `CX_AUDIT.md`, `01-extract/EXTRACT_SUMMARY.md` |
| Outputs | `04-insight/TRUTH.md`, `opportunities.json` (schema `schemas/opportunities.schema.json`), `evidence-matrix.csv` |
| Template | `assets/templates/TRUTH.md` (keep `<!-- cx:section -->` markers, translate headings) |
| Gate | Human approval; lint also requires truth score ≥ 5 and resolvable ids |
| Time-box | 45–60 minutes |
| Done when | `cx.mjs done <slug> insight` passes lint and the human approves |

`opportunities.json` must contain `truth`, `truthScores {undeniable, unignorable, unforgettable}` (0–2 each),
`truthEvidence` (≥ 2 ids), `jtbd`, `northStar {metric, baseline, inputs ≥ 2}`, `principles` (≥ 3), and `opportunities`
(≥ 3; each `{id O#, hmw, lens, findings ≥ 2 ids, impact H|M|L, assumption}`), plus optional `notDoing`.

## Method
1. **Evidence matrix first.** It stops you writing the truth you already wanted. Affinity-map the evidence into 6–10
   sentence-named themes with consensus, tension and gap (`references/insight-methods.md`). Write `evidence-matrix.csv`.
2. **Tension map.** Needs vs. category conventions; mark where the convention causes the fear or friction.
3. **Three candidate truths**, in the audience's voice. Score each with the U/U/U tests. Pick the highest.
   If none reaches 5, stop: write what evidence is missing and how to get it, and present that at the gate.
4. **Refine the job.** "When…, I want to…, so I can…", with functional, emotional and social dimensions. Say what changed from the brief.
5. **Opportunities.** 3–5 HMWs, MECE, scored (impact, evidence, ownability, feasibility). Link ids.
6. **North star and inputs**, with definitions and data sources.
7. **Principles**: 3–5 decision rules. **Not doing**: what we deliberately leave out and why.
8. **Write TRUTH.md** from the template and `opportunities.json`. Run the document taste gate.
9. **Gate.** `cx.mjs done <slug> insight`. Present the truth, its scores and the opportunities in ≤ 10 lines. The human runs
   `cx.mjs approve <slug> insight --by "…"` or `reject --note "…"`. Do not start concepts before approval.

## Decision rules
- A count of people carries its base ("4 / 12 katılımcı", "n = 12"); a bare count or "çoğu" fails lint in this stage.
- Strong evidence contradicts the brief's assumption → the truth follows the evidence; flag the conflict at the gate.
- Two candidates tie → pick the one with the higher Unforgettable score; it produces better concepts.
- An opportunity rests only on Low evidence → keep it only if it is also the white space; its assumption becomes a test in the plan.
- The north star cannot be measured today → keep it, add an instrumentation item for `Now` in project-plan.

## Quality bar
- **Good**: a client stakeholder reads the truth and says "evet, tam olarak bu"; every claim traces to E/CX/DF ids;
  HMWs invite several answers; principles are specific enough to reject a design.
- **Fails**: product observations posing as truths; demographic clichés; a truth with only attitudinal evidence;
  10 opportunities; principles like "be user-centric".

## Anti-patterns
- Writing the truth first and then hunting for evidence.
- Hiding contradicting evidence. Contradictions are often where the insight is.
- Quoting a user from memory. A quote followed by `[E#]` must be verbatim in that item's stored text; check with
  `node scripts/quote-check.mjs <project>` (exit 2 = a quote is not in its source).
- Trusting one coder. Two-pass coding (R8): code the evidence twice with `codebook.json`, then
  `node scripts/code-pass.mjs check <project>`; a named human records each disagreement with `record --adjudicator`,
  and agreement alone never accepts the coding.
- Personas invented from nothing. If you use archetypes, label them as hypotheses.

## Hand-off
- `concept-studio` takes the truth, principles and the top-ranked opportunities as constraints for the routes.
- `content-strategy` takes the job and principles into the mental model and voice.
- `project-plan` takes the north star, inputs, assumptions and gaps into measurement and tests.

## References
- `references/insight-methods.md`: truth examples, tests, affinity and tension mapping, HMW, scoring, principles.
- `references/code-pass.md`: two-pass coding, Jaccard agreement, the blinded adjudicator table, lint rules.
- `../house-taste/references/evidence-standard.md`, `writing-standard.md`.
- Companion (if installed): `evidence-synthesis` for a larger claim-by-source matrix.
