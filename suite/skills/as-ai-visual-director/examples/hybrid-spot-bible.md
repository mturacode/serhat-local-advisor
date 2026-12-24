# Example: Staging an Anchored Hybrid AI-CGI Commercial Shot

```bash
$WB vis-route --asset-type video-clip --recurring-subject

$WB vis-anchor --name "Sculpted Bronze Horse Mascot" --kind turnaround-sheet \
  --fixed-traits "Matte bronze horse head sculpture, crisp tailored navy suit jacket, warm amber rim light, 35mm anamorphic depth"

$WB vis-shot --scene "Opening Stadium Entrance" --aspect-ratio 16:9 --anchors A1 \
  --first-frame "A1-stadium-master.png" --duration-sec 6 \
  --voice-direction "Warm Turkish baritone VO: 'Bazi anlar tek basina yasanmaz.'" \
  --prompt "The sculpted bronze horse mascot from A1 walks onto a dusk stadium pitch under sweeping floodlights, turning smoothly to face camera with quiet confidence. Crisp 35mm anamorphic cinema look with subtle stadium mist and warm amber rim light."

$WB vis-verify --shot-id SH1 --text-accurate --anatomy-clean --brand-packshot-clean --continuity-match
```

```json
{
  "status": "PASS",
  "shot_id": "SH1",
  "defects": [],
  "report": ".local-workbench/PRODUCTION_BIBLE.md"
}
```
