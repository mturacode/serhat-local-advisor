# İki geçişli kodlama ve kör hakem (R8)

Kanıt kodlaması (hangi öğe hangi temaya girer) iki bağımsız geçişle yapılır: iki model ya da bir model ve bir insan,
aynı kod kitabıyla aynı öğeleri kodlar. Uyum Jaccard ile ölçülür. Ayrışan öğeler, kimin hangi kodu önerdiği ve öğenin
kaynağı gizlenerek, adı yazılı bir insan hakemin önüne gelir. **Uyum puanı tek başına kabul ölçütü değildir:** iki
kodlayıcı aynı yanlışta da birleşebilir (Agreement Is Not Quality). Kodlamayı kabul eden, hakemin kararıdır.

Betik: `scripts/code-pass.mjs`. Kurallar: `scripts/lib/code-pass.mjs` (`check`, cx-flow lint'in çağırdığı denetim).

## Klasör: `04-insight/code-pass/`
| Dosya | Kim yazar | İçerik |
|---|---|---|
| `codebook.json` | Araştırmacı | `codes: [{ id, label, definition }]`, isteğe bağlı `rules`. Tanımsız kod hatadır |
| `items.json` | `code-pass.mjs items` | `items: [{ id, text, source }]`. `evidence-matrix.csv` içindeki `claim` sütunundan gelir; tema sütunu öğe değildir. `source` bir test katılımcısıysa ve `03-audit/test-kit/rite-log.json` onun için `aiConsent: false` diyorsa, o öğeyi model geçişi kodlayamaz (`check` hatası). `items` bunu kodlamadan önce yazar: `modelCoding: { allowed: false, aiRefused, unverifiable }` ve çıkış 1; bu dosya bir modele verilmez, iki geçişi de insan kodlar |
| `pass-<x>.json` | Kodlayıcı | Tam iki dosya: `coder`, `codebook` (kodlar ve kuralların özeti), `items` (öğe kimlikleri ve metinlerinin özeti), `codes: { <öğe>: [kod] }`. Boş liste "hiçbir kod uymuyor" demektir |
| `agreement.json` | `code-pass.mjs compare` | Öğe başına ve genel Jaccard; kod başına Cohen κ, prevalans, PABAK ve yanlılık (`perCode`); gizli satır anahtarı (satır → öğe) |
| `DISAGREEMENTS.md` | `code-pass.mjs table` | Hakemin okuduğu tablo: öğe metni, ortak kodlar, tartışmalı kodlar, karar |
| `adjudication.json` | `code-pass.mjs record` (hakem) | `adjudicator: { name, kind: "human" }`, tablo özeti, satır başına karar |

`coder.kind`: `model` (`coder.model` zorunlu: model çıktısı böyle etiketlenir), `human` (`coder.name` zorunlu) ya da
`unrecorded` (kodlayanın kim olduğu kayıtlı değil; uyarı verir). Kodlayıcı öbür geçişi gördüyse `"blind": false`
yazılır; bu da uyarı verir, çünkü iki geçiş artık bağımsız değildir.

## Akış
1. Kod kitabını yaz; `node code-pass.mjs items <proje>` öğeleri çıkarır. `--theme-pass`, var olan tema sütununu
   `pass-a.json` olarak yazar (kodlayıcı `unrecorded`).
2. İkinci geçişi tema sütununu ve öbür geçişi görmeyen bir kodlayıcı yapar. Kodlayıcıya yalnız kod kitabı ve öğe
   metni verilir. İki özeti de `check` yazdırır. Eski geçişin özgün girdileri doğrulanamıyorsa geçiş yeniden yapılır.
3. `node code-pass.mjs compare <klasör>`: Jaccard = |A∩B| / |A∪B|; iki boş küme uyumludur (1). Genel değer öğe
   ortalaması (`meanJaccard`); `pooledJaccard` bütün öğe-kod çiftleri üzerinden hesaplanır.
4. `node code-pass.mjs table <klasör>`: ayrışan öğeler `D1…Dn` satırlarına dönüşür. Sıra öğe kimliğinin özetine
   göredir, geçiş ya da kaynak sırasına göre değil. Tabloda geçiş, kodlayıcı, model, öğe kimliği, kaynak kimliği
   (E#, CX-#) ve uyum puanı yoktur.
5. Hakem her satır için kararını kendisi kaydeder:
   `node code-pass.mjs record <klasör> --adjudicator "Ad Soyad" --row D1 --codes kod1,kod2 --note "gerekçe"`.
   Ad yoksa betik reddeder. Bir tabloyu tek hakem karara bağlar. Ajanlar bu komutu hakem adına koşmaz.
6. `node code-pass.mjs check <klasör>`: çıkış 0 temiz, 1 yalnız uyarı, 2 hata, 3 kullanım.

## Denetim (lint)
Hata:
- Bozuk geçiş: geçersiz JSON, `coder.kind` yok ya da tanımsız, modelin adı ya da insanın adı yok, başka kod kitabı,
  kodlanmamış ya da bilinmeyen öğe, kod kitabında olmayan kod. İkiden fazla geçiş. Aynı kodlayıcının iki geçişi.
- Tablonun körlüğünü bozan etiket (geçiş dosya adı, kodlayıcı adı ya da modeli, öğe kimliği, kaynak kimliği).
- Hakemin adı olmayan karar, insan olmayan hakem, geçişlerden birini kodlamış hakem, eski tabloya verilmiş karar
  (satırlar ya da kod kitabı değiştiyse kararı yeniden ver; önce eski adjudication.json dosyasını bu klasörün dışında arşivle), bilinmeyen satır ya da kod.
- Uyumu kabul olarak sunmak: JSON'da `minAgreement`, `agreementThreshold`, `threshold`, `acceptIf` gibi bir eşik
  anahtarı ya da uyuma dayanan `accepted`/`acceptance`; hakem kararı tamamlanmadan `accepted: true`; Markdown'da
  uyum sözcüğüyle kabul sözcüğünü olumsuzlamadan aynı satırda birleştiren cümle.

Uyarı: eksik ikinci geçiş, `unrecorded` kodlayıcı, kör olmayan geçiş, aynı modelin iki koşusu, eski
`agreement.json` ya da `DISAGREEMENTS.md`, karar bekleyen satırlar (`NOT EXECUTED`).

## Örnek Sigorta (kurgusal)
`projects/ornek-sigorta/04-insight/code-pass/`: 16 öğe, 5 kod. A geçişi `evidence-matrix.csv` tema sütunu
(kodlayanı kayıtlı değil). B geçişi bir model geçişi (`claude-opus-5-5`), kör değil, çünkü tema sütununu önceden gördü.
Ortalama Jaccard 0.906, havuz Jaccard 0.882, 14/16 tam uyum, 2 ayrışan satır. Hakem kararı **NOT EXECUTED**: adı
yazılı bir insan hakem henüz karar vermedi; ajan bu kararı yazamaz. Bu sayılar kodlamanın doğru olduğunu göstermez.
Kör bir ikinci geçiş, tema sütununu görmemiş bir insan ya da başka bir model ile yapılmalıdır.

## Kod başına κ (`perCode`)
Nadir ya da hemen her öğede geçen bir kodda ham uyum yüksekken κ düşük çıkar (kappa paradoksu). Bu yüzden κ hiçbir
zaman tek başına okunmaz: yanında prevalans, PABAK (2·po − 1) ve yanlılık indeksi durur. Şans uyumu 1 olduğunda κ
tanımsızdır (`null`). κ da Jaccard gibi kabul ölçütü değildir; kod kitabının hangi tanımının bulanık olduğunu gösterir.
