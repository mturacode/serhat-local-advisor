# AISocialGEO: Neden bizi seçsinler?

> Lisans notu (14 Aralık 2026): çekirdek depo tüm hakları saklıdır ([ADR-0015](adr/0015-license-all-rights-reserved.md)). Açık depo, yıldız ve topluluk katkısına dayanan bölümler [ADR-0016](adr/0016-owner-decisions-closed-core-open-surface.md) K2'deki ayrı açık yüzey deposu için okunur; çekirdek kodu için değil.

Tarih: 14 Aralık 2026. Bu belge, [STRATEGY-ECOSYSTEM.md](STRATEGY-ECOSYSTEM.md) belgesinin devamıdır ve onu iki yerde düzeltir (bölüm 1). Amaç: bugün bir alıcının AISocialGEO'yu seçmesi için somut bir sebep var mı sorusuna dürüst cevap vermek, yoksa sebep üretmek ve her sebebi ölçülebilir bir vaada, bir kanıt yöntemine ve bir GitHub ticket'ına bağlamak.

Okuma kuralı: her alıntı kaynağıyla birlikte verilir; satıcı kaynaklı olanlar "çıkar çatışmalı" diye işaretlidir. "Belirtilmiyor" bir özelliğin yok olduğunu değil, okuduğum sayfada yazmadığını söyler. Sayıların bir kısmı benim simülasyonumdur ve öyle etiketlidir.

## 1. Dürüst teşhis

Bugünkü haliyle bir alıcı için AISocialGEO'yu seçme sebebi zayıf. Üç neden var:

1. Ölçümü ücretsiz ve kendi sunucunda yapan, çok daha büyük açık kaynak projeler var. [NiubiGEO](https://github.com/Albert-Weasker/niubigeo) Apache-2.0 lisanslı, 10.985 yıldızlı, "kara kutu GEO skorlarını reddet, kanıtı elinize verelim" diye konumlanıyor ve ham cevapları, atıfları, hata ve çalışma koşullarını saklayıp fark görünümü (Diff View) sunuyor. [GeoLook](https://github.com/aigclink/geolook) MIT lisanslı, 851 yıldızlı; durum analizi, teşhis, strateji, kabul ölçütlü bilet, yürütme ve doğrulama zincirini tek panoda yapıyor.
2. Ticari rakipler kapalı döngüye girdi. Önceki stratejideki "ölçerler düzeltmez" cümlesi güncel değil: [Profound Agents](https://docs.tryprofound.com/agents/faq) WordPress, Webflow, Contentful ve Sanity'ye, istenirse elle onay adımı olmadan, doğrudan yayın yapabiliyor. [Peec MCP sunucusu](https://docs.peec.ai/mcp/introduction) çoğunlukla salt okunur araçlarla birlikte istem, etiket ve marka yapılandırmasını değiştiren yazma araçları sunuyor (onay soruyor) ve [Actions](https://docs.peec.ai/actions) kanıtlı, öncelikli öneri listesi veriyor. [Maya](https://withmaya.ai/tr/pricing) "ölçer, düzeltir, raporlar" diyor ama "düzeltme"nin ne olduğunu sayfada tanımlamıyor.
3. Türkçe niş boş değil. Maya ve [Menra](https://www.menra.ai/tr/yapay-zeka-gorunurluk-platformu) Türkçe soru, Türkiye bölgesi ve Türkçe panel sunuyor; ikisi de başlangıç planını aylık 99 dolardan satıyor (Maya 50 prompt, Menra 25 prompt). GEON, Visby ve GeoMono adlı başka Türk girişimleri de arama sonuçlarında çıktı; bunların içine bakmadım.

Bu yüzden "kapalı döngü" ve "Türkçe" tek başına seçilme sebebi değildir. Seçilme sebebi, rakiplerin bugün belgelerinde göstermediği ve alıcıların yüksek sesle şikayet ettiği yerde olmalı.

## 2. Alıcı ne şikayet ediyor

| Şikayet | Kanıt | Örneklem ve çıkar çatışması |
|---|---|---|
| Metodolojiye güvenilmiyor, doğrulanamıyor | Bir perakende grubu Profound'a 10 üzerinden 8 verse de "metodolojinin arkasındaki veriye pek güvenmiyorum" diyor; bir vitamin markası bilginin doğrulanmasının ve yapılan işin etkisini anlamanın zor olduğunu söylüyor ([Alium](https://www.alium.io/research/top-complaints-ai-visibility-tools)) | Yüzlerce doğrulanmış alıcı görüşmesi, nitel; Profound kullanıcıları ağırlıkta; sayfa hiçbir satıcının ödeme yapmadığını veya düzenleyemediğini belirtiyor |
| Aynı soru her seferinde başka cevap veriyor | ChatGPT ve Google AI aynı marka listesini 100 denemede 1'den az veriyor; sıra için 1.000'de 1'den az ([SparkToro](https://sparktoro.com/blog/new-research-ais-are-highly-inconsistent-when-recommending-brands-or-products-marketers-should-take-care-when-tracking-ai-visibility/)) | Gumshoe çıkar çatışması beyan edilmiş; hakem denetimi belirtilmiyor |
| Küçük örneklemde hareketin çoğu gürültü | 12 ayrı prompt'ta %95 aralığın yarı genişliği yaklaşık 12-26 puan, saptanabilir en küçük fark 25-36 puan; "bildirilen hareketin çoğu yeniden örnekleme gürültüsü" ([Zenodo çalışması](https://zenodo.org/records/22480734)) | 4.320 gözlem; yazarın bu kategoride ticari çıkarı var |
| Aralık, varyans ve tekrar sayısı isteniyor | 102 alıcıdan 83'ü güven aralığı, varyans veya tekrar sayısı istedi ([AI Knows Us](https://www.aiknowsus.com/blog/what-do-buyers-complain-about-with-ai-visibility-tools-the-eight-complaints-and-the)) | Yayıncı bu kategoride takip aracı satıyor (çıkar çatışmalı) |
| Marka adını içeren prompt skoru şişiriyor | Marka adını içeren prompt'larla yapılan koşu markayı birinci gösterirken kör koşu göstermedi (aynı kaynak) | Tek işletme, tek test; çıkar çatışmalı |
| Anma, öneri ve hayalet atıf ayrılmıyor | İncelenen dört aracın hiçbiri öneriyi geçerken anmadan ayırmıyor; önerilerin 5'te 4'ü bağlantı taşımıyor ([eSizemore](https://apnews.com/press-release/access-newswire/press-release-dc338fa1ab09bfaa111f1dedb0882e1d)) | Ücretli basın bülteni; 8.977 cevap; yazar ölçüm sistemi öneriyor (çıkar çatışmalı) |
| Eyleme çevirmek zor | Pazarlamacıların %73'ü araç aldı, %59'u veriyi güvenle yorumlayıp eyleme çeviremiyor ([Scrunch anketi](https://ai-cdn.scrunchai.com/blog/a-dashboard-isnt-a-strategy)) | Scrunch rakip araç satıyor (çıkar çatışmalı); yöntem ayrıntısına bakmadım |
| Etki kanıtlanamıyor | Bir otel şirketi "bu satıcıların ne kadar inandırıcı olduğunu henüz bilmiyorum" diyor, bir evcil hayvan markası gelirin nasıl atfedildiğine dair açıklama almadığını söylüyor ([Alium](https://www.alium.io/research/top-complaints-ai-visibility-tools)). Sekiz aracın hiçbiri belirli bir eylemin AI görünürlüğünü oynattığını nedensel ölçmeyi belgelemiyor ([KIME](https://kime.ai/blog/agentic-ai-visibility-tools)) | KIME listedeki araçlardan birini yapıyor (çıkar çatışmalı); çıktı kalitesi test edilmedi |
| Ham cevap ve sayım hataları | Bir araçta cevap dışa aktarımı yok; bir diğerinin dışa aktarımı yalnızca tarih veriyor, bir sayfayı iki kez atıf sayıyor, görsel alt yazısındaki markayı anma sayıyor ([datairi testi](https://datairi.com/lab/best-ai-visibility-tools/)) | Tek yazar, 10 prompt, tek hesap; sınırlı ama somut |
| Fiyat birimi karışık | 15 prompt, 3 motor, 3 tekrar = 135 cevap koşusu, 15 değil ([AI Knows Us](https://www.aiknowsus.com/blog/what-do-buyers-complain-about-with-ai-visibility-tools-the-eight-complaints-and-the)). Kurumsal fiyatlandırma ve ek paketler alıcı için engel, yatırım getirisini kanıtlamak zor ([Alium fiyat yazısı](https://www.alium.io/research/what-ai-visibility-buyers-actually-pay)) | Nitel |
| Otomatik yayın riski | Reddit moderatörleri marka hesaplarını sık sık yasaklıyor ([The Verge](https://www.theverge.com/ai-artificial-intelligence/973098/reddit-ai-search-seo-marketing-brands-spam)); Google'ın spam politikası üretken AI cevaplarını manipüle etmeyi ve ölçekli içerik istismarını açıkça kapsıyor ([Google Search Central](https://developers.google.com/search/docs/essentials/spam-policies), 23 Kasım 2026'da güncel); AB AI Act madde 50, 2 Ağustos 2026'dan beri kamuyu bilgilendiren AI metnini etiketlemeyi, ancak gerçek insan incelemesi veya editoryal kontrol varsa etiketsiz yayını mümkün kılıyor ([Avrupa Komisyonu](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act)) | Resmi kaynaklar; hukuki görüş değildir |

Çıkarım: alıcının yüksek sesle istediği şey daha çok grafik değil, sayıya güvenebilmek (gürültü, kör ölçüm, doğrulanabilirlik), eyleme geçebilmek ve etkiyi göstermek. Bunların üçü de şu an ya hiçbir araçta belgelenmiş değil ya da yalnızca küçük satıcılarda var.

## 3. Rakipler belgelerinde ne gösteriyor

Aşağıdaki tablo yalnızca okuduğum sayfalara dayanır. "Belirtilmiyor" yok demek değildir.

| Araç | Fiyat (okunan sayfa) | Eylem ve yayın | Aralık ve belirsizlik | Ham cevap | Türkçe | Açık kaynak |
|---|---|---|---|---|---|---|
| Profound | Okunan belgede belirtilmiyor | Agents: içerik üretir, 4 CMS'e yayınlar, onay isteğe bağlı | Belirtilmiyor | Belirtilmiyor | Belirtilmiyor | Hayır |
| Peec AI | 95 dolar, 50 prompt ([datairi](https://datairi.com/lab/best-ai-visibility-tools/)) | Actions (öneri), MCP yazma araçları yalnızca yapılandırma için | Belirtilmiyor | Sayfada dışa aktarım yalnızca tarih veriyor (datairi) | Belirtilmiyor | Hayır |
| Otterly | 29 dolar, 20 prompt ([datairi](https://datairi.com/lab/best-ai-visibility-tools/)) | İzleme ve öneri | Belirtilmiyor | Belirtilmiyor | Belirtilmiyor | Hayır |
| Maya | 99 dolar / 50 prompt; 399 dolar / 200 prompt; 4 motor dahil ([fiyat](https://withmaya.ai/tr/pricing)) | "Düzeltir" ama tanımsız | Belirtilmiyor | Belirtilmiyor | Türkçe prompt, TR bölgesi | Hayır |
| Menra | 99 dolar / 25 prompt / 3 platform; 399 dolar / 70 prompt / 6 platform | Belirtilmiyor | Güven aralığı ve belirsizlik belirtilmiyor | Belirtilmiyor | Türkçe prompt, TR bölgesi, Türkçe panel | Hayır |
| NiubiGEO | Ücretsiz, kendi anahtarınızla; ücretli insan testi ve yayın hizmeti | Açık kaynak çekirdekte yayın yok | İstatistiksel anlamlılık belirtilmiyor | Evet, cevap ve atıf | Arayüz EN, ZH, PT-BR | Apache-2.0 |
| GeoLook | Ücretsiz | Bilet, varlık üretimi, GitHub, WordPress taslağı, X, Reddit; her yayında elle onay | Soru bazlı önce/sonra; kontrol grubu ve aralık belirtilmiyor | Evet, örnek tekrarı | Belirtilmiyor | MIT |
| Limelit Open, Elmo | Ücretsiz çekirdek | Ölçüm ağırlıklı | Limelit durum ve payda kuralı tanımlıyor | Evet | Belirtilmiyor | Apache-2.0, MIT |

Bu tablodan çıkan boşluklar (okunan sayfalara göre): belirsizlik hükmü, kontrollü etki ölçümü, onay kapısının kriptografik bağı ve doğrulama paketi, Türkçe eşleştirme doğruluğunun yayımlanmış testi, ajans çalışma akışı ve açık kaynak içinde GSC, GA4 ve MCP birleşimi. Bunlardan hiçbiri bir rakipte "yok" diye kanıtlanmadı; aşağıdaki sebepler bu yüzden birer hipotezdir ve ticket E13-T7 ile müşteri görüşmeleriyle sınanır.

## 4. Dokuz seçilme sebebi

Her sebep: alıcı acısı, rakip durumu, ölçülebilir vaat, nasıl kanıtlarız, neyi yapmayız.

### S1. "Bu değişim gerçek mi?" hükmü (Epik E7)
- Acı: hareketin çoğu gürültü ve alıcı aralık istiyor (bölüm 2).
- Rakip: Menra sayfasında belirsizlik hesabı yok; NiubiGEO ve GeoLook tekrar ve fark sunuyor ama anlamlılık hükmü yok. Aralığı göstermek tek başına fark yaratmaz; aralığı bir karar kuralına ve tasarım gücüne bağlamak farkı yaratır.
- Vaat: her metrik değişimi üç hükümden birini taşır: "gerçek değişim olası", "gürültü içinde", "tasarım güçsüz". Ekran, bu tasarımın saptayabileceği en küçük farkı (MDE) gösterir ve hedef için gereken prompt ve tekrar sayısını önerir.
- Kanıt: A/A (etkisiz) denemelerde yanlış pozitif oranı nominal alfaya yakın (E8-T4) ve güç eğrisi bu belgedeki simülasyonla uyumlu.
- Yapmayız: tek sayılı "AI skoru"; sıra konumu metriği ([SparkToro](https://sparktoro.com/blog/new-research-ais-are-highly-inconsistent-when-recommending-brands-or-products-marketers-should-take-care-when-tracking-ai-visibility/) sıra için 1.000'de 1'den az tekrar bulmuş).

### S2. Kör (markasız) görünürlük ana metrik (E7)
- Acı: marka adını içeren prompt skoru şişiriyor.
- Vaat: ana metrik yalnızca marka adı geçmeyen prompt'lar üzerindedir; markalı prompt'lar ayrı etiketle görünür; markalı oranı eşiği aşarsa uyarı çıkar. Kural testleri E1-T2'dedir, bu epik ölçü ve arayüz kararını taşır.

### S3. Anma, öneri ve hayalet atıf ayrımı (E7)
- Acı: geçerken anma ile üst öneri aynı sayılıyor.
- Vaat: cevap başına en yüksek merdiven basamağı kaydedilir: anılmadı, olumsuz anma, geçerken anma, seçenekler arasında sayılma, ilk öneri, bağlantılı öneri; ayrıca atıf var ama anma yok (hayalet atıf). Paydanın iki biçimi (tüm geçerli cevaplar, marka içeren cevaplar) açıkça etiketlenir.
- Not: kaynak ücretli bir basın bülteni; basamak tanımları bizim; yargıç doğruluğu E2-T2'de ölçülene kadar "deneysel".

### S4. Kontrollü yayın deneyi: etkiyi kanıtlayan tek akış (Epik E8)
- Acı: etki kanıtlanamıyor; sekiz aracın hiçbiri nedensel ölçümü belgelemiyor (KIME, çıkar çatışmalı).
- Rakip: GeoLook soru bazında önce/sonra gösteriyor ama kontrol grubu belirtilmiyor.
- Vaat: yayın öncesi "ön-kayıtlı" deney: müdahale prompt'ları ve eşleştirilmiş kontrol prompt'ları, tekrar sayısı, pencereler (önce 28 gün; sonra 14, 28, 56 gün) ve başarı eşiği kilitlenir. Sonuç fark-farkı (DiD) tahmini ve prompt kümeli bootstrap aralığıyla verilir; hükümler: "gözlenen etki", "etki saptanamadı (güç yeterli)", "belirsiz (tasarım güçsüz)". Kontrol grubu konularına dokunan taslaklar için girişim uyarısı çıkar.
- Neden gerekli: bölüm 5'teki simülasyon, 20 prompt ve 5 tekrarla +10 puanlık gerçek etkiyi yalnızca yaklaşık %25 olasılıkla yakaladığımızı gösteriyor; çoğu panel yine de bir delta gösterir. Biz "bu deney bunu ayıramaz" diyebilmeliyiz.
- Yapmayız: nedensellik iddiası; yalnızca "ön-kayıtlı tasarımda gözlenen fark" deriz.

### S5. Doğrulanabilir rapor paketi (E7)
- Acı: ham cevap ve sayım hataları; ham dışa aktarım alıcı için zorunlu bir şart olarak tarif ediliyor ([AI Knows Us](https://www.aiknowsus.com/blog/what-do-buyers-complain-about-with-ai-visibility-tools-the-eight-complaints-and-the), çıkar çatışmalı).
- Vaat: `aisg bundle export` cevaplar, prompt'lar, model kimlikleri ve sürümleri, zaman damgaları, kod sürümü, metrik çıktıları ve hash zincirini tek pakete koyar; `aisg verify` ağsız ortamda metrikleri yeniden hesaplayıp iddia edilenle karşılaştırır. Ajans müşterisine "sayıları kendiniz denetleyin" diyebilir.
- Sayım sözleşmesi: aynı URL bir cevapta bir kez sayılır; yalnızca görsel alt yazısında veya kaynak başlığında geçen marka anma sayılmaz; tahmini fan-out gözlenenle karışmaz (E7-T4).

### S6. Denetlenebilir güvenli yayın (Epik E9)
- Acı: otomatik yayın itibar, spam politikası ve düzenleme riski taşıyor.
- Rakip: Profound onaysız yayına izin veriyor (isteğe bağlı); GeoLook elle onaylıyor ve taslak linter'ı var ama hash bağlı onay veya yayın dosyası belirtilmiyor.
- Vaat: her yayın için (1) politika ön-denetimi (sürümlü kurallar, kaynak URL ve tarih), (2) iddia-olgu bağı kapsamı, (3) rol tabanlı ve içerik hash'ine bağlı onay, (4) yayın dosyası (kim, neyi, hangi kontrolden sonra onayladı). Topluluk platformlarına otomatik gönderim yok.
- Yapmayız: uyum garantisi vermeyiz; insan incelemesini kanıtlayan kayıt tutarız.

### S7. Türkçe-önce kanıt (Epik E10)
- Acı: Türkçe ekler (Trendyol'da, Trendyol'dan), sıradan sözcük olan marka adları, yerel dizin ve liste sayfaları.
- Rakip: Maya ve Menra Türkçe prompt ve TR bölgesi sunuyor; eşleştirme doğruluğu veya aralık belirtilmiyor.
- Vaat: yayımlanmış, en az 150 örnekli Türkçe eşleştirme külliyatı ve doğruluk raporu; Türkiye atıf haritası çalışması (20 marka, 6 sektör, açık yöntem, aralıklı sonuç); yan yana protokol; veri yerleşimi ve kendi sunucuda çalışma kılavuzu.
- Doğrulanacak hipotez: [Touch Digital](https://touchdi.com/turkiye-geo-durumu/) Türkiye'de AI trafiğinin %94,49'unun ChatGPT'ye gittiğini ve görünürlüğün liste ve dizin sayfalarınca sürüldüğünü söylüyor (19 soru x 3 motor = 55 cevap kaydı, tek tur); E10-T2 bunu daha büyük örneklemle sınar, çürütürse raporlar.

### S8. Ajansa hazır (Epik E11)
- Acı: ajanslar çok müşterili çalışma ve müşteriye sunulabilir rapor ister (hipotez; E13-T7'de sınanır). Okuduğum açık kaynak README'lerde (NiubiGEO, GeoLook) hesap veya ekip özelliği belirtilmiyor.
- Vaat: çalışma alanı ve roller, beyaz etiketli paylaşılabilir rapor, hesapsız müşteri onay bağlantısı (içerik hash'ine bağlı), aylık otomatik rapor paketi (doğrulama paketi ekli).

### S9. İlk 10 dakikada kanıtlı rapor ve maliyet şeffaflığı (Epik E12 ve E7-T6)
- Acı: karmaşık kurulum ve hatalı ilk deneyim (Scrunch'ı deneyen bir cilt bakım markası kurulumu "biraz kafa karıştırıcı" ve "biraz hatalı" buluyor, [Alium](https://www.alium.io/research/top-complaints-ai-visibility-tools)); fiyat birimi karmaşası.
- Vaat: alan adı gir, 10 dakika içinde sentetik olmayan, yöntem etiketli ilk rapor; çalışmadan önce tahmini cevap sayısı ve maliyet (koşu başına, anahtar sizin). Hedef beş kullanıcıyla ölçülür (E12-T5).

## 5. Güç simülasyonu (kendi hesabım)

Betik: [docs/research/power_sim.py](research/power_sim.py), çıktı: [power_sim_output.txt](research/power_sim_output.txt). Varsayımlar: prompt başına taban görünürlük Beta(1,4), ortalama 0,20; her pencerede r bağımsız koşu; müdahale kolunda sabit +delta etki; prompt farklarının Welch z testi; alfa 0,05; prompt'lar bağımsız ve kollar arası girişim yok. Gerçek veriyle doğrulanmadı ve gerçek dünya bu varsayımları bozacağı için sonuçlar iyimser sayılmalıdır.

| Prompt/kol | Tekrar | +5 puan | +10 puan | +15 puan | +20 puan |
|---|---|---|---|---|---|
| 20 | 5 | 0,11 | 0,25 | 0,44 | 0,70 |
| 40 | 5 | 0,15 | 0,43 | 0,77 | 0,94 |
| 40 | 10 | 0,26 | 0,74 | 0,96 | 1,00 |
| 80 | 5 | 0,26 | 0,74 | 0,97 | 1,00 |

Etki yokken (A/A) yanlış pozitif oranı 20/kol ve 5 tekrarla 0,041, 40/kol ile 0,049, 80/kol ile 0,058 çıktı (nominal 0,05). Anlamı: küçük bir marka 20 prompt ve 5 tekrarla +10 puanlık gerçek bir etkiyi 4 denemeden 3'ünde kaçırır. Çoğu panel bu durumda da bir delta çizer. Güç ekranı (E8-T3) bu bilgiyi yayından önce gösterir.

## 6. Kanıt programı: seçilmek için kanıtı yayımlamak

Rakiplerin ortak zayıflığı kontrol edilebilir veri yayımlamamak. Bunu ürünün parçası yapıyoruz:
1. Sürümlü açık metodoloji sayfası ve değişiklik günlüğü (E13-T1).
2. A/A kalibrasyon raporu: yanlış pozitif oranı (E8-T4).
3. Türkçe eşleştirme külliyatı ve doğruluk raporu (E10-T1).
4. Türkiye atıf haritası çalışması, ham veri ve doğrulama paketiyle (E10-T2).
5. Yan yana karşılaştırma protokolü: aynı Türkçe prompt seti, açık yöntem, çıkar çatışması beyanı (E10-T4).
6. Ajans raporlarına doğrulama paketi eki (E11-T4).

## 7. Eksik görünmemek için pariteler

Seçilme sebebi olmasa da "eksik" algısını doğuran maddeler (E13): zamanlanmış izleme ve fark görünümü (NiubiGEO, GeoLook); motor kapsamı matrisi (Maya dört motoru dahil sunuyor); CSV ve JSON dışa aktarım; CDN veya WAF'ın robots.txt izin verse de AI botunu engellediğini gösteren diferansiyel yoklama ve llms.txt ve JSON-LD varlık üreticisi (GeoLook'un belgelediği yaklaşım).

## 8. Yapmayacaklarımız

- Prompt başına fiyat oyunları: açık kaynak çekirdek, kendi anahtarınızla çalışır; maliyet çalışmadan önce gösterilir.
- Tek sayılı, aralıksız "AI görünürlük skoru" ve "AI sıra konumu".
- Topluluk platformlarına otomatik gönderim.
- Kanıtsız "yayın görünürlüğü artırır" vaadi.

## 9. Dalgalar ve efor

| Dalga | İçerik | Efor (kişi-gün, alt / orta / üst) | Gerekçe |
|---|---|---|---|
| A (önce) | E7-T1, T2, T4, T6; E10-T1; E12-T1, T2; E13-T1, T2, T3 (10 ticket) | 28 / 44 / 69 | Ölçüm güvenilirliği, ilk deneyim ve karar; E1 ile paralel |
| B | E7-T3, T5; E8 tamamı; E9-T1, T2, T4; E10-T2, T3; E12-T3, T4, T5; E13-T4, T5, T6, T7 (20 ticket) | 70 / 110 / 176 | Etki ve güvenli yayın, kanıt programı |
| C | E9-T3; E10-T4, T5; E11 tamamı (7 ticket) | 28 / 44 / 73 | Ölçek ve ajans |
| Toplam E7-E13 | 38 ticket (epikler #48-#54, ticket'lar #55-#93, #62 hariç) | 126 / 198 / 318 (yaklaşık 25 / 40 / 64 kişi-hafta) | |

E0-E6 ile birlikte toplam 76 ticket ve 237 / 379 / 607 kişi-gündür (yaklaşık 47 / 76 / 121 kişi-hafta). Bu çok büyük bir iş; öncelik Dalga A'dır ve Dalga B'nin sırası E13-T7 görüşmelerinden sonra yeniden belirlenir. E0-E6 ile E7-E13 arasında örtüşme var (ör. E7-T2 ile E1-T2); toplamlar bunu düşmez, bu yüzden üst sınırlar biraz şişkin olabilir.

Ticket bazında eforlar [TICKETS.md](TICKETS.md) içindedir; toplamlar benim yargımdır.

## 10. Sınırlar ve riskler

- Şikayet ve rakip kanıtlarının çoğu satıcı kaynaklı veya tek yazarlı; yönü gösterir, oranı göstermez.
- Rakip belgelerini ve fiyatlarını 14 Aralık 2026'da okudum; bu alan haftalar içinde eskiyor (E13-T6 düzenli izleme getirir).
- Dokuz sebep hipotezdir. Müşteri görüşmesi (E13-T7) onları sıralamadan yatırım kararı vermeyin.
- Simülasyon varsayımları gerçeği iyimser gösterir (bağımsız prompt, girişim yok, sabit etki).
- GEON, Visby, GeoMono, Trakkr, AthenaHQ, Scrunch ve Semrush eklentisini ayrıntılı incelemedim.
- Dağıtım ve talep tarafı bu belgede zayıftı; küresel genişletme için [GLOBAL-GTM.md](GLOBAL-GTM.md).
- Sentetik backend'ler model kalitesi kanıtı değildir; Composio yalnızca sahte taşıma ile, sağlayıcı ayrıştırıcıları canlı test edilmedi.
