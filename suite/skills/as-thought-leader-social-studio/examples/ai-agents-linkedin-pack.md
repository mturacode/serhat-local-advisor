# Worked Example — AI Agents & Meaningful Brands (LinkedIn + Newsletter + GEO)

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

## Commands Run
```bash
python3 scripts/workbench.py thought-post-lint \
  --text "AI agents will not replace creative directors — they expose brands with nothing meaningful to say. According to Havas Meaningful Brands 2026 research, roughly 78% of brands could disappear without consumers caring. What changes in your 2027 leadership agenda?"

python3 scripts/workbench.py newsletter-repurpose \
  --topic "AI Agents & Meaningful Brands" \
  --thesis "AI exposes brands with no meaningful equity." \
  --audience "EU & US CMOs" \
  --proof "Havas Meaningful Brands: ~78% apathy baseline"
```

## Lint Result
- **Authority Score:** **100 / 100** → **`READY_TO_PUBLISH`**
- **AI-Slop Hits:** `[]` (clean)
- **GEO Citable:** `true` (contains both a numeric stat `78%` and primary source anchor `Havas Meaningful Brands 2026`).
- **4-Channel Pack:** Ready to publish across LinkedIn, Newsletter (A/B subjects), `serhatakkilic.com` GEO archive block, and 3-post social thread.
