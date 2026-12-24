# Example: Planning & Auditing a Karbonat Social Infographic

```bash
$WB asset-theme --theme klein-swiss-editorial
$WB asset-plan --title "Category Attention Shift 2027" \
  --asset-type infographic --format instagram-4x5 \
  --theme klein-swiss-editorial --layout bento-grid --style bold-graphic
```

```json
{
  "status": "OK",
  "asset": {
    "id": "AS1",
    "title": "Category Attention Shift 2027",
    "asset_type": "infographic",
    "format": "instagram-4x5",
    "dimensions_px": {
      "width": 1080,
      "height": 1350
    },
    "theme": "klein-swiss-editorial",
    "layout": "bento-grid",
    "style": "bold-graphic"
  }
}
```
