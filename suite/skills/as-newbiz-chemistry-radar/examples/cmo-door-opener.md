# Example: Proactive CMO Door-Opener & Proof-Point Match

```bash
$WB biz-scan --prospect "Anadolu Home Appliances" --category "appliances" --cmo-name "Selin Kaya" --rival-cliche "Every brand shows shiny kitchen specs and discount badges" --whitespace-angle "Own emotional daily family rituals with sonic + hybrid-AI velocity" --trigger-event "New CMO appointed 45 days ago ahead of Mother's Day peak"
$WB biz-proof-match --need brand-strategy --category "appliances"
```

```json
{
  "status": "OK",
  "museum_summary": "189 awards across 30 brands (38 Felis, 24 Kristal Elma, 10 Brandverse, 2 Effie, IMA Golds)",
  "matched_count": 3,
  "matched_proofs": [
    {
      "id": "KP7",
      "brand": "Fakir Hausgeräte",
      "campaign": "İlk Kelimemiz, Annemiz",
      "categories": ["appliances", "durables", "electronics", "home"],
      "needs": ["brand-strategy", "integrated"],
      "awards": "Emotion-led integrated seasonal campaign breaking category clichés",
      "proof_angle": "Replacing feature-spec appliance clichés with sharp Turkish human truth."
    }
  ]
}
```
