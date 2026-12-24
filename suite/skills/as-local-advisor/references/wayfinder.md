# Wayfinder (Yol Bulucu) — Karbonat Full-Agency OS

> *from the xmas gift from Turac & Alper to Serhat Akkilic, Happy New Year!*

42 uzman skill, 175 deterministik CLI komutu ve 22 playbook içinde yolunu kaybedersen veya nereden başlayacağını bilmiyorsan doğrudan `wayfind` komutunu çalıştır:

```bash
# Tüm 6 senaryoyu listele
python3 scripts/workbench.py wayfind --list

# Serbest Türkçe veya İngilizce durum yaz
python3 scripts/workbench.py wayfind --query "müşteri revizyonda logo büyütelim dedi"

# Doğrudan senaryo seç
python3 scripts/workbench.py wayfind --scenario production
```

## 6 Ana Senaryo

| Senaryo ID | Başlık | Playbook | İlk Skill'ler |
|---|---|---|---|
| `start` | İlk kullanım / Yolumu kaybettim | `decide` | `as-prompt-fixer`, `as-question-contract`, `as-local-advisor` |
| `pitch` | Konkür / Yeni müşteri kazanma | `win-pitch` | `as-agency-president`, `as-brief-deconstructor`, `as-pitch-deck-craft`, `as-newbiz-chemistry-radar` |
| `strategy` | Marka stratejisi, CFO bütçe & GEO | `architect-brand` | `as-brand-strategy-architect`, `as-cfo-effectiveness-lab`, `as-stakeholder-media-architect`, `as-geo-share-of-model` |
| `creative` | Yaratıcı fikir, kıyaslama & sentez | `diverge-compare-synthesize` | `as-idea-divergence-engine`, `as-strategy-concept-comparator`, `as-integrative-synthesizer` |
| `production` | Film, ünlü, ses, metin & ödül | `produce-hero-film` | `as-talent-sonic-production`, `as-turkish-copy-verbal-studio`, `as-award-jury-simulator`, `as-creative-director-review` |
| `shield` | Hukuk, linç, revizyon & COO kalkanı | `shield-turkey-launch` | `as-turkey-risk-shield`, `as-brief-deconstructor`, `as-agency-president`, `as-agency-pricing-architect` |

## 3 Adımda Toparlanma Protokolü

1. Ne yapmak istediğini tek cümleyle yaz ve `wayfind --query "..."` çalıştır.
2. Önerilen playbook zincirindeki ilk skill'i dönen `starter_prompt_tr` ile başlat.
3. Sonucu doğrulamadan bitirme: her skill'in `stop_rule` kapısını kontrol et.
