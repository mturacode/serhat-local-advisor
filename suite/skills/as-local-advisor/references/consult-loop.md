# Consult Loop

A deep consultation is a loop, not a single answer: research, look from several angles, attack the result, and research again if the attack stands. Every step uses an existing skill and its own gate; this page only says how they connect and when to stop.

## When to enter

Enter when the user asks for depth ("derin danismanlik", "deep research and challenge it") or the decision is expensive to reverse (R2/R3 in `as-decision-review` terms). Do not enter for a quick factual question (`as-web-search`), a hypothesis about a symptom (`--mode hypothesis`), or when the user wants a fast opinion. Say at the start that you are entering the loop and how many rounds it may take.

## Steps

1. **Pin the question.** `as-question-contract`. NEEDS_INPUT means ask the one missing thing first. A consultation on an unpinned question wastes every later step.
2. **Research.** `as-deep-research`: 3-6 sub-questions, a query budget, sources opened before they are cited, claims with verbatim quotes, gaps recorded. Use the host's tools; `references/mcp-research-tools.md` in `as-deep-research` covers connected MCP tools. A synthesis from a research tool is a lead, not a source.
3. **Perspectives.** `as-get-more-perspective` with the evidence on the table. Keep the synthesis as it comes out: UNANIMOUS_SUPPORT, SUPPORT_WITH_CONDITIONS, MAJORITY_SUPPORT_WITH_DISSENT or SPLIT_PANEL. Do not smooth a split into agreement.
4. **Draft the recommendation** from the evidence and the panel, in the answer shape of `answer-standards.md`.
5. **Attack it.** `as-devil-advocate` on that draft. The verdict is mechanical:
   - `PROCEED`: every attack answered; go to step 7.
   - `PROCEED_WITH_GUARDS`: a SERIOUS challenge stands; go to step 7 and carry the guards and kill criteria into the answer.
   - `BLOCK`: a FATAL challenge stands; go to step 6.
6. **Re-research.** Turn each standing FATAL attack (and each unanswered panel dissent) into a new sub-question, record it in the ledger, and go back to step 2 with only those questions. Change the draft recommendation if the evidence demands it; never soften the wording to get past the gate.
7. **Audit and answer.** `as-evidence-audit` on the final draft. Fix blocking issues, then answer.

## Stop rules

- **At most 2 re-research rounds** after the first pass (3 passes total). Each round must add new sources or a changed recommendation; a round that does neither ends the loop.
- **Budget:** the research query budget from step 2 applies per round. Running out is a stop signal, not a reason to loosen the gate.
- **Unresolved after the last round:** deliver the answer with the BLOCK stated at the top, the unanswered attacks listed, and the cheapest test that would settle each. Never present an unresolved BLOCK as a recommendation.
- **Cost:** paid research runs need the user's go-ahead before they start.

## What the final answer contains

1. Recommendation and confidence (or the unresolved BLOCK, first).
2. The panel's synthesis, with dissents kept visible.
3. The devil's-advocate verdict, guards and kill criteria.
4. What was verified (sources opened) and what was not.
5. How many rounds ran and what changed between them.
