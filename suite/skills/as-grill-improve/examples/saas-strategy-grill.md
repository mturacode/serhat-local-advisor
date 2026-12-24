# Example: Grilling & Upgrading a B2B SaaS Strategy (v1 → v2)

## 1. Open with Rumelt Kernel & map Danger-Zone assumptions

```bash
$WB grill-open --kind strategy \
  --thesis "Win EU mid-market e-commerce by bundling automated VAT filing into our checkout SDK" \
  --diagnosis "Mid-market merchants lose 6+ weeks integrating fragmented country tax vendors" \
  --guiding-policy "Own the zero-config checkout-to-tax seam instead of enterprise ERP connectors" \
  --action "Launch DACH + Benelux packs first; freeze custom enterprise connectors in H1"

$WB grill-node --question "Will merchants trust a checkout startup with statutory VAT filing liability?" \
  --assumption "Merchants want one statutory liability contract from their checkout vendor" \
  --impact HIGH --certainty LOW \
  --recommended "Partner with a licensed tax engine for statutory liability while owning zero-config UX"
```

```json
{
  "status": "OK",
  "node": {
    "id": "N1",
    "impact": "HIGH",
    "certainty": "LOW",
    "zone": "DANGER_ZONE",
    "status": "OPEN"
  },
  "danger_zone_count": 1
}
```

## 2. Frontier round → Answer → Double Crux → Dialectic Synthesis

```bash
$WB grill-frontier
$WB grill-answer --id N1 --status SETTLED \
  --answer "Partner with licensed EU tax engine for statutory filing; own zero-config checkout integration" \
  --mechanism "Avoids 9-month regulatory licensing while eliminating 90% of merchant setup friction"

$WB grill-crux --belief "EU mid-market merchants pay >=150 EUR/mo extra for turnkey tax-ready checkout" \
  --if-true "Commit H1 roadmap to DACH + Benelux turnkey packs" \
  --if-false "Pivot to developer-first checkout SDK without tax bundling" \
  --falsification-test "Run 10 paid-pilot offers with real integration timelines over 14 days"

$WB grill-synthesize \
  --upgraded-thesis "Win DACH and Benelux mid-market e-commerce by offering zero-config tax-ready checkout backed by a licensed statutory filing partner" \
  --what-changed "Offloaded statutory filing liability to a licensed partner while owning integration UX" \
  --flaws-sublated "Eliminated 9-month direct tax-filing licensing delay" \
  --remaining-risk "Partner revenue share may compress gross margin below 65%"
```

```json
{
  "status": "PASS",
  "gate": "HARDENED",
  "version": 2,
  "report": ".local-workbench/GRILL.md",
  "open_danger_zone_ids": [],
  "killed_core_ids": [],
  "has_double_crux": true
}
```
