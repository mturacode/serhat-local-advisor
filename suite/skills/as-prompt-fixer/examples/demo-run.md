# Demo run — messy investor brief

## Input (verbatim, typo-heavy TR/EN mix)

```
bnm bi rapor lazim q3 satislarimiz iyi gitmemis, investorlere gidecek kisa bi sey, rugar
```

## Step 1 — mechanical understanding

```
$WB prompt-fix --prompt "bnm bi rapor lazim q3 satislarimiz iyi gitmemis, investorlere gidecek kisa bi sey, rugar"
```

```json
{
  "status": "OK",
  "original": "bnm bi rapor lazim q3 satislarimiz iyi gitmemis, investorlere gidecek kisa bi sey, rugar",
  "normalized_prompt": "bnm bi rapor lazim q3 satislarimiz iyi gitmemis, investorlere gidecek kisa bi sey, rugar",
  "understanding": {
    "intent": "deliverable",
    "intent_means": "produce a structured document from logged facts",
    "confidence": "MEDIUM",
    "skill_hint": "as-artifact-studio",
    "advisory_mode": null,
    "topic_hint": ["rapor", "lazim", "satislarimiz", "gitmemis", "investorlere", "gidecek"],
    "matched_patterns": ["rapor"],
    "needs_clarification": false,
    "clarifying_question": null,
    "runner_up": []
  },
  "suggested_skill": "as-artifact-studio",
  "suggested_advisory_mode": null,
  "next_step": "load the as-artifact-studio brief and follow it; if needs_clarification is true, ask clarifying_question first — one question, then proceed with stated assumptions"
}
```

## Step 2 — interpretation (what the classifier cannot see)

- **Goal**: a short Q3 sales report — the deliverable sits at the end ("investorlere gidecek").
- **Context**: "satislarimiz iyi gitmemis" → the report must lead with the miss, not bury it.
- **Audience hint**: "investorlere" → professional-plain, numbers forward, no internal jargon.
- **Critical gap**: which sales figures? → the ONE question worth asking: "Q3 realised revenue vs target — send the numbers or should I pull them from a file?"

## Step 3 — corrected brief (silently, then execute)

```
GÖREV / TASK: Q3 sales performance brief for investors — lead with the miss vs target.
BAĞLAM / CONTEXT: Q3 sales underperformed; audience is investors.
KAPSAM / SCOPE: revenue vs target, top 3 drivers of the miss, next-quarter recovery plan.
KISITLAR / CONSTRAINTS: short (1 page), professional-plain TR, no internal jargon.
ÇIKTI / OUTPUT: investor-facing brief.
BAŞARI ÖLÇÜTÜ / SUCCESS CRITERIA: a partner can state the miss and its cause in one sentence.
```

Advisor pass: one comment — "recovery plan is scope creep for a status brief; cut or mark optional" → applied.

## Step 4 — execute

```
$WB load-skills --prompt "Q3 sales performance brief for investors, short, lead with the miss vs target"
```

Routes to `as-artifact-studio` (deliverable) — brief filled from `templates/technical-report.md`, numbers only from logged findings.
