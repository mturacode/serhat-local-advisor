# AISocialGEO: Ekosistem Stratejisi (GEO + SEO + Sosyal)

Tarih: 14 Aralık 2026. Bu belge kod değil strateji belgesidir: AISocialGEO'yu "tek bir GEO ölçüm aracı" olmaktan çıkarıp ölç, anla, üret, güvenle yayınla, kanıtla döngüsünü kapatan bir ekosisteme taşımanın haritası. Tüm sayılar kaynaklıdır; kaynağı zayıf olanlar açıkça işaretlenmiştir. Efor tahminleri kaynaklı veri değil, bu depodaki mevcut duruma göre yapılmış mühendislik yargısıdır ve aralık olarak verilmiştir.

> Düzeltme (14 Aralık 2026, aynı gün ikinci tur): Bu belgenin ilk sürümünde üç iddia fazla güçlüydü. (1) "Ölçerler düzeltmez" artık geçerli değil: [Profound Agents](https://docs.tryprofound.com/agents/faq) içerik üretip WordPress, Webflow, Contentful ve Sanity'ye yayınlayabiliyor; [Peec](https://docs.peec.ai/actions) öncelikli eylem listesi veriyor. (2) Türkiye nişi boş değil: [Maya](https://withmaya.ai/tr/pricing) ve [Menra](https://www.menra.ai/tr/yapay-zeka-gorunurluk-platformu) Türkçe prompt ve TR bölgesi sunuyor. (3) Açık kaynak ölçüm tarafı sandığımdan güçlü: [NiubiGEO](https://github.com/Albert-Weasker/niubigeo) ve [GeoLook](https://github.com/aigclink/geolook). Yeni konumlandırma ve gerekçesi: [DIFFERENTIATION.md](DIFFERENTIATION.md) ve [ADR-0011](adr/0011-positioning-verifiable-growth.md).

## 1. Özet

1. Pazar iki ayrı yerde kalabalık: ölçüm (Profound, Peec, Otterly, Ahrefs, Semrush ve en az altı açık kaynak proje) ve zamanlayıcı (Postiz tek başına 43 bin yıldızlı). Kapalı döngüyü artık ticari ve açık kaynak rakipler de deniyor (bkz. düzeltme notu); boş kalan yer döngünün kanıt kalitesi: denetlenebilir ölçüm, kontrollü etki ve onay izi.
2. Ölçüm tarafında rekabet fiyat ve kapsama üzerinden yürüyor ve ürün metinleri birbirine benziyor. Ölçümü tek başına satmak, kapanan bir kategoride yarışmak demek.
3. Okuduğum belgelere göre rakiplerin ortak zayıflığı şudur: ölçtükleri şeyin gerçekten ne kadar doğru olduğunu denetlenebilir biçimde göstermezler. AISocialGEO'nun Rust güvenlik çekirdeği (claim guard, onay kapısı, tamper-evident lineage) tam bu ikinci boşluğa oturuyor.
4. En büyük kredibilite riski bugün kodda: AISocialGEO ölçümü model API'leri ile yapıyor. Birkaç satıcı çalışması (Surfer'ın kendi ürününü satmak için yaptığı çalışma dahil, yani çıkar çatışmalı) arayüz ile API cevapları arasında marka örtüşmesinin düşük olduğunu bildiriyor. Bu hesaba katılmadan "zirve" iddiası kurulamaz.
5. Önerilen konum: "Güvenli, kanıtlı GEO operasyon sistemi". Ölçüm tek başına ürün değil, döngünün ilk adımı olacak.

## 2. Ekosistem haritası

```mermaid
flowchart LR
  A[Ölç<br/>prompt, motor, ülke, dil] --> B[Anla<br/>atıf, fan-out, duygu, boşluk]
  B --> C[Üret<br/>sayfa, sosyal taslak, PR planı]
  C --> D[Güvenle yayınla<br/>claim guard, onay, lineage]
  D --> E[Kanıtla<br/>AI referrer, crawler logu, GA4, GSC]
  E --> A
```

Her katmanda kimin ne yaptığı:

| Katman | Kimler | Not |
|---|---|---|
| Ölç | Profound, Peec, Otterly, Ahrefs Brand Radar, Semrush AI Toolkit, Elmo, Limelit Open, OneGlanse, getcito | Kalabalık ve ticarileşmiş |
| Anla | Elmo (fan-out, fırsatlar, duygu), Limelit (fan-out kaydı), Semrush (Brand Performance) | Öneri kalitesi farklılaşma alanı |
| Üret | Profound "AI Marketer", AthenaHQ, Trakkr, Searchable, Scrunch ([GEOHATS](https://geohats.com/blog/geo-agency-vs-ai-visibility-tool.md)); onvoyage gtm-engineer-skills; AutoGEO | Gelişen ama güvenlik katmanı zayıf |
| Yayınla | Postiz, Mixpost | Zamanlayıcılar, GEO farkındalığı yok |
| Kanıtla | GEOInflow (crawler ve referrer), searchstack, seo_otter (GSC/Bing) | Parçalı |

## 3. Rakipler

### 3.1 Ticari

| Oyuncu | Kanıtlı durum | Zayıf nokta |
|---|---|---|
| Profound | 180 milyon dolar Series D, 1,8 milyar dolar değerleme, 1.000+ kurumsal müşteri, analitikten araştırma ve içerik üretimine genişliyor ([TechCrunch](https://techcrunch.com/2026/09/15/aeo-startup-profound-hits-unicorn-valuation-raises-180m-series-d-7-months-after-last-round/)) | Kurumsal fiyat, kapalı metrik |
| Peec AI | Aylık 95, 245 ve 495 dolarlık planlar, ek modeller ücretli, günlük takip ([Shila](https://shila.so/blog/peec-ai-pricing)); yaklaşık 40 milyon dolar toplam fon ([Peec](https://peec.ai/ai-instructions)) | Ölçer, düzeltmez |
| Semrush AI Visibility Toolkit | Alan adı başına 99 dolar, 25 takipli prompt, ek 50 prompt 60 dolar ([Semrush](https://www.semrush.com/knowledge-base/en/articles/18624126-ai-visibility)) | Prompt sayısı pahalı, sosyal yayın bağı yok |
| Ahrefs Brand Radar | Özel prompt paketleri 50 dolardan, tüm modeller için 699 dolar ([Ahrefs](https://ahrefs.com/brand-radar)) | Düzeltme ve yayın yok |
| Otterly | Giriş 29 dolar ([ismybrandinai](https://ismybrandinai.com/best-geo-tools)) | Dar kapsam |

Bağımsız bir karşılaştırma ikisi için de aynı noktayı söylüyor: Semrush ve Ahrefs sayfalara düzeltme yayınlamıyor ve AI cevaplarının doğru olup olmadığını denetlemiyor ([Knowledge Company](https://knowledgecompany.ai/blog/semrush-ai-visibility-vs-ahrefs-brand-radar)). Ajanslar ayda 1.499 ile 12.000+ dolar arasında, izleyiciler 29 ile 300 dolar arasında; "üçüncü yol" olarak sayfaları yazıp yayınlayan araçlar öne çıkıyor ve hiçbir araç PR kaynaklı atıf kazandıramıyor; atıfların hareket etmesi sayfa yayınından 2 ile 8 hafta sonra ([GEOHATS](https://geohats.com/blog/geo-agency-vs-ai-visibility-tool.md)).

Pazar büyüklüğü tahminleri 370 milyon ile 1,09 milyar dolar arasında dağılıyor ([IPS](https://ipsnews.net/business/2026/12/11/10-ai-search-optimization-providers-for-chatgpt-and-google-in-2026/), [Sigmadax](https://sigmadax.com/ai-search-optimization-industry-statistics/)); bu rakamlara karar dayanağı olarak güvenmeyin.

### 3.2 Açık kaynak (yıldızlar 14 Aralık 2026'da `gh` ile okundu)

| Depo | Yıldız | Lisans | Ne yapıyor | AISocialGEO için anlamı |
|---|---|---|---|---|
| [gitroomhq/postiz-app](https://github.com/gitroomhq/postiz-app) | 43.743 | AGPL-3.0 | Sosyal zamanlayıcı, herkese açık API, NodeJS SDK, n8n ve Make entegrasyonu; ayrıca [postiz-agent](https://github.com/gitroomhq/postiz-agent) CLI | Yayın katmanını sıfırdan yazmak yerine ayrı servis olarak bağlanabilir; AGPL nedeniyle değiştirip sunuyorsanız kaynak açma yükümlülüğü doğabilir |
| [inovector/mixpost](https://github.com/inovector/mixpost) | 4.015 | belirtilmemiş | Kendi sunucunda zamanlayıcı | Laravel, ayrı yığın |
| [elmohq/elmo](https://github.com/elmohq/elmo) | 869 | MIT | Görünürlük, share of voice, duygu ve pozisyon, atıf kategorileri, query fan-out, fırsatlar, paylaşılabilir raporlar, 55 ülke ve dil, REST API, TS ve Python SDK, MCP; gerçek tüketici uygulamalarını tarayıp bazı motorlarda API kullanıyor | Ölçüm tarafında referans ürün; özellik paritesi için kontrol listesi |
| [limelit-co/open](https://github.com/limelit-co/open) | 448 | Apache-2.0 | Tek ikili dosya, SQLite, MCP, fan-out kaydı, tarayıcıya gömülü pano; duygu, halüsinasyon koruması, GSC ve GA4 yalnızca bulut sürümde | Açık çekirdek ve ücretli bulut modeli; duygu ve GSC/GA4 boşluğunu açıkça pazarlıyor |
| [ai-search-guru/getcito](https://github.com/ai-search-guru/getcito-worlds-first-open-source-aio-aeo-or-geo-tool) | 402 | n/a | Açık kaynak GEO aracı | Kıyas |
| [danishashko/geo-aeo-tracker](https://github.com/danishashko/geo-aeo-tracker) | 346 | n/a | Takipçi | Kıyas |
| [oneglanse/oneglanse](https://github.com/oneglanse/oneglanse) | 277 | MIT | Prompt'ları API yerine gerçek web arayüzlerinde (Camoufox ve Playwright) çalıştırır | Arayüz tabanlı ölçümün açık referansı |
| [yaojingang/GEOInflow](https://github.com/yaojingang/GEOInflow) | 903 | MIT | Kendi sunucunda web ve AI crawler analitiği: hangi crawler hangi sayfayı istedi, sitemap ile karşılaştırma, AI referral oturumları ve dönüşümler | "Kanıtla" katmanı için hazır tasarım; mevcut `/r/` ve referrer kodunu tamamlar |
| [cxcscmu/AutoGEO](https://github.com/cxcscmu/AutoGEO) | 242 | MIT | ICLR 2026; üretici motorların içerik tercihlerini otomatik çıkarır ve belgeyi yeniden yazar; GEO skoru ve fayda (GEU) skoru birlikte ölçülür | Skill evrimi için akademik temel; motor ve alan değişince kural çıkarımı yeniden çalıştırılmalı |
| [onvoyage-ai/gtm-engineer-skills](https://github.com/onvoyage-ai/gtm-engineer-skills) | 1.396 | MIT | Marka DNA, anahtar kelime, Reddit fırsatı, içerik mimarisi, AEO denetimi gibi birbirine zincirlenen ajan skill'leri | İçerik üretim hattı için şablon |
| [alexpospekhov/searchstack-aeo](https://github.com/alexpospekhov/searchstack-aeo) | 115 | MIT | CLI: GSC, anahtar kelime, backlink, teknik denetim, AI atıf kontrolü, AI referral | SEO ve GEO'yu tek CLI'da birleştirme örneği |
| [abdelkareemkobo/seo_otter](https://github.com/abdelkareemkobo/seo_otter) | 11 | Apache-2.0 | GSC ve Bing verisini yerel SQLite'ta tutan, 23 salt-okunur MCP aracı sunan SEO motoru; 8 büyük botun robots.txt denetimi | Salt-okunur MCP tasarımı için örnek |
| [dodopayments/dualmark](https://github.com/dodopayments/dualmark) | 128 | Apache-2.0 | Her sayfaya Markdown ikizi, llms.txt, içerik pazarlığı | Site tarafı AEO altyapısı; kendi içeriğiniz için değil müşteri siteleri için öneri maddesi |

Bu tablodan çıkan sonuç: ölçüm, takip ve MCP yüzeyi açık kaynakta zaten var; AISocialGEO'nun bunları yeniden yazması fark yaratmaz. Hiçbir açık kaynak projede (taradığım kadarıyla) ölçüm, güvenli yayın ve ilişkilendirmeyi aynı denetim kaydıyla birbirine bağlayan bir hat görmedim. Bu "görmedim" kanıt değil, sınırlı aramanın sonucudur.

## 4. Ölçüm kredibilitesi: AISocialGEO'nun en acil açığı

- OneGlanse ve Surfer arayüz ile API'nin farklı sonuç verdiğini savunuyor; Surfer 1.000 prompt ve 13.779 cevapta arayüz ile API arasında marka örtüşmesinin en fazla yaklaşık yüzde 32 olduğunu bildiriyor ([Surfer](https://surferseo.com/blog/llm-scraped-ai-answers-vs-api-results/)). Surfer kendi ürününü arayüz tarama ile sattığı için bu çıkar çatışmalı bir kaynak; bağımsız tekrarını görmedim.
- Atıf davranışı motorlar arasında çok farklı: bir çalışmada ChatGPT cevap başına 2,0 sayfa atıf verirken Gemini 10,1 ve answer-engine 0,3 sayfa verdi, answer-engine cevapların yüzde 95,8'inde hiç atıf vermedi ([arXiv](https://arxiv.org/pdf/2610.15033)). Başka bir veri setinde ise answer-engine cevap başına 13,9 atıf veriyor ([Botric](https://www.botric.ai/research/websites-ai-engines-cite-most)). İki çalışma birbiriyle çelişiyor; sorgu seti, ölçüm yöntemi ve tarih farkı olabilir. Çıkarım: tek bir "doğru" sayı yok, her ölçümde yöntem ve tarih kaydedilmeli.
- Reddit'in atıf payı kararsız: ChatGPT'de Mayıs'ta yüzde 6,8 iken Ekim'de yüzde 0,7 ([Search Engine Land](https://searchengineland.com/tracking-ai-answers-year-unexpected-findings-503814)); farklı satıcılar farklı paylar bildiriyor. Çıkarım: "Reddit'te yazın" gibi sabit stratejiler çabuk eskir, sürekli ölçüm ve zaman serisi gerekir.
- AI kaynaklı trafik küçük ama büyüyor: Ahrefs 126.535 sitede AI asistanlarından gelen trafiği yüzde 0,60, aramayı yüzde 26,57 buldu ([Ahrefs](https://ahrefs.com/benchmarks/ai-vs-search)). Sonuç: yalnızca "görünürlük" değil, gerçek ziyaret ve dönüşümle ilişkilendirme (Kanıtla katmanı) satış argümanı.

Önerilen çözüm: ölçüm kaynağını `Provider` arayüzünde açıkça etiketleyin (`api` ve `ui`), her metrikte hangi yöntemle toplandığını gösterin ve her iki yöntemi aynı prompt'larda yan yana çalıştırıp örtüşme oranını ürünün içinde ölçün. Böylece iddiayı dışarıdan kabul etmek yerine kendi verinizle test edersiniz. Arayüz taramanın ilgili hizmetlerin kullanım şartlarına uygunluğunu doğrulamadım; uygulamadan önce bir mühendislik riski olarak (hesap kısıtlaması) kayda geçmeli.

## 5. Türkiye açısından fırsat

- Türkiye'de AI araçları trafiğinin yüzde 94,49'u ChatGPT'ye gidiyor (dünya ortalaması yüzde 80,92) ([Touch Digital](https://touchdi.com/turkiye-geo-durumu/)); ayrıca [Technopat](https://www.technopat.net/2026/01/04/yapay-zeka-trafiginde-sasirtan-sonuc-turkiye-zirveye-oturdu/) ve [Dünya](https://www.dunya.com/sektorler/bilim-ve-teknoloji/turkiye-chatgpt-kullaniminda-dunya-lideri-oldu-haberi-809921) benzer sonucu aktarıyor.
- Aynı kaynakta Türk markaların AI görünürlüğünün liste ve dizin sayfaları tarafından sürüldüğü ve Gemini'nin yalnızca yüzde 11 oranında kaynak gösterdiği belirtiliyor; örneklem küçük (55 cevap), yön gösterir ama kesin değildir.
- Çıkarım (düzeltildi): Türkçe tek başına niş değil; Maya ve Menra bu alanda. Fark yaratabilecek olan, yayımlanmış Türkçe eşleştirme doğruluğu ve Türkiye atıf haritası gibi denetlenebilir kanıttır (bkz. DIFFERENTIATION.md, S7). Bunu doğrulamak için ilk ölçüm kampanyası olarak 20 Türk markası üzerinde pilot çalıştırın.

## 6. Önerilen özellik seti

Öncelik: A = fark yaratır, B = pariteyi sağlar, C = sonra.

### GEO

| Özellik | Öncelik | Not |
|---|---|---|
| Çoklu koşu, güven aralığı, share of voice, atıf analizi | Var | Bu PR ile geldi (API düzeyinde) |
| Arayüz tabanlı toplama (`ui` kaynak etiketi) ve API ile örtüşme raporu | A | Bölüm 4 |
| Query fan-out kaydı ve "kazandığınız / kaçırdığınız aramalar" | B | Elmo ve Limelit'te var |
| Duygu ve pozisyon, her yargının dayandığı pasaj | B | Yargı için ayrı model gerekir; değerlendirme kümesi şart |
| Marka algısı doğruluğu (halüsinasyon denetimi) ve düzeltme taslağı | A | Limelit bunu yalnızca bulutta sunuyor; claim guard ile doğal uyum |
| Ülke ve dil kırılımı, Türkçe öncelik | A | Bölüm 5 |
| Fırsat listesi: hangi sayfa üretilecek, hangi kaynağa girilecek | B | Atıf alan alanlar (Reddit, YouTube, listeler) motor bazında değişiyor, bu yüzden güncel veriden üretilmeli |

### SEO

| Özellik | Öncelik | Not |
|---|---|---|
| GSC ve Bing içe aktarma (yerel SQLite, 16 ay sınırını aşan geçmiş) | B | seo_otter yaklaşımı |
| AI bot erişim denetimi: robots.txt, llms.txt, JSON-LD, sitemap | B | Readiness uç noktası temel; genişletilebilir |
| Markdown ikizi ve llms.txt önerisi | C | dualmark müşteri sitesine uygulanacak öneri olarak |
| Sayfa düzeyi yeniden yazım önerisi + GEO skoru ve fayda skoru birlikte | A | AutoGEO yaklaşımı; yalnızca görünürlüğü değil bilgi doğruluğunu da ölçen çift hedef |
| Anahtar kelime, backlink verisi | C | Ahrefs ve Semrush ile yarışılmaz; MCP ile onlardan okuyun |

### Sosyal

| Özellik | Öncelik | Not |
|---|---|---|
| Taslak, claim guard, onay, ayrı yayın onayı | Var | Fark yaratan güvenlik katmanı |
| Postiz üzerinden çok ağlı yayın (X, LinkedIn, Reddit vb.) | B | Kendi zamanlayıcınızı yazmayın |
| Topluluk fırsatı: hangi subreddit ve konu başlığında yanıt vermek gerekir | B | Yalnızca öneri üretir, otomatik gönderim yok |
| Yazar adıyla uzun biçimli içerik formatı önerisi | C | Tek bir araştırma beğeni ve izlenmenin atıfa katkı vermediğini, adı belli kişilerin uzun metinlerinin atıf aldığını bildiriyor ([Info Link](https://site.info.link/research/what-gets-social-media-content-cited-by-ai-long-form-text-by-named-people-with-no-lift-from-likes-or-views)); tek kaynak, doğrulanmamış |

### Kanıtla

| Özellik | Öncelik | Not |
|---|---|---|
| AI referrer ve `/r/` kısa bağlantı tıklamaları | Var | |
| Sunucu logundan AI crawler analizi, sitemap kapsamı | A | GEOInflow tasarımı |
| GA4 dönüşüm ilişkilendirmesi | A | Limelit bunu bulutta saklıyor |
| Yayın öncesi ve sonrası görünürlük karşılaştırması (2 ile 8 hafta penceresi) | A | Atıf gecikmesi nedeniyle pencere kaydedilmeli |

### Ajan ve entegrasyon yüzeyi

REST API, TypeScript ve Python SDK ile MCP sunucusu Elmo ve Limelit'te standart. Önerim: önce salt-okunur MCP (seo_otter yaklaşımı: salt-okunur SQL, kompakt tablo çıktısı), yazma işlemlerini ise yalnızca Rust onay kapısı üzerinden açın. Bu, "ajanlar markayı bozmasın" kaygısına doğrudan yanıt.

## 7. UI: nasıl öne geçilir

Mevcut arayüz iki sayfa (ana sayfa ve rapor) ve tek bir taslak kartı bileşeninden oluşuyor; bu PR ile gelen yeni rapor alanları (güven aralığı, share of voice, atıf analizi, readiness) yalnızca API'de var, ekranda yok. Rakip arayüzlerde ortak olan ve olmazsa olmaz görülen bölümler: genel bakış kartları, share of voice sıralaması, atıf alan adları, prompt bazında motor ızgarası, fan-out, duygu, fırsatlar, paylaşılabilir rapor ([Elmo](https://github.com/elmohq/elmo), [Limelit](https://github.com/limelit-co/open)).

Önerilen ayrışma noktaları:

1. Her sayıda "nasıl ölçüldü" etiketi: yöntem (`api` veya `ui`), koşu sayısı, güven aralığı, tarih, sentetik uyarısı. Rakiplerin kapalı metriklerine karşı en ucuz fark.
2. Tek ekranda döngü: sol tarafta kaçırılan prompt, ortada üretilen taslak, sağda claim guard sonucu ve onay durumu, altta yayın sonrası görünürlük değişimi. Rakiplerde ölçüm ve yayın ayrı araçlarda.
3. Kanıt çekmecesi: her metriğe tıklayınca ham cevap, atıf URL'leri ve lineage kaydı (hash zinciri doğrulaması) açılsın.
4. Yönetici raporu: oturum açmadan açılan paylaşılabilir sayfa ve PDF; Türkçe ve İngilizce.
5. Anonim demo akışı bozulmasın; kayıt gerektirmeden ilk ölçümü gösteren mevcut yapı satış için değerli.

## 8. Mimari: ne yapılmalı, ne yapılmamalı

- Kendi zamanlayıcınızı, SEO veri tabanınızı ya da prompt veri setinizi yazmayın. Postiz, GSC/Bing ve gerekirse Ahrefs/Semrush MCP'lerini bağlayın.
- Rust çekirdeği (claim guard, onay kapısı, lineage, optimizer, skill evrimi) açık kaynak rakiplerde bulamadığım tek varlık; yatırımı burada yoğunlaştırın.
- Tarayıcı toplayıcıyı ayrı bir süreç olarak çalıştırın (kimlik bilgileri, çerezler ve ban riski izole olsun) ve çıktısını aynı `Provider` sözleşmesine yazdırın.
- Skill evrimi için AutoGEO'nun kural çıkarımı fikrini ve mevcut GEPA benzeri optimizer'ı birleştirin; her terfi ham cevaplara geri izlenebilir olsun. Geçmiş motor ve alan için çıkarılan kuralların başka motora taşınmayacağı AutoGEO README'sinde belirtilmiş, bu yüzden kurallar motor ve dil bazında ayrı tutulmalı.
- Güvenlik: yayın yetkisi hiçbir zaman ölçüm ve üretim ajanında olmamalı; "Rule of Two" yaklaşımı ([GAP-ANALYSIS](GAP-ANALYSIS.md)) burada da geçerli.

## 9. Fazlı yol haritası ve efor aralıkları

Birim: kişi-hafta, tek deneyimli geliştirici varsayımıyla (alt / orta / üst). Bunlar kaynaklı veri değil yargıdır; Faz 1 bittikten sonra gerçek hıza göre güncelleyin.

| Faz | İçerik | Efor | Çıkış ölçütü |
|---|---|---|---|
| 0. Zemin | PR #1'in birleştirilmesi; yeni rapor alanlarının arayüzde gösterimi (güven aralığı, SoV, atıf, readiness, yöntem etiketi) | 1 / 2 / 3 | Rapor ekranında her metrik yöntem etiketi taşıyor |
| 1. Ölçüm kredibilitesi | `ui` toplayıcı (ayrı süreç), API ile örtüşme raporu, Türkçe prompt seti, fan-out kaydı | 4,4 / 6,6 / 10,2 | 20 markada yan yana koşu ve yayınlanabilir örtüşme verisi |
| 2. Anlam | Duygu ve pozisyon (değerlendirme kümesiyle), halüsinasyon denetimi ve düzeltme taslağı, fırsat listesi | 4,4 / 6,8 / 10,8 | Etiketli kümede yargı doğruluğu raporu |
| 3. Kanıt | GSC ve Bing içe aktarma, crawler logu analizi, GA4 ilişkilendirme, öncesi/sonrası penceresi | 4,2 / 6,8 / 10,6 | Bir yayının 2 ile 8 hafta içindeki etkisi tek ekranda |
| 4. Yayın | Postiz bağlantısı (ayrı servis), yayın başına lineage, onay kapısı Rust'tan | 2,4 / 4,2 / 6,6 | Taslaktan yayına tüm adımlar doğrulanabilir kayıtla |
| 5. Ajan yüzeyi | Salt-okunur MCP, REST API ve SDK, paylaşılabilir rapor | 1,8 / 3,2 / 5 | Harici ajan veriyi okuyup yazamıyor |
| 6. Öğrenme | Skill evrimi (AutoGEO tarzı kural çıkarımı, motor ve dil bazında), terfi kapıları | 4 / 6,6 / 11,6 | Terfi eden skill, tutulmuş test kümesinde geri izlenebilir kazanç gösteriyor |

Toplam: yaklaşık 22 / 36 / 58 kişi-hafta (38 ticket'ın kişi-gün toplamı 111 / 181 / 289, 5 güne bölünmüş; ilk taslaktaki 22 / 39 / 66 değeri yukarıdan aşağı tahmindi, ticket kırılımı sonrası alttan yukarı değerle değiştirildi; ticket listesi: [docs/TICKETS.md](TICKETS.md)). Sıralama bilinçli: Faz 1 ve 3 kredibilite ve kanıt sağlıyor; bunlar olmadan Faz 6'nın öğrenme iddiası ölçülemez. E7-E13 eklenince toplam 76 ticket ve 237 / 379 / 607 kişi-gündür (bkz. [TICKETS.md](TICKETS.md)).

## 10. Riskler ve sınırlar

- Bu belgedeki satıcı çalışmalarının çoğu kendi ürününü satan kuruluşlardan geliyor (Surfer, Goodie, Peec ve benzeri); örneklem ve yöntem farkları sonuçları çelişkili yapıyor. Karar vermeden önce kendi verinizle doğrulayın.
- Arayüz taraması bakım yükü, hesap yasaklanması ve kullanım şartı riski taşır; bu risk ürün sahibine aittir.
- AGPL (Postiz) bağlantı biçimine göre yükümlülük doğurabilir; bu yüzden yalnızca ayrı süreç ve ağ API'si olarak kullanılır.
- Depodaki sim ve fixture sonuçları çevrimdışı simülasyondur, model kalitesi kanıtı değildir; Composio yalnızca mock aktarımla, sağlayıcı ayrıştırıcıları canlı çağrıyla sınanmadı; Dockerfile derlenmedi; ön yüz güncellenmedi; LICENSE eklenmedi (sahibinin kararı).
- Yıldız sayıları ve fiyatlar 14 Aralık 2026 tarihlidir ve hızla değişir.
- Açık kaynak araması `gh search` ile sınırlıydı; ilgili projeler kaçmış olabilir.
