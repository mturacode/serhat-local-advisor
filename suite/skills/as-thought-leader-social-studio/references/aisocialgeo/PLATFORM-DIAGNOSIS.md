# Platform teşhisi: neden seçilmiyoruz, ne eksik, hangi ilaç işe yarar

Tarih: 14 Aralık 2026. Bu belge bir tıbbi tanı mantığıyla yazıldı: şikâyet, muayene bulguları, ayırıcı tanı, istenecek testler, tedavi, yan etkiler ve prognoz. Olasılıklar benim öznel tahminimdir, ölçülmüş değildir. Kaynaklarda "okundu" sayfanın açılıp okunduğunu, "özet" yalnızca arama özetine dayandığını gösterir.

## Hüküm (kısa)

Hastalık: ölçüm motoru sağlam ama ürün üç yerde yarım. Döngü açık (ölçüyoruz, ama değiştir, ölç, öğren halkasını istatistiksel olarak dürüst kapatan bir parça yok), platform yüzeyi yok (başkaları üstüne bir şey koyamıyor) ve odak dağınık (GEO, SEO, sosyal, yayıncı, optimizer, skill evrimi aynı anda ana ürün gibi duruyor). Bunların üstünde iki kronik sorun var: hiç canlı sonuç yayımlamadık ve kitlemiz yok.

Üç önerilen ilaç için hükümler:

| Modül | Hüküm | Biçim |
|---|---|---|
| Autoresearch benzeri döngü | Dar yap | Yalnızca gürültü hükmü, holdout ve aynı pencere eşlemesi olan "Lab Loop"; korumasız gece döngüsü yok |
| Brain benzeri modül | Dar yap | Genel wiki değil, kaynak bağlı "Laboratuvar Defteri" (deney ve olgu hafızası), ablasyonla ölçülür, tutmazsa dondurulur |
| A/B | Klasik A/B yapma, eşlenmiş kontrollü ön-son yap | Klasik A/B yalnızca kendi landing ve onboarding sayfamızda |

## 1. Şikâyet

Sahibin tespiti: bizi tercih etmeleri için bir sebep göremiyor ve ekosistem bir platform etkisi yaratmıyor. Bu belgede iki soru ayrı ele alınır: neden tercih edilmiyoruz (talep tarafı) ve neden platform olamıyoruz (yapı tarafı).

## 2. Muayene bulguları

### 2.1 Depo (elimizde ne var)

| Katman | Var | Yok veya zayıf |
|---|---|---|
| Ölçüm | GEO motoru ve sağlayıcılar, Wilson aralığı, sentetik bayrağı, AI yönlendirme ayrımı, hazırlık denetimi | Canlı ölçümle doğrulanmış tek bir yayımlanmış sonuç yok; sağlayıcı ayrıştırıcıları canlıda denenmedi |
| Güvenlik | Prompt enjeksiyonu, spotlight, canary, Rule-of-Two, sayı kilidi (claimguard), hash zincirli kayıt | Dış denetim yok |
| Öğrenme | GEPA tarzı optimizer (holdout ve güvenlik kapısı), sürümlü skill deposu ve kanıt kapılı evrim, düzeltmeden ses kuralı (difflearner), marka beyni (brandbrain) | Simülasyon arka ucu; gerçek model kalitesi doğrulanmadı |
| Yüzey | CLI, FastAPI, Composio istemcisi (yalnızca sahte taşıma ile test), Telegram | Frontend güncel değil, Dockerfile derlenmedi, skill/MCP/Action paketi yok (E15 planlı) |
| Dağıtım | Plan (E14-E21) | Kitle sıfır, tasarım ortağı sıfır, lisans kararı yok (#88) |

Not: 85 Rust testi ve Python testleri kodun kendi içinde tutarlı olduğunu gösterir; ürünün işe yaradığını göstermez.

### 2.2 Pazar (Trendshift ve açık kaynak manzarası)

[Trendshift](https://trendshift.io/) (okundu, 14 Aralık 2026) günlük, haftalık, aylık ve yıllık listeler ve konu başına bir parçalanma endeksi yayımlıyor; sıralama yöntemi sayfada belirtilmiyor. Mart 2026 parçalanma endeksine göre ([özet](https://trendshift.io/insights/fragmentation/2026/3)) "Search" konusunda Agent-Reach yüzde 18,4, tobi/qmd yüzde 10,4, geo-seo-claude yüzde 7,5 ve claude-seo yüzde 4,0 paya sahip; "AI workflow" konusunda karpathy/autoresearch yüzde 12,7 ve garrytan/gstack yüzde 12,0 ile önde. Okuduğum çıkarımlar:

1. Trend olan depolar küçük ve keskin: tek bir ağrı, tek komut, başlıkta sayı, birden çok ajan ana bilgisayarı desteği.
2. GEO/SEO alanı "Search" konusunda dar bir dilimde; ilgi büyük ölçüde "ajan iş akışı" ve "ajan becerisi" tarafında. Bu, ürünün ajan yüzeyinde (E15) görünmesi gerektiği tezini destekliyor, ama tek günlük bir görüntüden çıkan gözlemdir.
3. Kalıcı büyüme ani zirve olmadan da olabiliyor: [everyinfra/seo-skills](https://github.com/everyinfra/seo-skills) (okundu) 1,4 bin yıldız, tek skill, 18 dil pazarı, 56 betik, 672 altın test, 10'dan fazla ajan ana bilgisayarı; Trendshift sayfasının özetine göre 38 günde yaklaşık 1.234 yıldız aldı ve ilk 25'e girmedi.

Rakip ve ilham repoları (okundu, yıldız sayıları okuma anındaki değerdir):

| Repo | Ne yapıyor | Sonucu nasıl ölçüyor | Bizim için boşluk |
|---|---|---|---|
| [karpathy/autoresearch](https://github.com/karpathy/autoresearch) (102 bin yıldız) | Ajan tek dosyayı değiştirir, sabit 5 dakika, tek donmuş ölçüt, iyiyse tut | Doğrulama ölçütü (val_bpb), ucuz ve neredeyse gürültüsüz | Ölçüt gürültülü olunca aynı mantık bozulur (bölüm 3) |
| [ericosiu/ai-marketing-skills autoresearch](https://github.com/ericosiu/ai-marketing-skills/tree/main/autoresearch) | Pazarlama metni varyantları, 5 simüle uzman paneli skoru, hedef 80 | Simüle panel; trafik veya A/B gerekmez diyor | Gerçek ölçüm ve gürültü yönetimi yok |
| [undertap/autoresearch-content](https://github.com/undertap/autoresearch-content) (2 yıldız) | 20'den fazla yapay persona gönderiyi puanlar | Persona skoru | Gerçek kitle doğrulaması belirtilmiyor |
| [Agent-Analytics/autoresearch-growth](https://github.com/Agent-Analytics/autoresearch-growth) (4 yıldız) | İç döngü aday üretir, dış döngü insan onaylı gerçek A/B | Gerçek davranış; birincil olay, vekil olay, koruma ölçütleri | İstatistik yöntemi belirtilmiyor |
| [mverab/eGEOagents](https://github.com/mverab/eGEOagents) (224 yıldız, MIT) | Analiz, sıralama, yeniden yazma, indeksleme; bağlantı ve sayı düşürmeyi reddeden uygunluk kapısı | LLM-sıralayıcı vekil; README bunun gerçek ChatGPT veya answer-engine sıralaması olmadığını söylüyor; 10 sorguda 5 anma tek anlık görüntü | Gerçek motor ölçümü ve trend yok |
| [Trusgent/OpenGEO](https://github.com/Trusgent/OpenGEO) (1 yıldız, MIT) | Ölç, boşlukları aksiyon özetine çevir, atıflanabilir blok üret, aynı prompt'larla yeniden ölç | Anma, atıf, share of voice farkı | Gürültü ele alınmıyor |
| [Mrrqaz/ai-search-os](https://github.com/Mrrqaz/ai-search-os) (0 yıldız) | Yedi aşamalı kurgusal referans uygulama | Kurgusal veri | Kanıt etiketleme fikri iyi, ama gerçek veri yok |
| [arXiv 2603.09296](https://arxiv.org/html/2603.09296v1) (AgentGEO) | Atıf alınmayan sayfayı atıf alan rakiple karşılaştırır, başarısızlığı sınıflar, hedefli onarım yapar | İkili atıf; MIMIQ'te eğitim ve bekletilmiş sorgular; makale bağıl atıf oranında yüzde 40'ın üzerinde artış ve içeriğin yaklaşık yüzde 5'inin değişmesini bildiriyor (makalenin iddiası, bağımsız yineleme görmedim) | Mantığı ürüne almak için en iyi akademik çerçeve |

Gözlem: kapalı döngü (ölç, müdahale et, yeniden ölç) fikri artık yaygın. Boş kalan yer, bu döngüyü gerçek motor ölçümüyle ve gürültüyü hesaba katan bir karar kuralıyla çalıştıran açık kaynak parça. Bu bir hipotezdir; bu alandaki her depoyu taramadım.

[RankSpotAI/awesome-seo-agent-skills](https://github.com/RankSpotAI/awesome-seo-agent-skills) (okundu) "doldurulması gereken boşluklar" olarak şunları sayıyor: log dosyası analizi (hangi bot neyi taradı), ölçekte iç bağlantı grafı, hreflang ve uluslararası SEO, taşıma ve yönlendirme haritalama, şema doğrulama (Google zengin sonuç gereksinimlerine karşı) ve CMS'e özgü skill'ler. Ayrıca çoğu SEO skill'inin veri değil talimat olduğunu söylüyor. Bu liste bir öneri kaynağıdır, pazar talebi kanıtı değildir.

### 2.3 Kanıt: gürültülü ölçütte "tut veya at" döngüsü (kendi simülasyonum)

[Thomas Peham'ın deney yazısı](https://thomas-peham.com/articles/geo-experiments) haftalık AI görünürlüğünün kendi başına yaklaşık yüzde 19 oynadığını bildiriyor (özet düzeyi, önceki turdan). Böyle bir ölçütte autoresearch tarzı döngü (aday, ölçüm, daha önce saklanan en iyi skordan yüksekse tut) ne yapar? [docs/research/ratchet_sim.py](research/ratchet_sim.py) bunu simüle ediyor. Varsayımlar: prompt başına taban görünürlük Beta(1, 4), her ölçümde ortak motor durumu çarpanı (log-normal, sigma 0,15, seçilmiş bir değer), adayların yüzde 80'i gerçekte etkisiz, yüzde 20'si mutlak +0,03 etkili, 30 tur, 300 tekrar, sabit tohum.

| Prompt ve tekrar | Naif: tutulanların etkisiz payı | Naif: görünen / gerçek kazanç | Dürüst: gerçek adayı yakalama | Dürüst: tutulanların etkisiz payı | Dürüst: gerçek kazanç |
|---|---|---|---|---|---|
| 30 prompt, 3 tekrar | yüzde 65 | 0,156 / 0,039 | yüzde 10 | yüzde 54 | 0,018 |
| 100 prompt, 5 tekrar | yüzde 63 | 0,134 / 0,046 | yüzde 30 | yüzde 25 | 0,053 |
| 300 prompt, 5 tekrar | yüzde 62 | 0,136 / 0,051 | yüzde 63 | yüzde 13 | 0,114 |

Naif döngü her büyüklükte tutulan değişikliklerin yaklaşık üçte ikisini etkisiz değişiklikten seçiyor ve görünen kazancı gerçeğin yaklaşık 2,7 ila 4 katı gösteriyor (kazananın laneti). Dürüst politika (aday ve taban aynı pencerede eşli ölçülür, eşli fark için bootstrap alt sınırı sıfırın üstünde olmalı ve ayrı bir holdout kümesi doğrulamalı) yalnızca yeterli ölçümle işe yarıyor: 30 promptta gerçek adayların yalnızca onda birini yakalıyor. Bu simülasyon doğrulanmamış varsayımlara dayanır; yön güvenilirdir, mutlak sayılar değildir.

## 3. Ayırıcı tanı

Olasılık sütunu, "bu faktör seçilmememizin önemli bir nedeni" önermesine verdiğim öznel tahmindir.

| Hipotez | Olasılık | Lehine | Aleyhine | Ayırt eden test |
|---|---|---|---|---|
| H1 Kitle ve dağıtım yok | yüzde 90 | Özel depo, sıfır kullanıcı; trend depolar tek komut ve ana bilgisayar desteği sunuyor | Yok | E20 kitle eşikleri ve E20-T10 tasarım ortakları |
| H2 Yayımlanmış canlı sonuç yok | yüzde 85 | Bütün iddialar simülasyon ve plan; eGEOagents bile gerçek bir anlık görüntü yayımlamış | Yok | E14-T3 ön-kayıtlı deney, E16-T1 canlı ölçüm sayfası |
| H3 Döngü açık, kapatan rakip dürüst değil | yüzde 60 | Rakiplerin ölçüsü simüle panel veya vekil; hiçbirinde gürültü hükmü belirtilmiyor; bölüm 2.3 | Alanı taramam eksik; kapalı kaynak ürünler (Profound vb.) bunu yapıyor olabilir | Lab Loop pilotu (E22-T5) |
| H4 Odak dağınık | yüzde 65 | Aynı depoda ölçüm, sosyal yayın, Telegram, optimizer, skill evrimi | Evrim ve optimizer aynı kanıt omurgasını paylaşıyor, tamamen ayrı değil | Odak kararı ve dondurma listesi (E24-T1) |
| H5 Platform yüzeyi yok | yüzde 70 | Başkalarının yazabileceği şema, eklenti kaydı, topluluk deney kaydı yok | E19-T1 adaptör SDK'sı planlı | E24-T2, T3, T4 |
| H6 Talep yetersiz (GEO'ya ihtiyaç az) | yüzde 25 | Nedensel çalışmaların ikisi sıfır etki buldu ([Something Inc.](https://somethinginc.com/blog/ai-citations-evidence-review-2026/)) | Alıcı kanıtı ve fiyat piyasası var ([AEO Chart](https://aeochart.com/research/2026-aeo-pricing-benchmark), 32 araç, medyan 84 dolar) | Müşteri görüşmeleri (#93), E18-T3 triyaj |
| H7 Rakip kalitesi bizden yüksek | yüzde 30 | everyinfra 672 altın test ve 18 pazarla ağır silahlı | Onun alanı SEO-ağırlıklı, bizim ölçüm ve kanıt omurgamız farklı | Yan yana özellik ve kalite karşılaştırması (E24-T6) |

Birden fazla hipotez aynı anda doğru olabilir; olasılıklar toplanıp yüz yapılmaz.

## 4. Üç ilacın değerlendirmesi

### 4.1 Autoresearch benzeri döngü

Endikasyon: gürültüsüz veya gürültüsü kontrol edilebilir bir ölçüt varsa güçlü (kaynak: [autoresearch](https://github.com/karpathy/autoresearch): tek dosya, sabit bütçe, donmuş ölçüt, tut veya at). Bizim ölçütümüz gürültülü. Bölüm 2.3'ün sonucu, korumasız döngünün gürültüyü iyileşme diye kutlayacağını gösteriyor.

Yan etkiler: kazananın laneti, Goodhart (ölçütün kendisi için optimizasyon, ör. motoru kandıran uydurma istatistik; [redreamality'nin yazısında](https://redreamality.com/blog/generative-engine-optimization-geo-trust-citation-chain/) bir kişinin uydurma istatistik sayfalarıyla ChatGPT'de görünürlük kazandığı anlatılıyor; bu tür bir sinyali optimize eden döngü aynı tuzağa düşer), maliyet (her ölçüm ücretli çağrı), simüle panel skoruna güvenme.

Hüküm: dar yap. Çekirdek şunları korur: donmuş ölçüt dosyası, bütçe tavanı, ölçüt ve aday aynı pencerede eşli ölçülür, gürültü hükmü (E7-T1), holdout prompt kümesi, yerelleştirilmiş düzenleme sınırı (AgentGEO'nun yaklaşık yüzde 5'lik düzenleme yaklaşımına benzer), uygunluk kapısı (eGEOagents'ın sayı ve bağlantı koruması ve bizim claimguard'ımız), hash zincirli deney defteri. Simüle panel skoru yalnızca etiketli ön filtre olabilir, tut kararında kullanılamaz. Yeterli ölçüm gücü yoksa döngü başlamaz ve bunu açıkça söyler.

Bırakma koşulu: dört haftalık pilotta (E22-T5) dürüst politika bekletilmiş sorgularda naif politikadan daha iyi bir bekletilmiş sonuç göstermezse veya yeterli güç sağlanamıyorsa özellik "deneysel" etiketine iner.

### 4.2 Brain benzeri modül

Endikasyon: ajanlar her koşuda aynı hatayı tekrarlıyor ve marka olguları tutarsız oluyorsa. Depoda zaten brandbrain ve difflearner var; yeni bir şey icat etmeden genişletilir.

Kanıt ve karşı kanıt: [Karpathy'nin llm-wiki fikri](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) (okundu) ham kaynak, LLM'in tuttuğu wiki ve şema katmanlarını, ayrıca düzenli lint (çelişki, bayat iddia, yetim sayfa) öneriyor; fikrin kendisi için kontrollü bir değerlendirme yok ve yorumlarda ingest maliyetinin kazancı karşılamayabileceği söyleniyor. Kullanıcının kendi bilgi sayfasındaki bellek derleme notlarına göre (doğrulamadığım ikincil notlar) derleme maliyeti ölçülebilir ve yüksek olabilir, ayrıca ham günlüklerde düz ajan araması bazı karşılaştırmalarda graf tabanlı belleği geçti. Çıkarım: genel amaçlı wiki yerine dar ve ucuz bir yapı.

Yan etkiler: bayat olgu, kirlenme (yanlış ders kalıcılaşır), derleme maliyeti, kapsam kayması.

Hüküm: dar yap. "Laboratuvar Defteri": yalnızca üç tür kayıt, olgu (kaynağı ve geçerlilik tarihiyle), deney (ön-kayıt, hüküm, ham veri bağı) ve ders (hangi başarısızlık sınıfında ne işe yarayıp yaramadığı). Okuma önce metin araması ve dizinle; vektör ancak ölçülmüş kazançla. Her derleme maliyet bütçesi altında. Ablasyonla ölçülür.

Bırakma koşulu: defter açık ve kapalı karşılaştırmasında aday kabul oranı veya tekrarlanan başarısız deneme sayısı belirgin iyileşmiyor ve token maliyeti artıyorsa dondurulur (E23-T4).

### 4.3 A/B benzeri modül

Klasik A/B (trafiği ikiye böl) yapay zekâ motorlarındaki atıf için uygulanamaz: motorun hangi sayfayı atıflayacağını biz bölemeyiz ve ölçüt dışarıda. Karşılığı, eşlenmiş sayfa grupları, kontrol grubu, taban süresi ve fark-farkı tahmincisi (E8) ve A/A kalibrasyonu. Bu zaten planlı ve doğru araç. Klasik A/B yalnızca ürünün kendi sayfalarında anlamlı: landing, onboarding, canlı ölçüm sayfasının dönüşümü (E24-T7).

Hüküm: "A/B modülü" olarak ayrı bir ürün yapma; deney altyapısını (E8) tek bir kayıt biçimiyle hem eşlenmiş kontrollü deneye hem de kendi sayfa A/B'mize hizmet edecek şekilde tut.

## 5. Tedavi planı

Sıra, hastalığın nedenine ve bağımlılığa göre. Ayrıntılar GitHub'da açılan üç epikte (E22, E23, E24; ADR-0013 ve [SPEC-E22-E24](specs/SPEC-E22-E24-kapali-dongu-platform.md)).

1. Önce odak (E24-T1) ve pazar radarı (E24-T6): ne dondurulduğunu ve neye bakıldığını yaz.
2. Kapalı döngünün omurgası: başarısızlık teşhisi (E22-T1), Lab Loop çekirdeği (E22-T2), aday üretimi ve uygunluk kapısı (E22-T3), ratchet simülasyonunun CI'ya alınması (E22-T4).
3. Platform sözleşmesi: Run Record v1 şeması (E24-T2), eklenti kaydı (E24-T3), topluluk deney kaydı (E24-T4).
4. Defter (E23-T1, T2, T3) ve ablasyon (E23-T4) ancak Lab Loop çalıştıktan sonra; defterin gerçek veriye ihtiyacı var.
5. Boşluk dolduranlar (E24-T5): önce log analizi ve şema doğrulama.
6. Gerçek pilot (E22-T5) ve kendi sayfamızda klasik A/B (E24-T7).

## 6. Yapmayacaklarımız

- Korumasız gece döngüsü. Ölçüt gürültüsü bilinmeden "ajan uyurken optimize etsin" yok.
- Simüle panel veya persona skorunu tut kararı yapmak.
- Genel amaçlı vektör bellek veya "ikinci beyin". Önce dar defter.
- Yeni sosyal platform bağlayıcıları ve yeni yayın özellikleri, çekirdek kanıt döngüsü çalışana kadar (E24-T1 ile dondurulur).
- Sahte yıldız, oy veya yorum (E20-T9).

## 7. Prognoz ve dürüst sınırlar

- Bu belgedeki olasılıklar öznel; hipotezleri ayıracak testler müşteri görüşmeleri (#93), tasarım ortakları (E20-T10) ve ön-kayıtlı deneylerdir.
- Kaynakların çoğu satıcı çıkarlı, blog düzeyinde veya özet düzeyindedir; Trendshift'in sıralama yöntemi belirtilmiyor ve bu alandaki GitHub yıldızları şişirilmiş olabilir. Trendshift gözlemi tek günlük görüntüye dayanır.
- Simülasyon doğrulanmamış varsayımlara dayanır; sonuçlar yönü gösterir.
- Efor tahminleri benim yargımdır. Ön koşullar sahipte: hesaplar ve ısınma (E20-T3), ilk 10 tasarım ortağı (E20-T10), lisans kararı (#88), pilot için bir site ve ölçüm bütçesi.
- AgentGEO'nun sayıları makalenin kendi iddiasıdır ve bizim ortamımızda yinelenmedi.

## Kaynaklar

Okunan: [Trendshift](https://trendshift.io/), [karpathy/autoresearch](https://github.com/karpathy/autoresearch), [ericosiu autoresearch](https://github.com/ericosiu/ai-marketing-skills/tree/main/autoresearch), [undertap/autoresearch-content](https://github.com/undertap/autoresearch-content), [Agent-Analytics/autoresearch-growth](https://github.com/Agent-Analytics/autoresearch-growth), [eGEOagents](https://github.com/mverab/eGEOagents), [OpenGEO](https://github.com/Trusgent/OpenGEO), [ai-search-os](https://github.com/Mrrqaz/ai-search-os), [arXiv 2603.09296](https://arxiv.org/html/2603.09296v1), [llm-wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), [everyinfra/seo-skills](https://github.com/everyinfra/seo-skills), [awesome-seo-agent-skills](https://github.com/RankSpotAI/awesome-seo-agent-skills), [awesome-autoresearch](https://github.com/webfuse-com/awesome-autoresearch). Özet düzeyi: [Trendshift Mart 2026 parçalanma endeksi](https://trendshift.io/insights/fragmentation/2026/3), [Peham](https://thomas-peham.com/articles/geo-experiments), [Something Inc.](https://somethinginc.com/blog/ai-citations-evidence-review-2026/), [AEO Chart](https://aeochart.com/research/2026-aeo-pricing-benchmark). Önceki turlardaki kaynakların tamamı için [GLOBAL-GTM.md](GLOBAL-GTM.md).
