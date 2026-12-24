# Severity scale

Severity measures the cost to the **user's job**, not how ugly something looks. Rate three factors, then
read the severity from the table. Two reviewers rating the same finding should land within one point.

## Factors
| Factor | 1 | 2 | 3 |
|---|---|---|---|
| **Impact** (when it happens) | Slows or annoys | Causes errors, doubt or a detour | Blocks the job, loses money/data, or excludes a group of users |
| **Frequency** (who hits it) | Rare path or edge case | Some users on a key journey | Every user on a key journey, or every visit |
| **Persistence** (can they get past it) | Obvious workaround | Workaround needs effort or help | No workaround; they leave or call |

## Severity
Sum = impact + frequency + persistence (3–9).
| Sum | Severity | Label | Typical action |
|---|---|---|---|
| 8–9 | **4** | Critical | Fix before launch; quick win if effort is S |
| 6–7 | **3** | Major | Fix in `Now` or early `Next` |
| 4–5 | **2** | Moderate | Plan in `Next` |
| 3 | **1** | Minor | Polish backlog |
Overrides: any WCAG A/AA failure on a primary journey is at least **3**. Anything that can cause a wrong
purchase, a missed legal disclosure or a data leak is **4**.

## Mapping other sources
| Source | Mapping |
|---|---|
| Extractor `findings.json` | high → 3, medium → 2, low → 1, info → drop or 1 |
| axe-core `impact` | critical → 4 if on a primary journey else 3; serious → 3; moderate → 2; minor → 1 |
| Reviews (theme) | Use the review code's severity, capped by evidence confidence (Low confidence → at most 2) |

## Confidence
- **High**: observed directly (screenshot, DOM, journey-walk metric, axe) and reproduced on two viewports or two runs.
- **Medium**: observed once, or inferred from strong review evidence.
- **Low**: expert judgement without direct observation. Low findings can inform but not lead the summary.

## Worked examples
| Finding | I | F | P | Sum | Sev |
|---|---|---|---|---|---|
| Price changes between quote and payment on mobile | 3 | 3 | 3 | 9 | 4 |
| "Devam" button disabled with no reason given | 2 | 3 | 2 | 7 | 3 |
| Footer links below 24 px target size | 1 | 2 | 1 | 4 | 2 (but WCAG 2.5.8 AA on primary journey → 3 if in the flow) |
| Inconsistent card radius between pages | 1 | 2 | 1 | 4 | 2 → usually 1 if no user cost; do not inflate |

## Who set the severity (`severityBy`)
Record it on each finding: `person` (a named reviewer with this scale), `model`, or `rule` (axe impact, a measured
threshold). Model severity ratings agree with expert raters only moderately, so lint warns on every S3/S4 with
`severityBy: "model"`; a person re-rates it and changes the field to `person` before the deck. Rule-based severities stay
as computed; their evidence is the tool output.
