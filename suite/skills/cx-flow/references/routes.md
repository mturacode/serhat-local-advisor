# Routes, hand-offs and the plugin set

## One set, separate plugins

The agency's work is covered by several plugins from one marketplace (`.claude-plugin/marketplace.json`). They stay
separate so each can be installed and used alone. cx-studio is the one that knows a whole job: it routes the job and
loads the specialist each stage needs.

| Layer | Plugins | What they are for |
|---|---|---|
| Job routing and gates | `cx-studio` (cx-flow, brief-intake, house-taste, cx-jury) | Brief, route, stage gates, plan, hand-offs, critique |
| Research and insight | `cx-studio` (market-research, insight-synthesis), `customer-review-analyzer`, `cx-agency-toolkit` (voc-program-design, cx-persona-builder) | What is true about the market and the customer |
| Service and CX design | `cx-agency-toolkit` (journey-mapping, service-blueprint, cx-maturity-audit, cx-measurement-program, support-qa-scorecard, escalation-complaint-playbook, kb-deflection-writer) | Work with no screen: branch, call centre, omnichannel |
| Brand, campaign, content | `brand-and-campaign`, `cx-studio` (content-strategy for sites), `viral-80-trend`, `packaging-design-assistant` | Idea, voice, channel adaptation, packaging |
| Digital product and site | `cx-studio` (design-spec-extractor, cx-audit, concept-studio, storybook-builder, site-craft, prototype-lab, reference-reproduction, web-3d), `copy-design`, `3d-website-creator`, `web-replicate`, `chatprd-product-manager` | Sites and products |
| Film, motion, 3D | `cx-studio` (storyboard), `storyboard-family` (the six specialists, standalone), `motion-and-storyboard` (motion-spec, short-form-cut-plan), `local-video-studio`, `meshy-3d` | Board, cut plan, render |
| Decks and visuals | `cx-studio` (client-deck), `presentation-maker`, `presentations`, `diagram-generator`, `visualize` | Telling the work |
| Quality and release | `creative-qa`, `cx-studio` (cx-jury, house-taste), `cxcode-site` | Checks before anything leaves |
| Internal tooling | `productivity-hub`, `cxcode-guide` | Not client deliverables |

Where two skills do the same job, the route names one. Site jobs use cx-studio's `design-spec-extractor`,
`storyboard` and `client-deck` (they carry schemas, validators and tests); `copy-design:design-spec-extractor`,
`motion-and-storyboard:storyboard` and the presentation plugins remain for standalone use and for an editable .pptx.

## Standalone and together

Every skill works alone from a sentence or a brief: it asks only what changes the result, marks the rest as an
assumption, and writes where the user says. Inside a project the same skill reads the approved brief and the
upstream stage folders, and writes into its stage folder. Upstream work enriches a skill; it is never a condition
for running it alone.

## The hand-off

A stage hands over files, not a summary. Three things make that reliable:

1. **The stage folder** holds the deliverable under the file name `stages.json` lists. Ids are stable across stages
   (`E12` evidence, `CX-07` finding, `O2` opportunity, `SH03` shot) and lint resolves every one that is cited.
2. **`handoffs/<stage>.json`**, written by `cx.mjs done`: route, skill, inputs with their state, output files, checks
   with the command and PASS, FAIL or UNVERIFIED, whether a person must approve, and the next step.
3. **The deliverable states its limits**: what is a source fact, what is assumed, what is open and what was not
   verified. A person's approval, a participant or a result is never invented.

`PLAN.md` at the project root is the readable state of the job, rewritten from the manifest at every step.

## Adding a route or a stage

Edit `stages.json` only: add the stage (id, dir, skill, outputs, gate) and list it in a route with its `requires`.
A stage with no rule in `lint.mjs` gets the general hand-off check (present, not thin, no placeholder, limits stated).
Add a rule when the deliverable has a schema or a script that can judge it.
