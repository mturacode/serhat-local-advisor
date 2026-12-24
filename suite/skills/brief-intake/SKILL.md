---
name: brief-intake
description: Structured agency brief intake (digital, film, campaign, service) -> brief.json, BRIEF.md & route selection.
---

# Brief Intake (stage 00, human gate)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

The brief is the contract every later stage reads. A vague brief produces a generic audit, a generic truth
and generic concepts; a sharp one makes the rest of the flow almost mechanical. Act like an engagement lead:
extract first, ask little, make the goal testable. The first thing a brief settles is **what kind of work this is**,
because that picks the route (`cx-flow/references/stages.json`): not every job is a website.

## At a glance
| | |
|---|---|
| Inputs | Anything the user has: chat, RFP, email, meeting notes, brand book, a script, a URL |
| Outputs | `00-brief/brief.json` (schema `schemas/brief.schema.json`), `00-brief/BRIEF.md`, `00-brief/agency.json` |
| Template | `assets/templates/BRIEF.md` (keep every `<!-- cx:section -->` marker; translate headings into `brief.language`) |
| Examples | `assets/brief.example.json` (site), `assets/brief.film.example.json`, `assets/brief.campaign.example.json`, `assets/brief.service.example.json` (all fictional) |
| Gate | Human approval: `cx.mjs approve <slug> brief --by "<name>"` |
| Time-box | 20 minutes of agent time, one round of questions |
| Done when | `cx.mjs done <slug> brief` passes lint and `references/brief-quality.md` scores ≥ 12/16 |

## Method

1. **Name the job.** From what the client will receive, set `job.type` and `job.deliverable`:

   | `job.type` | The client receives | The brief must also carry |
   |---|---|---|
   | `site` | A site or digital product experience | `client.url`, `sites{client, competitors}`, `scope.journeys` |
   | `film` | A film, animation, interactive brand experience or 3D product film | `production{format, durationSec, aspectRatio, channels, productionRoute}`; other cuts in `versions`; `cta`, `fixedWording`, `assets[].rights` when known |
   | `campaign` | A campaign idea and content across channels | `scope.channels`; `production` (master duration and ratio, other cuts in `versions`) when a film is among the deliverables |
   | `service` | A journey, blueprint or measurement programme for a service | `scope.journeys`, `scope.touchpoints` |
   | `packaging` | Packaging routes for a range | the range in `scope.deliverables` |

   For film and campaign work also set `scope.destination`: where the call to action leads (a shelf, a phone number, a
   page), or `"none"`. A KPI that needs a click cannot stand on a job with no destination; lint refuses it.
   If the request holds two kinds of work (a campaign and its film), the larger one is the job and the other is a
   stage on its route; two unrelated deliverables are two projects. If the kind is unclear, that is the first question.
2. **Set up.** If `cx-projects/<slug>/manifest.json` is missing, run
   `node <cx-flow>/scripts/cx.mjs init <slug> --client "<name>" --route <job.type>` (add `--url <url>` for a site job).
   Copy `cx-flow/assets/agency.example.json` to `00-brief/agency.json` if absent.
3. **Extract.** Read everything provided. Fill every field you can. Mark a guessed pain or assumption by writing it
   as an object with `"inferred": true` (`{text, inferred}`), or list the guess in `assumptions`. For a site job, open the client URL to infer sector, market, language and
   main journeys. For other jobs do not ask for a URL the work does not need.
4. **Find the gaps.** Score the draft with `references/brief-quality.md`. Every criterion at 0 or 1 is a candidate question.
5. **Ask once.** One message, at most 5 questions, ordered by impact on the flow: the kind of work if unclear, KPI and
   baseline, then what the route needs (journeys and competitors; or duration, channels and rights; or touchpoints),
   constraints, stakeholders. Offer a proposed answer for each ("Önerim: … Doğru mu?") so the
   user can confirm instead of write. Never ask for what you can infer. When nobody is there to answer (a batch run, an example job), write each question
   with its proposed answer into `openQuestions`, proceed on the proposals as assumptions, and leave the gate to a person.
6. **Write brief.json** against the schema. Always required: `client.name`, `language`, `goal{business, northStarKpi}`,
   `audience.primary`, `jtbd`, `scope.deliverables`, `constraints`, plus the row of the table above for the job type
   (lint enforces it; the schema is `<PLUGIN>/schemas/brief.schema.json`). An assumption is a string or
   `{text, confirmedBy, how, by, inferred}`; use the object whenever a role can confirm it. A known pain is a string or
   `{text, inferred}`. Recommended: `stakeholders` (role required), `assumptions`, `openQuestions`, `knownPains`, `mustKeep`, `sites.inspiration[].why`.
7. **Write BRIEF.md** from the template: one page a client signs. Problem in 3 sentences with evidence, who, the job,
   success, scope and out-of-scope, what the work is compared with and why, constraints and must-keeps (for a film:
   duration, ratio, channels, exact wording, rights), assumptions, open questions.
8. **Close.** `cx.mjs done <slug> brief`. Show BRIEF.md and the rubric score in ≤ 10 lines and ask for approval.

### Decision rules
- A name is unknown? Write the role and leave the name out; a table cell reads "role only". Evidence is missing?
  Say whose statement it is ("müşterinin talebindeki ifade") instead of inventing a source.
- No KPI baseline? Write the KPI anyway and put "baseline to confirm with <role> by <date>" in `assumptions`. Do not block.
- Stakeholders disagree on the goal? That is an `openQuestion` and the gate stays closed until resolved.
- More than 3 journeys requested? Keep 3 in scope, move the rest to `outOfScope` with a reason. Depth beats coverage.
- Competitors are only same-sector names? Add the substitute the user actually uses (aggregator, phone, branch, doing nothing).
- For a stakeholder workshop, use `references/stakeholder-interview.md`.

## Quality bar
- **Good**: a stranger could run the next stages of the route from brief.json alone; the KPI could be pulled from a dashboard; the JTBD
  names a situation; every inspiration site has a `why`; assumptions name who confirms them.
- **Fails**: "improve UX" goals, feature-shaped JTBDs, competitor lists copied from a sector ranking, missing language,
  TODO in required fields, questions the URL already answered, a URL or competitor site invented for a job that has none.

## Anti-patterns
- An interrogation of 15 questions before doing any work.
- Copying the RFP's wording as the goal. RFPs describe outputs; the brief states outcomes.
- Inventing a baseline number. Unknown is fine; invented is not.

## Hand-off
- Site: `design-spec-extractor` reads `sites.*`; `market-research` reads `client.sector`, `client.market`, `sites.competitors`;
  `cx-audit` reads `scope.journeys` and `knownPains`; `project-plan` reads `constraints.deadline` and `stakeholders`.
- Film: `storyboard` reads `production.*`, `audience`, `jtbd` and `constraints`; its own intake sheet is filled from them.
- Campaign: `brand-and-campaign:campaign-concept` reads `goal`, `audience`, `scope.channels`. Service:
  `cx-agency-toolkit:journey-mapping` reads `scope.journeys`, `scope.touchpoints`, `knownPains`.

## References
- `references/brief-quality.md`: scoring rubric and weak→strong rewrites.
- `references/stakeholder-interview.md`: kickoff interview guide (Turkish questions).
- `../house-taste/references/writing-standard.md`: how BRIEF.md should read.
