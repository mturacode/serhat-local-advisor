---
name: as-idea-divergence-engine
description: Use for Goldenberg templates, bisociation, creative territories, mode collapse, özgün fikir, klişe kır. Orthogonal ideation & ESOMAR guard; from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
license: Apache-2.0
compatibility: claude-desktop, cowork, claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.6.0"
---

# Idea Divergence Engine (Goldenberg 6/16 · Koestler Bisociation · Anti-Hivemind)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory.*

Break RLHF **"Artificial Hivemind"** mode collapse and holding-company *"Sea of Sameness"* by generating genuinely orthogonal creative territories backed by **Goldenberg, Mazursky & Solomon's 6 Award-Winning Ad Templates / 16 Sub-Versions** (89% of award-winning ads vs. 2.5% control), **Koestler Bisociation**, **Verbalized Tail Sampling**, **Porter Explicit Trade-Offs**, and **ESOMAR synthetic-audience grounding**.

## Procedure

1. **Open the morphological box** with `$WB idea-box --brand "..." --brief-tension "..." --ban-cliche "..."`.
2. **Generate 3–6 isolated orthogonal seeds** via `$WB idea-seed --headline "..." --template pictorial-analogy|extreme-situation|consequences|competition|interactive-experiment|dimensionality-alteration --sub-version "..." --koestler-matrix "..." --mechanic "..." --porter-tradeoff "..." --typicality-prob 0.10`.
   - Zero-shot ungrounded demographic personas are blocked (`--synthetic-persona-claim` requires `--verbatim-grounded`).
3. **Run the Anti-Hivemind Novelty Gate** via `$WB idea-novelty` (checks pairwise Jaccard `< 0.50` and `>= 3` distinct Goldenberg templates) and emit `IDEA_TERRITORIES.md`.

## References & Templates
- Read [references/goldenberg-and-diversity.md](references/goldenberg-and-diversity.md) for the verified 6/16 Goldenberg taxonomy, Koestler Bisociation, Verbalized Tail Sampling, and ESOMAR synthetic-persona guardrails.
- Use [templates/idea-territories.md](templates/idea-territories.md) for territory cards.

## Stop Rules
- Never advance territories into pitching while `idea-novelty` returns `MODE_COLLAPSE_DETECTED` (exit 2).
- Never cite ungrounded zero-shot demographic personas as consumer validation.
