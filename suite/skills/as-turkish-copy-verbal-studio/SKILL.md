---
name: as-turkish-copy-verbal-studio
description: Use for copywriter, verbal identity, Turkish copy, OOH headline, metin yazarı, sözlü kimlik, açıkhava başlığı. Cliché & claim linter; from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
license: Apache-2.0
compatibility: claude-desktop, cowork, claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.8.0"
---

# Turkish Copywriter & Verbal Identity Studio

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory.*

Dedicated **Copywriter Desk** protecting Karbonat's sharp Turkish verbal craft (Asperox, Egepen, Balparmak, Pizza Lazza) across fast seasonal launches and multi-writer Marka Takımları.

## Procedure

1. **Create persistent brand verbal DNA** via `$WB copy-verbal-init --brand "..." --addressing sen|siz --tone "..." --ban-cliche "..." --regulated-category none|baby-nutrition|betting|health|finance`.
2. **Lint every headline, billboard, Reels hook, or script** via `$WB copy-lint --brand "..." --format ooh|tv-reels|social|radio --copy-text "..."`.
   - Hard blocks (`COPY_REWRITE_REQUIRED`, exit 2) on OOH copy `> 7` words, generic Turkish cliché density `> 15%`, or prohibited regulated claims (baby formula, medical cure, guaranteed betting wins).

## References & Templates
- Read [references/turkish-verbal-craft.md](references/turkish-verbal-craft.md) for WARC Cannes 2026 brand coherence, OOH 7-word comprehension ceilings, and Turkish regulated-claim red lines.
- Use [templates/verbal-identity.md](templates/verbal-identity.md) to document client verbal guides.

## Stop Rules
- Never release OOH copy over 7 words or scripts with `> 15%` generic cliché filler.
