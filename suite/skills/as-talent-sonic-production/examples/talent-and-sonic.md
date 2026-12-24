# Example: Celebrity Vampire Gate & Turkish Radio Pacing Audit

```bash
$WB talent-vampire-check --talent "Cem Gelinoglu" --brand "Nesine" --brand-congruence 8 --other-brand-deals-12m 1 --scandal-risk 2 --idea-survives-without-celebrity
$WB sonic-audio-audit --brand "Pimapen" --duration-sec 30 --script "Istanbul trafigi durmaz ama Pimapen ile evinizde sehir sessize alinir. Pencereyi kapatin, huzuru acin. Pimapen." --sonic-hook-first-5s --brand-name-in-sonic-logo
```

```json
{
  "status": "PASS",
  "talent": "Cem Gelinoglu",
  "brand": "Nesine",
  "fit_score": 84.0,
  "gate": "APPROVE_TALENT",
  "blockers": []
}
```
