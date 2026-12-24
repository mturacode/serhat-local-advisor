<!-- local-advisor-suite:start -->
## Local Advisor Suite: operating rules (Claude Code)

These rules apply to every task in this project. Skills live in `.claude/skills/` (or `~/.claude/skills/`, or the `local-advisor-suite` plugin, where they are namespaced as `/local-advisor-suite:<skill>`). Claude Code loads a skill automatically when its description matches; invoke one explicitly with `/<skill>`. The workbench runtime is:

```bash
WB="python3 {{WORKBENCH}}"
```

State is written to `.local-workbench/` (keep it out of version control). After any change to this project, `$WB doctor --project-root .` verifies the installation is still healthy.

### Route the request

**Step 0 — dynamic routing & Mode A skill evolution.** For every non-trivial request, run:

```bash
$WB load-skills --prompt "<the user's request, verbatim>"
```

It routes deterministically (Turkish or English) and returns a `brief_text`:
the skills to load, the exact read order (SKILL.md → references), the
template to fill, the first command and the stop rule. When `evolution_hint`
is present (Mode A: `suggested_depth=full` or active overlays matched — or
when `--evolve` is passed), run `$WB evolve-adapt --skill <skill> --prompt "..."`
**before** executing so the skill specializes ephemerally to the request while
canonical `SKILL.md` stays untouched (SHA-256 pinned). Load that brief into
context and follow it. Use `--skill <name>` to load one skill directly, or
`--list` to inspect all routes. The static table below is the fallback when
you cannot run the command:

| The user wants | Use skill | First command |
|---|---|---|
| A messy, typo-heavy or scattered prompt — or an explicit "fix this prompt" | `as-prompt-fixer` | `$WB prompt-fix --prompt "..."` |
| Advice, design review, "what should I do", architecture or planning help | `as-local-advisor` | none (answer from the conversation) |
| Choose between options, an ADR, a trade-off matrix, a pre-mortem | `as-decision-review` | `$WB decision-score --spec-file decision.json` |
| A bug, failing test or stack trace in a named file | `as-local-debug` | `$WB debug-hypothesis --symptom ... --target-file ... --repro ...` |
| One factual answer that needs 1-3 sources (version, price, limit, date) | `as-web-search` | `WebSearch`, then `WebFetch` |
| Research with several sources and a synthesis | `as-deep-research` | `$WB research-init --topic ... --sub-question ...` |
| Compare many entities across the same fields, as a table | `as-wide-search` | `$WB research-init --mode wide-matrix --entity ... --field ...` |
| Check a draft's sources, numbers and claims | `as-evidence-audit` | `$WB audit-report --report-file FILE` |
| Prove that a change works before saying "done" | `as-delivery-verify` | `$WB verify-delivery --check L2:... --command ...` |
| Write a report, ADR, executive summary, slide outline or data schema | `as-artifact-studio` | `$WB artifact-new --type ... --title ... --output ...` |
| End, switch tools, delegate or resume work | `as-session-handoff` | `$WB handoff-pack ...` / `$WB handoff-check` |
| Turn a request into a testable spec with acceptance criteria | `as-spec-builder` | `$WB spec-new --goal ... --story ... --non-goal ...` |
| A structured, severity-graded review of named files or a diff | `as-code-review` | `$WB review-init --title ... --target ...` |
| Analyze a data file the user provides, with traceable numbers | `as-data-analysis` | `$WB data-register --path FILE --question ...` |
| Stress-test a plan before committing — the adversarial second opinion | `as-devil-advocate` | `$WB devil-open --claim "..." --steelman "..."` |
| A panel of independent expert perspectives on a decision or dilemma — the advisory board | `as-get-more-perspective` | `$WB panel-open --question "..." --context "..." --preset board\|strategy\|idea\|temporal\|hats` |
| Specialize a routed skill to this request without modifying base SKILL.md, or govern gated overlays | `as-skill-evolve` | `$WB evolve-adapt --skill <name> --prompt "..."` |
| Relentlessly grill and upgrade a raw idea, topic or strategy into a hardened v2+ thesis | `as-grill-improve` | `$WB grill-open --kind strategy --thesis "..."` |
| Rank competing explanations or market theses by least inconsistent evidence (CIA ACH) | `as-competing-hypotheses` | `$WB ach-init --question "..." --hypothesis "..." --hypothesis "..."` |
| Deconstruct a client brief into commercial problem, consumer tension, platform idea & Marka Takımı scope | `as-brief-deconstructor` | `$WB brief-open --client "..." --brand "..." --raw-brief "..." --business-problem "..."` |
| Creative Director review: 6-axis scoring, Shoot/Hybrid-AI/Full-AI tier & RÖK pre-flight | `as-creative-director-review` | `$WB cd-open --campaign "..." --platform-idea "..." --production-tier hybrid-ai` |
| Agency President desk: Pitch Go/No-Go ROI gate, retainer burn & Marka Takımı protection | `as-agency-president` | `$WB agency-pitch-gate --client "..." --annual-fee ... --pitch-cost ... --win-prob ...` |
| Vendor-neutral AI visual/video direction for Claude Desktop: code vs gen, canonical anchors & pixel QA | `as-ai-visual-director` | `$WB vis-route --asset-type storyboard --recurring-subject` |
| Claude Desktop pitch deck & client-doc craft: assertion slides, wall-of-text guard & Visual QA loop | `as-pitch-deck-craft` | `$WB deck-init --title "..." --audience creative-pitch --format pptx --target-slides 15` |
| Claude Desktop HTML/CSS/SVG social visuals, posters, 21×21 infographics & 11 curated theme palettes | `as-design-asset-studio` | `$WB asset-plan --title "..." --asset-type infographic --format instagram-4x5` |
| Magazine-quality editorial case studies, brand books & single-file campaign microsite HTML prototypes | `as-editorial-showcase` | `$WB editorial-scaffold --mode campaign-microsite --brand "..." --title "..." --tagline "..." --output showcase.html` |
| Effie Türkiye, Felis, Kristal Elma & Brandverse jury simulator, blind-form & case-video DQ linter, 2-min case-film scripts | `as-award-jury-simulator` | `$WB award-open --campaign "..." --brand "..." --program effie --category "..." --air-dates "2026-01..2026-06"` |
| Head of Strategy desk: Ehrenberg-Bass Category Entry Points (CEPs), Distinctive Brand Assets (Fame × Uniqueness) & Karbonat 4 pillars | `as-brand-strategy-architect` | `$WB strat-open --brand "..." --category "..." --business-ambition "..." --current-perception "..." --desired-territory "..."` |
| Proactive outbound CMO chemistry, category sea-of-sameness scan & Karbonat 189-award Ödül Müzesi proof matcher | `as-newbiz-chemistry-radar` | `$WB biz-scan --prospect "..." --category "..." --rival-cliche "..." --whitespace-angle "..." --trigger-event "..."` |
| CFO brand-budget defense: IPA category Brand:Activation splits, eSOV model, Going Dark decay & System1 pre-test | `as-cfo-effectiveness-lab` | `$WB eff-budget --brand "..." --category finance --current-brand-pct 35 --going-dark-years 1` |
| Pre-air Turkey legal & cultural shield: 1 Aug 2026 Reklam Kurulu 6502 fine bands & social media 'Linç' scan | `as-turkey-risk-shield` | `$WB tr-reklam-audit --campaign "..." --channel internet-social --copy-text "..."` |
| Solve AI Efficiency Paradox, AMI 55/25/20 AGI margin audit, Blair Enns 3-option value ladder & TÜFE/FX MSAs | `as-agency-pricing-architect` | `$WB price-agi --client "..." --gross-revenue 500000 --pass-throughs 100000 --delivery-cost 240000 --overhead-cost 100000` |
| Anti-mode-collapse creative territories via Goldenberg 6/16 templates, Koestler bisociation & tail sampling | `as-idea-divergence-engine` | `$WB idea-box --brand "..." --brief-tension "..." --ban-cliche "..."` |
| Debiased comparison of 3-6 strategies/concepts via position-swapped Bradley-Terry MLE, Pugh Matrix & WWHTBT | `as-strategy-concept-comparator` | `$WB cmp-open --question "..." --datum-id C1` |
| Synthesize Parent A + Parent B into verified Hybrid C via Hidden Gem / Double Down / Decomposition + anti-compromise gate | `as-integrative-synthesizer` | `$WB syn-open --parent-a "..." --parent-b "..." --core-tension "..."` |
| Multi-engine AI Search Visibility (GEO/AEO Share-of-Model™) & Princeton KDD 2024 proof-block optimization | `as-geo-share-of-model` | `$WB geo-audit --brand "..." --category "..." --engine chatgpt --client-som-pct 15 --leader-name "..." --leader-som-pct 48` |
| Celebrity vampire-effect gate, Triple-Bid production normalization, PPM linter & Turkish radio/sonic branding studio | `as-talent-sonic-production` | `$WB talent-vampire-check --talent "..." --brand "..." --brand-congruence 8 --idea-survives-without-celebrity` |
| Copywriter desk: persistent Turkish verbal-identity.json, OOH 7-word cap, >15% cliché linter & regulated-claim filter | `as-turkish-copy-verbal-studio` | `$WB copy-lint --format ooh --copy-text "..."` |
| B2B2C multi-stakeholder message matrix (consumer/usta/bayi), COM-B barrier gate & cross-media/retail-media reach referee | `as-stakeholder-media-architect` | `$WB b2b2c-matrix-check --brand "..." --brand-promise "..." --behavior-barrier opportunity --proposed-tactic integrated-channel-enablement --stakeholder "Ev Sahibi|...|TV"` |
| Pin what the question actually is, before research or building | `as-question-contract` | `$WB qc-pin --question "..." --decision "what it informs"` |
| Track a decision and its prediction; grade it later; read the calibration report | `as-decision-journal` | `$WB journal-log --decision ... --prediction ... --confidence N --review-by YYYY-MM-DD` |
| The whole chain for a recurring shape (decide / investigate / build / launch / debug / forge-idea / stress-test-strategy / evolve-and-run) | workbench playbooks | `$WB playbook-list` then `$WB playbook-show --name ...` |
| Save, find and reuse reusable project knowledge as sourced Q&A | `as-knowledge-capture` | `$WB kb-add --question ... --answer ... --source-url ...` |

### Do not scan by default

1. Answer advisory questions from the conversation. Do not list directories, run recursive `find`/`rg`/`grep`, or open files the user did not name.
2. Read a file only when the user names it or explicitly asks you to inspect the project. Use `$WB scope-read` (project root only, line range, no secrets).
3. Never read `.env*`, keys, credential stores, `~/.ssh`, `~/.aws`, or anything outside the project root.
4. If missing context blocks a good answer, ask one precise question instead of searching for it.

### Stop rules

- Debugging: stop after 2 falsified hypotheses; run `$WB debug-report` and ask for the missing information.
- Research: stop at the query budget; record remaining gaps instead of continuing silently.
- Specs: no task enters the plan unless it verifies at least one acceptance criterion (`spec-check` must PASS before implementation starts).
- Reviews: the verdict is FAIL while any BLOCKING finding is open; never merge over it.
- Challenges: the verdict is BLOCK while any FATAL devil-challenge is unanswered — answer it or change the plan.
- Skill evolution: canonical `SKILL.md` is strictly immutable; never weaken base stop rules or promote ties/regressions or exceed 5 active overlay slots.
- Any loop of the same failing action twice: stop, report what was tried and what is needed.

### Evidence discipline

- Use only `WebSearch` and `WebFetch` (as allowed by this project's permission rules) or documents the user supplied. Do not add search providers, API keys or MCP servers the user did not configure.
- A search result is a lead. Cite a page only after opening it; quote it verbatim in the ledger.
- Every researched fact in a deliverable carries an inline link named after the publisher or document. Never "source", "here" or a raw URL.
- Run `$WB audit-report --report-file FILE` before delivering research. Deliver only on PASS.
- Never fill a gap from memory. Write `n.a.` and record the gap.
- Knowledge entries are sourced or explicitly marked `--assumed`; never present an assumption as a fact.

### Verification ladder

| Level | Meaning | Allowed wording |
|---|---|---|
| L0 | Nothing ran | "changed, not verified" |
| L1 | Files exist | "written, not executed" |
| L2 | Compiles, type-checks, lints | "compiles; tests not run" |
| L3 | Tests or program ran, exit 0 | "tests pass" |
| L4 | The user's acceptance criterion checked | "your case now works" |

Run `$WB verify-delivery` and report the achieved level, the commands and what was not run. Never say "done", "fixed" or "tested" above the level you observed.

### Handoff

Before ending a session, switching between hosts (Claude Code, Codex, ZCode, Cursor, OpenCode), or delegating: `$WB handoff-pack ...` then `$WB handoff-check`. When resuming: `$WB handoff-check`, read `.local-workbench/HANDOFF.md`, start with the first unchecked next step.
<!-- local-advisor-suite:end -->
