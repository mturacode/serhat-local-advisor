---
name: as-brief-deconstructor
description: Use for client brief, consumer tension, müşteri brief, brief aç, tüketici içgörüsü. Problem, tension, scope & triage; from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!
license: Apache-2.0
compatibility: claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.1.0"
---

# Brief Deconstructor (Karbonat Strategy Edition)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory.*

Great agencies never take a client brief literally. Built around Karbonat's commercial-first strategy craft, this skill refuses to let creative teams burn hours on vague "increase awareness / go viral" asks — it separates the raw client request from the **real business problem**, nails the **human/consumer tension (içgörü)**, frames a cross-channel **platform idea**, and protects the **Marka Takımı (Brand Team)** with explicit out-of-scope walls before a single concept is drawn.

## When to use

- A new client brief, campaign brief, or pitch RFP arrives and needs strategic sharp-shooting before creative kickoff ("müşteri brief'ini çöz", "tüketici içgörüsü çıkar", "platform fikri kur").
- A brief asks for deliverables ("make 3 reels and a TV spot") without naming the commercial KPI or behavioral barrier.

## Workflow

1. **Separate client ask from real commercial problem (`brief-open`).**
   ```bash
   $WB brief-open --client "Fakir" --brand "Fakir Hausgeräte" --category electronics \
     --raw-brief "Anneler Günü için duygusal ve viral bir reklam filmi istiyoruz" \
     --business-problem "Defend premium small-appliance consideration in Q2 gift season without discounting" \
     --kpi "Gift-season branded search +20% and sell-out velocity"
   ```
   Clichés like "go viral" or "increase awareness" are mechanically flagged.

2. **Pin the consumer tension & cross-channel platform idea (`brief-tension`).**
   ```bash
   $WB brief-tension \
     --human-truth "Every child's first spoken word in life is 'anne', yet adulthood reduces mom to daily chores" \
     --brand-truth "Fakir has quietly lived inside Turkish family homes across generations" \
     --consumer-tension "People feel guilt over cliché Mother's Day ads that celebrate housework instead of maternal love" \
     --platform-idea "İlk Kelimemiz, Annemiz — celebrate emotional memory rather than appliances"
   ```

3. **Lock Marka Takımı scope & out-of-scope boundaries (`brief-scope`).**
   ```bash
   $WB brief-scope --deliverable "Hero 45s film + 15s cutdowns + social KV set" \
     --channel ATL --channel digital --channel social --channel ai-video \
     --brand-team "Team Alpha" --retainer-fit in-retainer \
     --out-of-scope "No bespoke retail POS adaptations or extra language dubs without project fee"
   ```

4. **Run the mechanical creative-readiness gate (`brief-check`).**
   `READY_FOR_CREATIVE` (`PASS`) renders `CREATIVE_BRIEF.md` and hands off to `as-creative-director-review`. Missing KPI, tension, scope, or out-of-scope returns `NEEDS_CLIENT_PUSHBACK` (`FAIL`, exit 2).

5. **Triage messy client revision feedback (`brief-feedback-triage`).**
   Run `$WB brief-feedback-triage --client "..." --feedback "..."` to split chaotic client notes into Valid Strategic Fixes, Peer-Reviewed Neuro/Cognitive-Bias Pushbacks (Wear-Out Illusion, IKEA Effect, Conceptual Closure, Curse of Knowledge), or Scope Creep Addenda (`FEEDBACK_TRIAGE.md`).

## Stop rules

- Never brief Creative on `NEEDS_CLIENT_PUSHBACK` — push back on the client first.
- Never allow a brief into production without explicit `--out-of-scope` lines protecting the retainer.

## Commands

| Command | Purpose |
|---|---|
| `brief-open` | Separate raw client ask from commercial problem; flag brief clichés |
| `brief-tension` | Pin human truth, brand truth, consumer tension (içgörü) and platform idea |
| `brief-scope` | Assign Marka Takımı deliverables, channels, retainer fit and out-of-scope walls |
| `brief-check` | Mechanical `READY_FOR_CREATIVE` / `NEEDS_CLIENT_PUSHBACK` gate → `CREATIVE_BRIEF.md` |

## References

- `references/karbonat-brief-craft.md` — Commercial-first brief deconstruction, tension vs. observation, and scope hygiene.
- `templates/creative-brief.md` — Fillable brief skeleton matching `CREATIVE_BRIEF.md`.
- `examples/mothers-day-brief.md` — Real CLI run from raw ask to `READY_FOR_CREATIVE`.
