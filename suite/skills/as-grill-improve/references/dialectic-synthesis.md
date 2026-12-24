# Dialectic Synthesis (Thesis → Antithesis → Synthesis)

Grilling that only tears an idea down is half a loop; grilling that rewrites the idea cleanly into a stronger version is a forge.

## 1. The Aufhebung (Sublation) Rule

When running `grill-synthesize`, do not merely append caveats onto the original v1 thesis:
- **Preserve** the genuine core value or insight from v1 that survived grilling.
- **Discard / sublate** (`--flaws-sublated`) the fragile assumptions, hidden bottlenecks, or wish-list bloat exposed during the frontier rounds.
- **Elevate** (`--upgraded-thesis`, `--what-changed`) into an explicitly versioned **v2 / v3** thesis with sharper scope, tighter trade-offs, and a concrete mechanism.

## 2. Mechanical Readiness Gates

`grill-synthesize` refuses to let enthusiasm grade its own homework:

| Gate | Status / Exit | Meaning |
|---|---|---|
| **`HARDENED`** | `PASS` (exit 0) | Zero open/deferred `DANGER_ZONE` nodes, Double Crux pinned, and no unreplaced `KILLED` core node. Ready for panel / red-team / execution. |
| **`NEEDS_ANOTHER_ROUND`** | `WARN` (exit 0) | At least one `DANGER_ZONE` node is still `OPEN`/`DEFERRED` or the Double Crux is unpinned. Do not present as battle-tested; run another frontier round. |
| **`PIVOT_OR_KILL`** | `FAIL` (exit 2) | A `HIGH`-impact node was `KILLED` and the synthesis did NOT declare an explicit `--pivoted` replacement. Stop polishing the dead premise — pivot cleanly or kill it. |

## 3. Versioning & Downstream Handoffs

- Every synthesis increments `version` (`v1 → v2 → v3`) and keeps the original `initial_thesis` beside the new thesis in `GRILL.md` so the evolution is auditable.
- Carry `--remaining-risk` straight into `as-devil-advocate` (`--archetype idea|strategy`) and carry the Double Crux falsification test into `as-decision-journal`.
