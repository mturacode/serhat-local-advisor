# Rumelt's Strategy Kernel & 2×2 Assumption Mapping

Most "strategies" fail before execution starts because they are **fluff, ambition lists, or contradictory goals** dressed up as plans. Before grilling an idea or strategy, expose its structural anatomy.

## 1. Rumelt's Strategy Kernel (Good Strategy / Bad Strategy)

A real strategy has exactly three interlocking components:

1. **Diagnosis**: A crisp explanation of the nature of the challenge — stripping away symptoms to name the single decisive bottleneck or structural tension.
   - *Bad*: "We want to grow 3× in Europe." (That is a wish, not a diagnosis.)
   - *Good*: "Mid-market merchants abandon checkout integrations because multi-country VAT setup takes 6+ weeks across fragmented vendors."
2. **Guiding Policy**: The overarching approach and **explicit trade-off** chosen to overcome the obstacle. A guiding policy creates focus by ruling out paths that dilute effort.
   - *Bad*: "Deliver world-class UX, enterprise features, and lowest price simultaneously."
   - *Good*: "Own the zero-config checkout-to-filing seam for DACH+Benelux mid-market; refuse bespoke enterprise ERP work in H1."
3. **Coherent Actions**: Resource-allocated, mutually reinforcing steps that execute the guiding policy. If Action A and Action B pull resources in opposite directions, the strategy is incoherent.

When `grill-open --kind strategy` runs without all three fields, `kernel_gaps` flags the missing anatomy immediately.

## 2. 2×2 Assumption Mapping (Bland & Osterwalder)

Every thesis rests on hidden beliefs. Plot each load-bearing assumption on two axes:

| | **LOW Certainty (Speculation)** | **MED Certainty (Partial signal)** | **HIGH Certainty (Verified)** |
|---|---|---|---|
| **HIGH Impact** (if false, thesis dies) | **`DANGER_ZONE` — Grill first!** | **`WATCH_ZONE` — Verify mechanism** | Known bedrock (do not waste time) |
| **MED / LOW Impact** | `STANDARD` — Defer until core survives | `STANDARD` | Ignore |

### Discipline
- Start grilling exclusively in the **`DANGER_ZONE`** (`impact=HIGH`, `certainty=LOW`).
- Never waste a grilling round polishing low-impact details while a `DANGER_ZONE` belief remains unexamined.
- Tag each node with `--assumption` (the hidden belief being tested) and `--depends-on` (if the question only matters after an upstream choice is settled).
