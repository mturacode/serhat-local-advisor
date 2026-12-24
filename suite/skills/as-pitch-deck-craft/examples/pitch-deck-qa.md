# Example: Pitch Deck Blueprint & Visual QA Loop

```bash
$WB deck-init --title "Karbonat x AutoBrand 2027 Pitch" --audience creative-pitch \
  --format pptx --target-slides 15 \
  --palette "Obsidian #111111, Ivory #F7F4EE, Amber #E89B2D"

$WB deck-slide --number 3 --role tension \
  --headline "EV buyers fear dealership judgment more than range anxiety" \
  --key-visual "Split visual: 4 spec-sheet rival ads vs. one real showroom moment" \
  --word-count 44

$WB deck-qa --slide-number 3 --check overlap --status FAIL \
  --finding "Two-line title wraps onto decorative accent rule at y=1.3in"

$WB deck-qa --slide-number 3 --check overlap --status PASS
$WB deck-qa --slide-number 3 --check contrast --status PASS

$WB deck-check
```

```json
{
  "status": "PASS",
  "gate": "READY_FOR_CLIENT",
  "open_fail_count": 0,
  "placeholder_hits": [],
  "wall_warnings": [],
  "qa_checks_logged": 3,
  "report": ".local-workbench/DECK_QA.md"
}
```
