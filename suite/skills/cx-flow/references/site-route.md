# Site route (digital product or site)

The default route. Fourteen stages, eleven core and three optional; each belongs to one skill and writes into its own folder.

```
00 brief ─┬─ 01 extract ── 03 audit ─┐
          └─ 02 research ────────────┴─ 04 insight ⏸ ── 05 concepts ⏸ ─┬─ 06 system ─┐
                                                                       └─ 07 content ┴─ 08 plan ── 09 deck ⏸
          01 extract ┄┄ 01b reproduce (optional)       05 concepts ┄┄ 05b craft ⏸ (optional)
                                                       05 concepts ┄┄ 05c storyboard ⏸ (optional)
⏸ = human approval gate   ┄┄ = optional, never blocks the core flow
```

| Stage | Skill | Movement |
|---|---|---|
| 00-brief ⏸ | brief-intake | Immerse |
| 01-extract | design-spec-extractor | Immerse |
| 01b-reproduce (optional) | reference-reproduction | Immerse |
| 02-research | market-research | Immerse |
| 03-audit | cx-audit | Diagnose |
| 04-insight ⏸ | insight-synthesis | Truth |
| 04b-frame ⏸ | concept-studio + content-strategy | Truth |
| 05-concepts ⏸ | concept-studio | Prove |
| 05b-craft ⏸ (optional) | site-craft + cx-jury | Prove |
| 05c-storyboard ⏸ (optional) | storyboard | Prove |
| 06-system | storybook-builder | System |
| 07-content | content-strategy | System |
| 08-plan | project-plan | Tell |
| 09-deck ⏸ | client-deck | Tell |

The house-taste skill runs at the end of every visual stage (05, 06, 09) and at the plan stage.
Read `house-taste/references/house-method.md` once at the start of a project.

## Optional stages

Optional stages are not created by `init`; `next` lists them under `optional:` once their prerequisite is
done, and `start` creates the folder. Offer them, do not run them unasked:
- **01b-reproduce** when the client wants a faithful recreation of a reference (their own site, a campaign
  page, a 3D or motion piece). Lint gate: `register.json` clean at delivery, `REPRODUCTION.md` states what was
  not seen or tested.
- **05b-craft** when a chosen concept should become an award-level live prototype. Lint gate: a DESIGN.md anchor
  citing evidence, at least two jury passes, the final one by the independent `cx-jury-critic`.
- **05c-storyboard** when the chosen concept needs a film, launch video, social spot or motion piece. Lint gate:
  `validate.mjs` clean, `meta.anchor` resolving to TRUTH.md, O#, [E#] or CX-NN, `meta.concept` matching the
  selection, exports not older than storyboard.json, STORYBOARD.md stating what is unverified. The deck can embed
  `exports/storyboard.md` as a Proof slide.

## Modes

- **Full flow (pitch or project)**: all stages.
- **Quick pitch**: 00 → 01 → 04 (lightweight) → 05 (two routes) → 09. Skip 02, 03, 06–08 with `--force` and a logged reason.
- **Award prototype**: 00 → 02 → 03 → 04 → 05 → 05b. Benchmark the result against competitors with `cx-jury`.
- **System only**: 00 → 01 → 06 from an existing site's tokens.
- **Content only**: 00 → 03 (inventory part) → 07 → 08.

## Project layout

```
cx-projects/<slug>/
  manifest.json  DECISIONS.md
  00-brief/      brief.json BRIEF.md agency.json
  01-extract/    <host>/… (one folder per captured site)  EXTRACT_SUMMARY.md
  02-research/   MARKET.md COMPETITORS.md REPUTATION.md evidence.json
  03-audit/      CX_AUDIT.md findings.json inventory/
  04-insight/    TRUTH.md opportunities.json
  04b-frame/     flows.json FLOWS.md SCREENS.md ia.json tree-test/
  05-concepts/   CONCEPTS.md selection.json A-evolve/ B-elevate/ C-disrupt/
  06-system/     storybook/ STORYBOOK.md check-report.json
  07-content/    CONTENT_STRATEGY.md MENTAL_MODEL.md IA.md content-model.json
  08-plan/       PROJECT_PLAN.md plan.json MEASUREMENT.md
  09-deck/       deck/index.html DECK_NOTES.md
```
