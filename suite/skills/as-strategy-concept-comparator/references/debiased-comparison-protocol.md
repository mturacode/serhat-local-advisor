# Debiased Strategy & Concept Comparison Protocol

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

## 1. Eliminating LLM-as-a-Judge & Committee Biases (Zheng et al., NeurIPS 2023)
- **Length/Schema Normalization:** Rewrite every competing concept to a comparable word budget and identical slots before judging so verbosity or polish cannot bias the verdict.
- **Mandatory Position Swapping:** Judge every pair twice — `(A, B)` and `(B, A)`. Record a `1.0` win ONLY when both orders agree; order-inconsistent flips neutralize to `0.5–0.5` and are tracked via **Position-Flip Rate** (`>25%` signals weak concept contrast).
- **Bradley-Terry MLE:** Fits latent strength $\mu_i$ across all pairwise wins ($P(i \succ j) = e^{\mu_i} / (e^{\mu_i} + e^{\mu_j})$), cleanly handling partial graphs without Likert drift.

## 2. Strategic Rigor Layers (Pugh · Porter · Wardley · Martin)
- **Pugh Matrix vs. Datum (`0`):** Reveals each concept's specific `+` winning mechanics and `-` flaws relative to the baseline — directly feeding `as-integrative-synthesizer`.
- **Porter Explicit Trade-Off:** Every option must declare what it deliberately refuses to do.
- **Wardley Stage (`genesis|custom|product|commodity`):** Exposes when a concept depends on Genesis tech on a Commodity timeline.
- **Roger Martin WWHTBT (*What Would Have to Be True*):** Shifts debate from ego advocacy to falsifiable conditions and the cheapest 7-day test.
