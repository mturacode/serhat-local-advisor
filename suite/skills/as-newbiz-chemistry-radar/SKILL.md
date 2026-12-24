---
name: as-newbiz-chemistry-radar
description: Use for new business, CMO outreach, chemistry meeting, door opener, sea of sameness, yeni iş geliştirme. Matches 189-award museum & blocks free spec; from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
license: Apache-2.0
compatibility: claude-desktop, cowork, claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.4.0"
---

# New Business & CMO Chemistry Radar (Karbonat Outbound Engine)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory.*

Win CMOs in **chemistry meetings before an unpaid 6-agency RFP ever exists**. Diagnoses a prospect's category *"Sea of Sameness"*, deterministically matches verified proof points from **Karbonat's 189-award Ödül Müzesi** (30 brands: 38 Felis, 24 Kristal Elma, 10 Brandverse, 2 Effie, IMA Golds), enforces a strict **Anti-Free-Spec Gate**, and outputs a crisp 1-page `CMO_DOOR_OPENER.md`.

## Procedure

1. **Scan the prospect & category cliché** with `$WB biz-scan --prospect "..." --category "..." --cmo-name "..." --rival-cliche "..." --whitespace-angle "..." --trigger-event "..."`.
2. **Match verified Karbonat proof points** via `$WB biz-proof-match --need integrated|brand-strategy|ai-production|audio-radio|social-growth|low-budget-impact --category "..."`. Never invent credentials or awards outside verified cases.
3. **Stage the 30-minute chemistry meeting** with `$WB biz-chemistry --meeting-goal "..." --provocation-question "..." --marka-takimi-pitch "..." --no-free-spec-boundary "..."`. Passing `--includes-free-creative-concepts` triggers an automatic **`FREE_SPEC_TRAP_BLOCKED`** gate (exit 2).
4. **Emit the 1-page outreach brief** with `$WB biz-door-opener` (`CMO_DOOR_OPENER.md`), ready to feed into `as-pitch-deck-craft` or `as-editorial-showcase`.

## References & Templates
- Read [references/cmo-chemistry-playbook.md](references/cmo-chemistry-playbook.md) for the Sea-of-Sameness teardown method, Karbonat's verified proof-point catalog, and Anti-Free-Spec rules.
- Use [templates/cmo-door-opener.md](templates/cmo-door-opener.md) for executive outreach notes.

## Stop Rules
- Never give away finished campaign scripts or free spec creative during an introductory chemistry meeting.
- Never cite unverified awards or fabricated client results; rely exclusively on verified Karbonat Ödül Müzesi entries.
