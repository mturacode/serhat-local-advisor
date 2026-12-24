---
name: as-prompt-fixer
description: Use for messy/typo-heavy prompts, fix prompt, prompt düzelt. Extracts intent, closes gaps with stated assumptions, writes a clean brief, critiques once and routes.
license: Apache-2.0
compatibility: claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.1.0"
---

# Prompt Fixer

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory — an `install.py` install records the same path in the host's rules file (CLAUDE.md / AGENTS.md), and a plugin install carries this copy with it.*

The user writes fast and scattered: typos, missing letters, mixed Turkish/English, half sentences, thought-dumps. The goal is to catch the intent — never to judge the writing. A messy prompt that gets answered well beats a clean prompt that never runs.

This is the suite's query-understanding intake stage: understand the question first, categorize it, *then* research or answer accordingly. `load-skills` already classifies every prompt; this skill is for when the prompt itself needs repair before that classification can be trusted.

## When to use

- The message is stream-of-consciousness, typo-heavy, mixed-language, or missing its deliverable.
- The user explicitly asks to fix a prompt: "prompt düzelt", "bunu düzgün yaz", "fix this prompt".
- `load-skills` returned `understanding.needs_clarification: true` and the question would change the answer.

Do NOT use for a precise request — a clear ask needs no rewrite. Do NOT use to silently drop content: every concrete detail (numbers, names, dates, constraints) survives into the corrected brief.

## Workflow

### 1. Understand mechanically first

Run the deterministic half before interpreting:

```
$WB prompt-fix --prompt "<the raw message, verbatim>"
```

It returns `normalized_prompt`, `understanding` (intent, confidence, `skill_hint`, `advisory_mode`, `topic_hint`, `matched_patterns`), `suggested_skill`, and — when the vague-term scan fires — the single `clarifying_question` worth asking. Treat `intent=unclear` + `confidence=LOW` as the signal that interpretation, not routing, is the work.

### 2. Extract intent (read meaning, not syntax)

Fill what the classifier cannot:

- **Goal** — what does the user actually want? Mentally auto-correct typos ("arrastir" → "araştır", "yapver" → "yapıver", "bnm" → "benim"). The deliverable usually sits at the end of a thought-dump ("…investorlere gidecek" → investor-facing output).
- **Context** — which person, project, file or event is referenced? Complete from the conversation first, then the knowledge base (`$WB kb-search`), then ask.
- **Scope** — depth, format, audience. Unspecified → assume the plain-professional default and mark it.
- **Implicit expectation** — "fix this report" usually means "same content, better tone", not a rewrite from scratch.

Read `references/interpretation-rules.md` for the typo table, intent signals and the when-to-ask boundary.

### 3. Close the gaps

- Small ambiguities → **assume and proceed**: state the assumption in one line at the end ("Varsaydım: ton profesyonel — istersen basitleştiririm").
- Critical gaps only → ask, maximum the questions that change the deliverable. A gap is critical when it picks between different files/sources, different audiences (private vs client vs investor), or hard constraints (budget, deadline, compliance).
- For a pinned-down version of the question — the decision it informs, who consumes the answer — run `$WB qc-pin --question "..." --decision "..."` when the ask is non-trivial.

### 4. Write the corrected brief

Use `templates/prompt-brief.md` (GÖREV / BAĞLAM / KAPSAM / KISITLAR / ÇIKTI / BAŞARI ÖLÇÜTÜ), in the user's language, at a precision a model can execute. Preserve every concrete detail; mark uncertain parts `[not sure: tell me if you meant X]`.

### 5. Advisor pass — once, before executing

Like an advisor's second look: critique the corrected brief through a skeptic's eyes before running it. Is the goal precise? Does the output format match it? Is the success criterion measurable? Any scope bloat or one missing piece that would sink the result? Max 3 comments, most critical first — then apply them. Skip nitpicks; a second pass is not a loop.

For high-stakes briefs (client-facing, budget, irreversible), escalate the critique to `$WB devil-plan` or hand the brief to `as-devil-advocate` instead of self-reviewing.

### 6. Execute

- User asked **"fix this prompt"** → show the corrected brief, summarize the advisor note in 1-2 lines, offer to run it.
- User gave a **messy task** → build the brief silently, state the one-line understanding, and execute: route through `$WB load-skills --prompt "<corrected brief>"` and follow the brief it returns.
- If `prompt-fix` suggested an `advisory_mode`, pass it to `as-local-advisor` (`advise-intake --mode <mode>`).

## Hard rules

- Never mock or lecture the user's writing. Remove noise, keep signal.
- Multiple plausible readings → pick the most likely, mark it `[not sure: ...]`, proceed. Do not drown the user in options.
- The corrected brief is a means, not the deliverable — unless the user asked for the prompt itself.
- No invented deadlines, audiences, budgets or permissions. State assumptions; never silently upgrade scope.
