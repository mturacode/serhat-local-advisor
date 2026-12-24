---
name: as-grill-improve
description: Use for grill me, improve strategy, fikri geliştir, stratejiyi geliştir, double crux, Rumelt. Grills ideas via Assumption Map, Frontier Tree & Double Crux into v2+.
license: Apache-2.0
compatibility: claude-code, codex, zcode, cursor, opencode
metadata:
  suite: serhat-local-advisor
  version: "5.1.0"
---

# Grill & Improve (Idea / Topic / Strategy Forge)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

*Runtime: `$WB` below is `python3 scripts/workbench.py` (Windows without `python3`: `py -3 scripts/workbench.py`), resolved relative to this skill's own directory — an `install.py` install records the same path in the host's rules file (CLAUDE.md / AGENTS.md), and a plugin install carries this copy with it.*

Raw ideas and draft strategies rarely survive contact with reality because their hidden assumptions go unchallenged while everyone politely polishes the pitch. This skill turns the advisor into a **relentless strategic sparring partner** that moves an idea, topic, or strategy through a structured forge:

**Raw Thesis → Rumelt Strategy Kernel → 2×2 Assumption Map → Dependency-Ordered Frontier Grilling → Double Crux → Dialectic Synthesis (`v2` / `v3`)**.

## When to use

- The user brings a raw idea, thesis, topic, pitch, or strategy and wants it relentlessly stress-tested AND actively improved ("grill me on this", "fikrimi sorgula ve geliştir", "stratejiyi keskinleştir", "konuyu derinleştir").
- A strategy reads like a wish list of goals instead of a coherent diagnosis + guiding policy + resource-allocated actions.
- The user wants iterative rounds of sharp questions (only asking unblocked frontier decisions, each with a concrete recommendation) before committing to execution or writing a spec.

Do NOT use when:

- The user already has 2–3 well-formed options and simply needs a weighted scoring matrix + ADR — use `as-decision-review`.
- The user has a finished plan ready for a pure adversarial BLOCK/PROCEED verdict — use `as-devil-advocate` (or hand the synthesized v2 thesis there next!).
- The user only wants a multi-seat panel of external perspectives without iterative thesis rewriting — use `as-get-more-perspective`.

## Workflow

1. **Open the forge & extract the Rumelt Kernel (`grill-open`).** Pin the raw thesis and, for strategies, separate Diagnosis, Guiding Policy, and Coherent Actions so wish-list gaps are visible immediately:
   ```bash
   $WB grill-open --kind strategy \
     --thesis "Win mid-market EU e-commerce by bundling automated VAT compliance into our checkout SDK" \
     --diagnosis "Mid-market merchants lose 6+ weeks integrating fragmented tax vendors per country" \
     --guiding-policy "Own the checkout-to-filing seam with zero-config country packs instead of competing on enterprise ERP features" \
     --action "Ship DACH + Benelux turnkey packs first; kill custom enterprise connectors in H1"
   ```

2. **Build the Design Tree & 2×2 Assumption Map (`grill-node`).** Map every load-bearing assumption and branching decision across `impact` (`HIGH|MED|LOW`) × `certainty` (`LOW|MED|HIGH`), linking downstream questions via `--depends-on`:
   ```bash
   $WB grill-node --question "Will merchants trust a checkout vendor with statutory VAT filing liability?" \
     --assumption "Merchants prefer one liability contract over separate tax software" \
     --impact HIGH --certainty LOW \
     --recommended "No — start with calculation + filing-ready export backed by a licensed partner rather than taking filing liability directly"
   ```
   Every `HIGH` impact + `LOW` certainty node is automatically flagged **`DANGER_ZONE`**.

3. **Grill in dependency-ordered frontier rounds (`grill-frontier` → `grill-answer`).** Ask ONLY the active frontier — unsettled nodes whose prerequisites are already settled (`DANGER_ZONE` first). Give a concrete `--recommended` answer on each question so "yes" settles it. Look up verifiable facts yourself; put genuine decisions to the user:
   ```bash
   $WB grill-frontier
   $WB grill-answer --id N1 --status SETTLED \
     --answer "Partner with licensed local tax engine for statutory filing; own the zero-config checkout UX" \
     --mechanism "Removes regulatory license delay while capturing 90% of merchant integration pain"
   ```
   Answering a frontier node unblocks downstream branches. If a core premise collapses, mark it `--status KILLED` (its dependent branches auto-prune).

4. **Pin the Double Crux (`grill-crux`).** Isolate the single hinge belief upon which committing vs. pivoting turns, plus the cheapest real-world falsification test:
   ```bash
   $WB grill-crux --belief "Mid-market EU merchants will pay >=150 EUR/mo extra for bundled tax-ready checkout" \
     --if-true "Commit H1 roadmap to DACH + Benelux turnkey packs" \
     --if-false "Pivot to developer-only checkout SDK without tax bundling" \
     --falsification-test "Run 10 paid-pilot landing offers with real checkout integration timelines in 14 days"
   ```

5. **Run Dialectic Synthesis (`grill-synthesize`).** Integrate Thesis + Antithesis into a hardened, explicitly versioned **v2 / v3 thesis**, naming `--what-changed` and `--flaws-sublated`, and render `GRILL.md`:
   ```bash
   $WB grill-synthesize --upgraded-thesis "..." \
     --what-changed "Offloaded statutory filing liability to licensed partner while keeping turnkey UX" \
     --flaws-sublated "Eliminated 9-month regulatory licensing blocker" \
     --remaining-risk "Partner revenue share may compress gross margin below 65%"
   ```
   Mechanical gate: `HARDENED` (`PASS`), `NEEDS_ANOTHER_ROUND` (`WARN` — open danger-zone nodes or missing crux), or `PIVOT_OR_KILL` (`FAIL`, exit 2 — a `HIGH`-impact node was `KILLED` without `--pivoted`).

6. **Hand forward.** Send the `HARDENED` v2+ thesis to `as-get-more-perspective --preset idea|strategy` or `as-devil-advocate --archetype idea|strategy`, then log the prediction in `as-decision-journal`.

## Stop rules

- Never ask downstream questions whose prerequisites are still unsettled — `grill-frontier` enforces tree order.
- Never call an idea `HARDENED` while `DANGER_ZONE` nodes remain open or the Double Crux is missing.
- Never polish a dead premise — if a `HIGH`-impact node is `KILLED`, either pivot explicitly (`--pivoted`) or kill the idea.
- Never ask the user for facts you can verify yourself; reserve grilling questions for real decisions, assumptions, and mechanisms.

## Commands

| Command | Purpose |
|---|---|
| `grill-open` | Start session on an `idea|topic|strategy|pitch|architecture` with Thesis + optional Rumelt Kernel |
| `grill-node` | Add a Design-Tree / 2×2 Assumption-Map node (`HIGH`+`LOW` auto-flagged `DANGER_ZONE`) |
| `grill-frontier` | Compute and render the active unblocked grilling round (`DANGER_ZONE` first) |
| `grill-answer` | Record settled answer, causal mechanism, or `KILLED` branch; unlocks downstream nodes |
| `grill-crux` | Pin the Double Crux hinge belief and its cheapest real-world falsification test |
| `grill-synthesize` | Dialectic Synthesis (`v2`/`v3`) + mechanical `HARDENED` / `NEEDS_ANOTHER_ROUND` / `PIVOT_OR_KILL` gate + `GRILL.md` |

## References

- `references/rumelt-and-assumptions.md` — Separating a real Strategy Kernel from wish lists, and 2×2 Assumption Mapping.
- `references/frontier-grilling.md` — Dependency-ordered frontier rounds, mechanism probing, and Double Crux craft.
- `references/dialectic-synthesis.md` — Thesis → Antithesis → Synthesis (Aufhebung) rules and pivot/kill discipline.
- `templates/grill-report.md` — Fillable report skeleton matching `GRILL.md`.
- `examples/saas-strategy-grill.md` — Real CLI run from raw v1 strategy to `HARDENED` v2.
