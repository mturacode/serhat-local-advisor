# Test turları (RITE) ve standart ölçekler (T6)

Seçilen rotanın prototipini gerçek katılımcılarla, küçük turlar hâlinde dener. Her turdan sonra prototip düzeltilir ve
sonraki katılımcı yeni sürümü görür. Kit `03-audit/test-kit/` klasöründe durur. Yeni bir aşama açmaz.

## Dayanak
- RITE (Rapid Iterative Testing and Evaluation): Medlock ve diğerleri, 2002. Gözlemden sonra nedeni açık olan sorun hemen düzeltilir.
- SEQ (Single Ease Question): Sauro ve Dumas, 2009. Her görevden sonra tek soru sorulur, 7 basamaklıdır (1 = çok zor, 7 = çok kolay).
  - Görevin skoru cevapların ortalamasıdır.
  - MeasuringU'nun yayımladığı görevler arası ortalama yaklaşık 5,5'tir. Bu değer bağlam için verilir, eşik değildir.
- UMUX-Lite: Lewis, Utesch ve Maher, 2013. Oturum sonunda iki madde sorulur, ikisi de 7 basamaklıdır.
  - Ham skor = (m1 + m2 − 2) × 100 / 12. Aralığı 0–100'dür.
  - SUS ile karşılaştırılabilir skor = 0,65 × ham + 22,9. Aralığı 22,9–87,9'dur.
- Maddelerin Türkçe metni bu depoda çevrildi. Doğrulanmış bir Türkçe sürüm değildir; doğrulanmış bir çeviri bulunursa o kullanılır.
- İlk tık: anahtar ekranda katılımcının ilk tıklaması kaydedilir ve `correct` ya da `wrong` olarak işaretlenir.
  - Anahtar ekranlar akışın giriş adımı ve `decision` taşıyan adımlardır.

## Kit
`node plugins/cx-studio/skills/cx-audit/scripts/test-kit.mjs build <project> [--route <dir>]` şu dosyaları yazar:

| Dosya | İçerik |
|---|---|
| `tasks.json` | `04b-frame/flows.json` içinde prototiplenen her akış için bir kullanılabilirlik görevi (sonunda SEQ) ve anahtar ekranlar için ilk tık görevleri. UMUX-Lite maddeleri `questions` alanındadır. |
| `SCREENER.md` | Tarama anketi: `00-brief/brief.json` hedef kitlesi ve akış görevlerinden davranış sorusu (son 12 ayda yaptı ya da önümüzdeki 3 ayda yapacak; ilk kez yapacak olan da hedef kitlede). Kayıt onayı ve yapay zekâ ile işleme onayı ayrı sorulur. |
| `MODERATOR.md` | Giriş metni, görevler, gözlenecek dallar, ilk tık hedefleri, UMUX-Lite, RITE kuralları. |
| `rite-log.json` | Yalnız yoksa yazılır, `NOT_EXECUTED` olarak başlar. |

- Rota sırasıyla şuradan gelir: `--route`, kitin önceki rotası, `05-concepts/selection.json` içindeki `chosen`.
- Betik görev metni ve ilk tık hedefi üretmez.
  - Kullanılabilirlik görevi önce kitin önceki metnini, yoksa akışın `04b-frame/ia.json` görevini alır.
  - Metni olmayan görev lint hatasıdır. Elle yazılan metinler yeniden üretimde korunur. Eşleştirme akış ve adım kimliğiyle yapılır.
- Yeni görev kimlikleri akış ve adım kimliklerinden türetilir. Yeniden üretim mevcut kimlikleri korur; kayıtlarda kullanılan kaldırılmış görevler `archived: true` ile saklanır.
- `tasks.json`, task-lint plan biçimindedir. R9 kontrolleri (`task-writing.md`) her görev metnine ve soru yüküne uygulanır.
- Rotada `tests/recall/` varsa moderatör rehberi hatırlama planına bağlanır. Puanlamayı `concept-studio/scripts/recall-score.mjs` yapar.
- Tamamlama ve ilk tık oranlarının güven aralığı, aynı betiğin `wilson` fonksiyonuyla hesaplanır.

## rite-log.json
Her oturum bir satırdır: `participant`, `round`, `commit` (katılımcının gördüğü prototip sürümü), görev sonuçları (`completed`, `seq`,
`firstClick`), `umuxLite`, `observations` ve `changes`. Her değişiklik bir gerekçe (`rationale`) ve yeni bir commit taşır.

- `aiConsent` ekranlayıcının 7. sorusunun cevabıdır (`true` ya da `false`). Eksikse uyarı, başka bir değerse hatadır. `false` olan
  katılımcının sözlerini model kodlayamaz: `insight-synthesis/scripts/code-pass.mjs check` böyle bir model geçişini hata sayar.

- Tur başına 5 katılımcı önerilir. Nicel iddia (`claims[].quantitative`) ancak 20 ve daha çok gerçek katılımcıyla yazılır.
- Sentetik kullanıcı yalnızca protokolün pilotudur. Satırı `synthetic: true` ya da `SYN-` ile başlayan bir kimlik taşır ve `label: "SENTETİK PİLOT"` ile etiketlenir.
  Bu satırlar skora, 20 kişilik sayıya ve bulgulara girmez.
- Bulgular `03-audit/findings.json` dosyasına `method: "usability-test"` ve `source: "<katılımcı kimliği>"` ile girer.
  `score` komutu gerçek gözlemlerden `findings.draft.json` yazar. Mercek, kategori ve önem derecesini bir insan doldurur.

## Lint (`test-kit.mjs lint`, `lib/test-kit.mjs` içindeki `lintProject`)
Hatalar:
- Katılımcı kimliği ya da prototip commit'i olmayan oturum.
- 20'den az gerçek katılımcıya dayanan nicel iddia.
- Etiketsiz sentetik pilot satırı.
- Ölçek dışı SEQ ya da UMUX-Lite değeri, boolean olmayan tamamlama yanıtı veya aynı oturumda yinelenen görev.
- Gerekçesiz değişiklik.
- Aynı turda iki kez görünen katılımcı.
- Oturumlarla çelişen durum: gerçek oturum varken `NOT_EXECUTED`, gerçek oturum yokken `EXECUTED`.
- Kayıtta olmayan ya da sentetik bir katılımcıyı kaynak gösteren `usability-test` bulgusu.
- Metni ya da hedefi olmayan görev.
- Prototipte bulunmayan ekran.

Uyarılar:
- Kaydedilmemiş tamamlama yanıtı, SEQ ya da UMUX-Lite.
- `EXECUTED` durumda 5'ten az katılımcılı tur.
- R9 uyarıları.

## Dürüstlük
- Katılımcı, cevap ve skor uydurulmaz. Gerçek oturum yoksa `score` komutu `results.json` dosyasına `NOT_EXECUTED` yazar ve sayı üretmez.
- 20'den az katılımcıyla elde edilen oran ve ortalamalar yönseldir. Raporda nicel iddia olarak yazılmaz.
- Örnek Sigorta kitinde görev metinleri ve ilk tık hedefleri ajan taslağıdır. Moderatör okuyup onaylamadan katılımcıya gitmez.
