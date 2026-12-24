# Example: Ephemeral Adaptation & Gated Overlay Lifecycle

Real CLI outputs from `as-skill-evolve` adapting `as-get-more-perspective` for an EU fintech pricing launch while keeping canonical `SKILL.md` immutable.

## 1. Ephemeral request-time specialization (`evolve-adapt`)

```bash
$WB evolve-adapt --skill as-get-more-perspective \
  --prompt "Evaluate launching a usage-based B2B pricing tier in EU fintech" \
  --domain eu-fintech --stakes high \
  --add-lens "eu-regulator: PSD2 and GDPR billing transparency notice periods" \
  --add-check "Verify churn cliff for top 20% enterprise accounts"
```

```json
{
  "status": "OK",
  "evolution_id": "EV1",
  "skill": "as-get-more-perspective",
  "ephemeral": true,
  "base_immutable": true,
  "overlay_revision": 0,
  "applied_delta_ids": [],
  "delta_count": 2,
  "brief_path": ".local-workbench/evolved_skills/EV1-as-get-more-perspective.md"
}
```

## 2. Typed SEPO reflection + held-out probe + promotion

```bash
$WB evolve-reflect --skill as-get-more-perspective --unit-type add_lens \
  --delta "Include a regional compliance lens when pricing crosses EU or UK borders" \
  --fixes-case "EU billing launch missed PSD2 60-day notice period constraint" \
  --must-not-break "Keep internal non-regulated tooling panels at five concise seats" \
  --when-domain eu-fintech --evidence-level L2

$WB evolve-probe --skill as-get-more-perspective --delta-id D1 \
  --preservation-passed 5 --preservation-total 5 --regressions 0 \
  --heldout-gain 0.14 --sycophancy-checked

$WB evolve-promote --skill as-get-more-perspective --delta-id D1
```

```json
{
  "status": "PASS",
  "skill": "as-get-more-perspective",
  "delta_id": "D1",
  "held_out_status": "HELD_OUT_VERIFIED",
  "replaced_id": null,
  "active_revision": 1,
  "active_slots": "1/5"
}
```

## 3. Immutability check & exact snapshot rollback

```bash
$WB evolve-verify
$WB evolve-rollback --skill as-get-more-perspective --to-revision 0
```

```json
{
  "status": "PASS",
  "base_pins_checked": 1,
  "snapshots_checked": 1,
  "issue_count": 0,
  "issues": []
}
```
