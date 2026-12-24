# CX audit · {{Client}}
<!-- cx:min-words 750 -->
<!-- Observational expert audit. Every finding has an id (CX-## or the extractor's DF-##), evidence a reviewer can open,
     a severity on the 1–4 scale, and a recommendation. Severity is about the user's job, not taste. -->

| | |
|---|---|
| Scope | {{journeys}} · desktop 1440 / mobile 390 · {{date}} |
| Method | Journey walkthrough, heuristic evaluation (Nielsen 10), WCAG 2.2 AA expert review, content inventory ({{n}} URLs), DOM analysis (01-extract), reputation themes (02-research) |
| Reviewers | {{names/roles}} |
| Limits | No login, no form submission, no payment; observational only |

<!-- cx:section summary -->
## 1. Executive summary
<!-- 5 bullets, the biggest issue first, each with ids. Then the lens scorecard. -->
| Lens | Score (0–4) | Why |
|---|---|---|
| Functional | | |
| Emotional | | |
| Personal | | |
| Collective | | |

<!-- cx:section journeys -->
## 2. Journey walkthroughs
<!-- Per journey: a Mermaid journey diagram (step scores 1–5), then the step table.
```mermaid
journey
  title {{journey}}
  section {{phase}}
    {{step}}: 3: Kullanıcı
```
| # | Screen | User intent | What the UI asks | Friction | Finding ids | Screenshot |
|---|---|---|---|---|---|---|
-->

<!-- cx:section findings -->
## 3. Findings by severity
| Id | Severity | Lens | Title | Evidence | Recommendation | Effort |
|---|---|---|---|---|---|---|
<!-- Order S4 → S1. Merge duplicates: one finding per root cause. -->

<!-- cx:section accessibility -->
## 4. Accessibility (WCAG 2.2 AA expert review)
| Criterion | Result (pass / fail / partial / n.t.) | Evidence | Finding |
|---|---|---|---|
<!-- Cover at least: 1.1.1, 1.3.1, 1.4.3, 1.4.10, 1.4.11, 2.1.1, 2.4.7, 2.4.11, 2.5.8, 3.3.1, 3.3.7. State clearly: expert review, not a certification. -->

<!-- cx:section content -->
## 5. Content and microcopy
<!-- From inventory: page count by section/template, depth distribution, thin/duplicate/stale pages, missing metadata.
     Microcopy: 5–10 before/after rewrites (CTAs, errors, empty states) in the brand voice. -->

<!-- cx:section trust -->
## 6. Trust and compliance signals
<!-- Regulator/licence info, pricing transparency, data-use wording at collection, contact options, payment security cues. -->

<!-- cx:section priorities -->
## 7. Priorities: quick wins vs. structural
| | Low effort | High effort |
|---|---|---|
| High impact | Quick wins → plan "Now" | Structural → concepts |
| Low impact | Hygiene backlog | Deprioritise |

<!-- cx:section handoff -->
## 8. Hand-off to insight
<!-- The 5–8 findings most likely to point at the human truth, with one sentence each on the underlying human tension. -->
