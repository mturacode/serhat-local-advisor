---
name: cx-audit
description: Live CX audit: DOM findings, heuristics, WCAG 2.2 AA, microcopy & functional/emotional/personal/collective lenses.
---

# CX Audit (stage 03)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

An observational expert audit of the live experience, built so a client's product team can act on every line.
It combines objective facts (DOM, axe-core, scripted journeys, inventory) with expert judgement through four
lenses (functional, emotional, personal, collective), and rates every finding on one severity scale.

## At a glance
| | |
|---|---|
| Inputs | `00-brief/brief.json` (journeys, KPIs, knownPains), `01-extract/<client-host>/` (screenshots, `*-dom.json`, `findings.json`), `02-research/REPUTATION.md` + `evidence.json` |
| Outputs | `03-audit/CX_AUDIT.md`, `findings.json` (≥ 8, schema `schemas/findings.schema.json`, severity integer 1–4), `inventory/` (inventory.json/csv, INVENTORY.md), `a11y/` (A11Y.md, a11y.json, focus/), `race/` (race.html, RACE.md, race-findings.draft.json), `journeys/<slug>/` |
| Template | `assets/templates/CX_AUDIT.md` (keep `<!-- cx:section -->` markers, translate headings into `brief.language`) |
| Gate | None (automatic); lint checks ids, severities, sections, and at least one finding per brief journey |
| Time-box | Scripts ~10 minutes; walkthroughs 20 minutes per journey; writing 45 minutes |
| Done when | `cx.mjs done <slug> audit` passes lint and the document taste gate passes |

## Method

### 1. Collect the facts (scripts)
```bash
P=<PLUGIN>; D=cx-projects/<slug>/03-audit; U=<client-url>; B=cx-projects/<slug>/00-brief/brief.json   # --brief: browser locale from language + market (tr → tr-TR)
node $P/skills/content-strategy/scripts/inventory.mjs $U $D/inventory --max 60          # sitemap first, BFS fallback
node $P/skills/cx-audit/scripts/a11y-scan.mjs $D/a11y $U --urls-from $D/inventory/inventory.json --max 12 --keyboard --brief $B
node $P/skills/cx-audit/scripts/responsive.mjs $D/responsive $U <key task URLs> --brief $B   # overflow + tap targets at 375/768/1280/1920
node $P/skills/cx-audit/scripts/consent-check.mjs $D/consent $U --brief $B --write $D/findings.json --journey "<journey>"   # KVKK cookie panel
node $P/skills/cx-audit/scripts/journey-race.mjs --task "<brief's main journey>" --brief cx-projects/<slug>/00-brief/brief.json --out $D/race
```
- **Competitor race first** (`references/journey-race.md`): the same task on the client and every brief competitor,
  with no journey file to write. It never types or submits; it stops at a price (VALUE) or at the first request for
  personal data (DATA_WALL). `race.html` is a side-by-side replay for the kickoff; `race-findings.draft.json` holds
  measured-only drafts. Review each one, then carry it over as a `CX-` finding citing the race screenshots.
- Read `01-extract/<client-host>/findings.json`. These are DOM facts (contrast, type, consistency): carry them over
  unchanged with their `DF-` ids, re-rating severity with `references/severity-scale.md`.
- **Cookie panel** (`references/consent-check.md`): accept, reject and preferences measured against the KVKK guide
  (colour, font, size; reject on the first layer; pre-ticked boxes; third-party requests before consent). Each GAP
  becomes a `method: measured` row citing the guide page. Never write that a site conforms; write the measured gap.
- axe rules from `A11Y.md` become `CX-` findings with category `a11y` and the WCAG criterion. Merge elements of the same rule into one finding.

### 2. Walk the journeys
Start from the race: where the client stopped is where the walkthrough looks hardest. Follow `references/journey-protocol.md`: one `journeys/<slug>.json` per brief journey, run `scripts/journey-walk.mjs`
on mobile and desktop, stop before anything irreversible. Record intent, asks, friction, emotion and evidence per step.

### 3. Evaluate through the lenses
Use `references/audit-checklist.md` (Nielsen heuristics, WCAG 2.2 AA, content, microcopy, trust, performance).
Each finding:
```json
{ "id": "CX-07", "lens": "functional", "category": "journey", "journey": "Teklif al → satın al", "step": 3,
  "title": "Fiyat, plaka ve ruhsat bilgisi girilmeden gösterilmiyor",
  "evidence": "journeys/teklif/mobile/03-plaka.png; journey.json: 9 fields before the price step; [E14]",
  "heuristic": "H7 Flexibility and efficiency", "wcag": null, "severity": 3, "frequency": "every visit",
  "confidence": "High", "recommendation": "Show an indicative price range after the vehicle model, before personal data",
  "effort": "M", "related": ["DF-04"] }
```
Severity comes from `references/severity-scale.md` (impact + frequency + persistence, with overrides). One finding per
root cause; list extra evidence in `evidence` and related ids in `related`.

### 4. Write CX_AUDIT.md
1. **Summary**: answer first. Five bullets, biggest issue first, each with ids; then the lens scorecard (0–4, one-line reason each).
2. **Journeys**: per journey a Mermaid `journey` diagram (emotion 1–5 per step) and the step table; friction metrics from journey.json.
3. **Findings by severity**: S4 → S1 table (id, severity, lens, title, evidence, recommendation, effort).
4. **Accessibility**: axe results by rule, contrast from the extractor, keyboard/focus evidence, target size, forms, reduced motion.
   State that this is an expert review plus automated scan, not a conformance certification.
5. **Content and microcopy**: from INVENTORY.md (types, depth, thin, duplicate, stale) and a microcopy sample with rewrites in the brand voice.
6. **Quick wins vs. structural**: impact × effort 2×2; quick wins become `Now` candidates for project-plan.
7. **Hand-off to insight**: the 5–8 findings most likely to point at the human truth, with a sentence each on why.

### 5. Close
Run the house-taste document gate (`taste-gate.json`), then `cx.mjs done <slug> audit`.

## Decision rules
- The DOM fact and the screenshot disagree (e.g. contrast passes but text sits on an image) → screenshot wins for the user; cite both.
- A problem appears on mobile only → it is still frequency 3 if mobile is the primary channel in the brief.
- A review theme has no matching observation → keep it as a Medium/Low finding and add a test to the plan; do not drop it.
- More than 40 findings → merge by root cause; a client cannot act on 80 rows. Keep the long list in findings.json, the top 20 in the doc.
- Login-walled journey → audit up to the wall, note it, and list what would need test credentials.

## Quality bar
- **Good**: every finding has evidence a reviewer can open in under a minute; severities are consistent with the scale;
  each brief journey has at least one finding; the summary would survive the client's product lead reading it aloud.
- **Fails**: "beauty" ratings; findings without evidence paths; everything severity 3; accessibility claimed as "compliant";
  recommendations that are restatements ("fix the form").

## Anti-patterns
- Running load tests, fuzzing forms or bypassing bot protection. This is observational. A race site that blocks automation is reported as blocked, not retried with tricks.
- Copying axe output verbatim as 30 findings. Group by rule and user impact.
- Hiding good news. Note what works; concepts should keep it.

## Hand-off
- `insight-synthesis` reads the hand-off list, journey emotions and severity-4 findings.
- `content-strategy` reads the inventory and microcopy section.
- `project-plan` reads quick wins and effort.

## References
- `references/severity-scale.md`: factors, table, overrides, mapping, worked examples.
- `references/journey-protocol.md`: walkthrough procedure and friction metrics.
- `references/audit-checklist.md`: heuristics, WCAG 2.2 AA, content, trust and performance checks.
- Evidence methods (automated, manual, assistive tech, measured) and the a11y and responsive finding
  templates: `references/evidence-methods.md`, `assets/templates/a11y-finding.md`, `assets/templates/responsive-review.md`.
  Every finding carries `method`; untestable criteria are `status: "unverified"`.
- `references/journey-race.md`: competitor race method, metrics, stop rules and how a draft becomes a finding.
- `references/consent-check.md`: R4 checks C1–C5, the KVKK guide pages, tolerances and the lint rule.
- `references/rite-test.md`: RITE test rounds (T6); `scripts/test-kit.mjs build|lint|score <project>` writes `03-audit/test-kit/` (screener, moderator guide, flow tasks with SEQ, first-click, UMUX-Lite) and lints `rite-log.json` (participant, commit, synthetic label, 20+ for quantitative claims).
- `references/task-writing.md`: participant tasks without leading (R9); `scripts/task-lint.mjs <project>` flags echoed menu/button labels, step-by-step prompts and too many questions in `ia.json` and every `tests/<name>/tasks.json`.
- Scripts: `scripts/journey-race.mjs` (competitor race, replay page), `scripts/responsive.mjs` (measured overflow and tap targets per width), `scripts/a11y-scan.mjs` (axe-core, desktop + mobile, `--keyboard` focus screenshots, `--dom` structure), `scripts/a11y-retest.mjs` (verified repair: PASS only when the target closed, nothing new, small DOM change), `scripts/journey-walk.mjs`.
- Companions (if installed): `impeccable` (`/audit`, `/critique`), `interface-review`, `graphify` (when the client shares a repo).
