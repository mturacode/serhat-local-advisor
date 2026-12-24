# Answer Standards for Advisory Output

An advisory answer is a deliverable. It must survive being read a week later, out of context, by someone who was not in the conversation.

Before delivering, run `advise-check --draft <file>`: it mechanically lints the draft against this standard — verdict presence (hypothesis mode), command-shaped deciding evidence, a confidence label, the verified/unverified note, calibrated wording and citation anchors. Blocking issues must be fixed; warnings are read before sending. The lint checks shape, never truth.

## Required structure

1. **Recommendation first.** One paragraph, unambiguous: "Do X, because Y, unless Z." If you cannot write this paragraph, you do not have an answer yet.
2. **Options considered.** Each option gets: what it is, its strongest genuine advantage, and its real cost. Two options maximum for simple questions; three for architecture. More options than that signals you have not pruned.
3. **Trade-offs that drove the recommendation.** Name the forces (latency vs. consistency, speed vs. debt, buy vs. build). The reader must be able to disagree with your weighting, not your facts.
4. **Risks and mitigations.** Top 2-3 risks only. Every risk carries a mitigation or an explicit "accepted".
5. **Reversibility.** State how expensive it is to undo the recommendation (align with the R0-R3 classes used by `as-decision-review`), and the point of no return.
6. **What to verify next.** The assumptions that, if false, collapse the recommendation, and how to test each one cheaply.

## Hypothesis review shape (`--mode hypothesis`)

When the user brings a theory ("I think X causes Y, not sure"), the six-part structure above is the wrong order. Use this one; options and the R0-R3 line are optional, kept only when a real choice exists.

1. **Verdict.** Right / partly right / wrong, in one sentence, with a confidence label. Say what in the user's theory holds and what does not.
2. **The deciding evidence.** The single log line, command output or config value that confirms or refutes the theory, how to get it, and what each outcome means. Give it as a command, not as a question.
3. **Checks.** Two or three cheap commands, each with what a result would prove.
4. **Fix.** The immediate fix and the lasting fix. If the cause is a process habit (for example building as root), name it and the change.
5. **What the theory missed.** The neighbouring risk the user did not ask about but will hit next (a second process, a port clash, a version gap).
6. **Verified / unverified.** Which statements rest on an opened source and which on general experience. Never cite a URL not opened this session.

## Confidence labels

End the answer with a confidence label and its justification:

- **High** — grounded in verified sources or the user's own stated facts, and you have seen this pattern work at this scale.
- **Medium** — grounded in general experience; scale, stack or team specifics unverified.
- **Low** — materially depends on unverified assumptions; the answer is a hypothesis, not advice.

State plainly what evidence would move the confidence up. Never use "High" to mean "I feel good about this".

## Language rules

- Concrete nouns and numbers over abstractions: "p99 under 200 ms", not "fast enough".
- No filler best-practice paragraphs (version control, tests, monitoring) unless the user asked about exactly that.
- Calibrated wording. Avoid "always", "never", "guaranteed", "the best". The as-evidence-audit skill flags these patterns in research deliverables; advisory answers hold themselves to the same bar.
- Name the trade-off you are rejecting. "We are choosing velocity over consistency here, and that is wrong if X" is a sentence worth writing.

## Sourcing inside advice

- Facts that could differ across versions, vendors or scale points (benchmarks, limits, prices, support policies) must be verified (`as-web-search`, `as-deep-research`) or labeled `assumption — verify`.
- The user's own statements are primary evidence. Quote their constraints back when the recommendation depends on them.
- Never cite a URL you have not opened this session.
