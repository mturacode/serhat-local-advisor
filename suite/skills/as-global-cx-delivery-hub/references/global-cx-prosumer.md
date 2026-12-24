# HAVAS CX Global Delivery Hub & Prosumer Foresight Reference

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

## 1. Near-Shore Delivery Unit Economics (TR → EU / UK / US)

Operating an Istanbul-based **Global CX & Digital Delivery Hub** serving Europe and North America requires strict guardrails across margin, FX, timezone overlap, and talent sustainability:

| Metric | Healthy Target | Warning / Action Trigger | Command Flag |
|---|---:|---|---|
| **Gross Margin %** | **>= 40%** | `< 35%` → `HUB_REVIEW_REQUIRED` (re-price blended rate or reduce senior/junior mix bloat) | `--bill-rate-eur` / `--delivery-cost-eur` |
| **Timezone Overlap** | **4–7h/day** (EU/UK) · **3–4h/day** (US East) | `< 3h/day` → SLA lag risk; add async handoff rituals | `--overlap-hours` |
| **Team Utilization** | **75%–82%** | `< 70%` margin drag · `> 88%` burnout & attrition alert | `--utilization-pct` |

## 2. Prosumer Foresight Thresholds (EU / US / TR)

Havas **Prosumers** represent the top **15%–20%** of mainstream consumers — forward-thinking early adopters who signal cultural shifts 6–18 months before mass adoption.

| `prosumer_score - mainstream_score` | Gate | Recommended Action |
|---:|---|---|
| **>= +2.0** | `MAINSTREAM_READY` | Strong lead signal — anchor a differentiated EU/US/TR brand platform now |
| **+0.8 to +1.9** | `EARLY_SIGNAL` | Emerging tension — pilot in targeted CX/digital/social before ATL spend |
| **< +0.8** | `SATURATED_OR_FLAT` | Mainstream already caught up — high cliché risk; reframe or discard |

## 3. Multi-Market Pod Operating Rhythm
- **Daily stand-up** inside the live overlap window (TR 10:00–17:00 covers London, Paris, Frankfurt, Amsterdam, Madrid, and US East Coast mornings).
- **Quarterly FX Review:** Index TRY-denominated cost bases against EUR/USD retainer ceilings to avoid silent margin compression.
