# Katılımcı görevi yazma ve yönlendirici görev lint'i (R9)

Bir görev, insanın aradığını bulup bulamadığını ölçer. Görev metni yolu ya da etiketi verirse test eşleştirme ölçer, bulunabilirliği değil.
Bu kural ağaç testi, hatırlama testi, moderasyonlu ve moderasyonsuz kullanılabilirlik testi ile ilk tık testinin hepsinde geçerlidir.

## Dayanak
- NN/g, [Task Scenarios for Usability Testing](https://www.nngroup.com/articles/task-scenarios-Usability-testing/).
  - Görev gerçekçi olmalı ve bir eylem istemeli.
  - Görev, arayüzün nasıl kullanılacağını ele vermemeli; adımları tarif etmemeli.
- NN/g, [The Methodological Problems Hiding in Your Research Tools](https://www.nngroup.com/articles/research-tool-problems/).
  - Yapay zekâ destekli araçların ürettiği görevler sitenin bölüm adını ("Navigate to 'Consulting'") ve numaralı adımları içeriyordu.
  - Aynı araçlar bir katılımcıyı yoracak kadar çok soru üretti.
  - Bu yüzden ajanın yazdığı her görev, katılımcıya gitmeden önce bu lint'ten geçer ve bir insan tarafından okunur.
- Aşağıdaki soru ve görev sınırları bu deponun varsayılanlarıdır, NN/g'nin verdiği sayılar değildir. Plan dosyasındaki `limits` alanıyla değiştirilebilir.

## Plan dosyası
Ağaç testi görevleri `04b-frame/ia.json` içinde durur (`content-strategy/references/tree-test.md`). Öteki testler kendi klasöründe bir `tasks.json` tutar:

- `03-audit/tests/<ad>/tasks.json`: bugünkü sitede yapılan test.
- `05-concepts/<rota>/tests/<ad>/tasks.json`: rota prototipinde yapılan test. Örnek: `B-elevate/tests/recall/tasks.json`.

```json
{ "method": "recall", "status": "PLAN",
  "tasks": [{ "id": "T1", "prompt": "Bu aracın yıllık fiyatını bulun.", "questions": ["Size ne teklif ediliyordu?"] }],
  "limits": { "perTask": 3, "perPlan": 12, "tasks": 8 } }
```

## Ne işaretlenir
Üç sinyal de uyarıdır. Ajan görevi kendisi yeniden yazmaz; uyarıyı ve gerekçeyi plan sahibine bırakır.

| Sinyal | Ne zaman | Örnek |
|---|---|---|
| Etiket yankısı | Görev metni `01-extract/<site>/*-dom.json` içindeki bir menü ya da buton etiketini birebir geçirir. Rota planında o rotanın prototipindeki buton, bağlantı ve sekme etiketleri de sayılır. | "Hemen teklif al'a basın" |
| Adım adım yönerge | İki ya da daha çok numaralı adım, ok ile yol, menü/sekme/buton adıyla gösterme, iki gezinme fiili ya da sıra kelimesiyle bir gezinme fiili | "Önce Kasko menüsüne gidin, sonra…" |
| Aşırı soru | Görev başına 3'ten, oturum başına 12'den çok soru ya da bir oturumda 8'den çok görev | |

- Tek kelimelik etiket ("Fiyat") çoğu zaman kullanıcının kendi kelimesidir. Bu yüzden yalnız çıplak hâli ya da kesme işaretli eki ("Kasko'yu") sayılır; "fiyatını" sayılmaz.
- "Bulun" ve "find" hedef bildirir, yol bildirmez. Gezinme fiili sayılmaz.
- Ağaç testinde cevap yolunun kelimelerini tekrar eden görev ayrıca hatadır (`checkIa`, `leading()`).

## Komutlar
```bash
node plugins/cx-studio/skills/cx-audit/scripts/task-lint.mjs <project>                   # bütün planlar
node plugins/cx-studio/skills/cx-audit/scripts/task-lint.mjs <tasks.json> --extract <project>/01-extract --html <route>/prototype/index.html
```
`cx-flow` lint'i aynı kontrolü audit, frame ve concepts aşamalarında çalıştırır. Bulgular uyarı olarak görünür.

## Dürüstlük
- Lint görevin yönlendirici olmadığını kanıtlamaz; yalnız bilinen kalıpları yakalar. Pilot oturumu yerine geçmez.
- Plan `status: "PLAN"` iken sonuç yazılmaz. Katılımcı verisi yoksa test NOT EXECUTED kalır.
