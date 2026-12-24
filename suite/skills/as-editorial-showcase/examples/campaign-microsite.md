# Example: Scaffolding & Validating a Campaign Microsite Prototype

```bash
$WB editorial-scaffold --mode campaign-microsite \
  --brand "Karbonat x EuroLeague" \
  --title "Every Year Matters" \
  --tagline "25 years of European basketball legends united across 100+ countries." \
  --theme klein-swiss-editorial --cta "Watch the Anthem Film" \
  --output .local-workbench/euroleague-showcase.html

$WB editorial-check --file .local-workbench/euroleague-showcase.html
```

```json
{
  "status": "PASS",
  "file": ".local-workbench/euroleague-showcase.html",
  "issue_count": 0,
  "issues": []
}
```
