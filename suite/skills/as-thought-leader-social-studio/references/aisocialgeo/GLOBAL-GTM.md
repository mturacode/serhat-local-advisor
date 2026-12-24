# Küresel Dağıtım ve Seçilme Stratejisi

> Lisans notu (14 Aralık 2026): çekirdek depo tüm hakları saklıdır ([ADR-0015](adr/0015-license-all-rights-reserved.md)). Açık depo, yıldız ve topluluk katkısına dayanan bölümler [ADR-0016](adr/0016-owner-decisions-closed-core-open-surface.md) K2'deki ayrı açık yüzey deposu için okunur; çekirdek kodu için değil.

Durum: 14 Aralık 2026. Bu belge önceki planın üç eksiğini düzeltir: plan Türkiye ağırlıklıydı, ölçüm merkezliydi ve bir dağıtım motoru yoktu. Burada küresel pazar, talep kanıtı, segmentler, seçilme sebepleri, kanal planları, sıralama, ölçütler ve bırakma koşulları yer alır. Her iddia bir kaynağa bağlıdır; kaynağın türü (tam sayfa okundu, arama özeti, satıcı iddiası) yanında belirtilir. İş kalemleri E14-E21 epiklerinde ticket olarak açıldı ([TICKETS.md](TICKETS.md)); tasarım kararı [ADR-0012](adr/0012-global-distribution-and-evidence-lab.md), teknik ayrıntı [SPEC-E14-E21](specs/SPEC-E14-E21-kuresel-dagitim.md).

## Dürüst başlangıç

Şu an dışarıdan bakan biri bizi seçmek için güçlü bir sebep görmez. Üç neden var:

1. Aynı işi yapan çok sayıda ürün var ve çoğu ücretsiz bir katman sunuyor. [AEO Chart](https://aeochart.com/research/2026-aeo-pricing-benchmark) 32 aracı inceledi: 27'si fiyat yayımlıyor, ücretli başlangıç 19 ile 330 dolar arasında, ortanca 84 dolar, 32 aracın 26'sı ücretsiz katman veya deneme sunuyor (tam sayfa okundu, 12 Aralık 2026).
2. Açık kaynak tarafta da kalabalık: [claude-seo](https://github.com/AgriciDaniel/claude-seo) 35,7 bin yıldız (MIT), [NiubiGEO](https://repoworthy.com/niubigeo) 96 günde 10,7 bin yıldız (Apache-2.0). Bu sayıların bir kısmı şişirilmiş olabilir; [Stringers](https://stringers.io/en/github/gh_Fangx-AI__geo-doctor.html) geo-doctor için yıldızların çoğunun toplu açılmış hesaplardan geldiğini yazıyor (arama özeti düzeyinde).
3. Alıcı şüpheci. [GrowMarketingPro'nun Reddit okuması](https://growmarketingpro.com/blog/reddit-ai-visibility-tools-study) 29 konu ve 977 yorumda fiyat kaygısını 11, veri güvenilirliğini 9, tek seferlik kontrolü 7 ve iş sonucuna bağlanmayan görünürlüğü 10 konuda buldu; üst yorumlar GEO'yu "SEO 2.0" diye niteliyor ve GSC ile Bing'in yettiğini söylüyor (tam sayfa okundu).

Bu yüzden strateji "daha çok özellik" değil, bir kitleye net bir sebep sunmak ve o kitleye ulaşmaktır.

## Pazar haritası

| Katman | Kimler | Fiyat ve model | Bizim için anlamı |
|---|---|---|---|
| Kurumsal izleme | Profound ve benzerleri | [Profound self-serve planlarını Eylül 2026'da kaldırdı; kurumsal ortanca yaklaşık yılda 36 bin dolar](https://apiserpent.com/blog/profound-pricing-2026) (ikincil kaynak) | Küçük ekipler için boşluk |
| Orta pazar | Peec, Otterly, AthenaHQ, Rankscale | Otterly Lite 29 dolar/15 günlük prompt, Peec 95-495 dolar, AthenaHQ Başlangıç 295 dolar, Rankscale Pro 99 dolar ([AEO Chart](https://aeochart.com/research/2026-aeo-pricing-benchmark)) | Fiyat sezgisi: aylık 100 doların altı |
| Platform içi | HubSpot | [Ücretsiz AEO Grader ve 50 dolar/ay, 25 prompt](https://aeoupdates.com/articles/hubspot-enters-aeo-market); [Grader canlı sorgu değil, LLM öz-değerlendirmesi ve forma bağlı](https://aeoupdates.com/articles/hubspot-aeo-grader-reverse-engineered) (ikincil kaynak) | Ücretsiz ve gerçek ölçüm farkı açık |
| Geliştirici/ajan | claude-seo, OpenAEO, awesome listeleri | Açık kaynak, ücretsiz; paralı topluluk veya eklenti ([OpenAEO](https://stringers.io/en/github/gh_wespreadjam__openaeo.html): 140 dolar/ay) | Dağıtım örnekleri; ortaklık alanı |
| Açık kaynak izleme | GEOFlow, GEOInflow, Elmo, GEORank, NiubiGEO | MIT, Apache, AGPL karışık ([awesome-ai-search-visibility](https://github.com/sasateguh/awesome-ai-search-visibility)) | Listeye girme kuralları net |

Kaynakla ilgili not: [supermarketers.ai](https://www.supermarketers.ai/aeo/best-ai-visibility-tools) cevap başı fiyatı Peec için yaklaşık 0,021, Otterly Lite için 0,0145, Scrunch Core için 0,0167, AthenaHQ için 0,082 dolar olarak hesaplıyor ve kendin yap yolunu liste fiyatıyla yaklaşık 0,0015 dolar tahmin ediyor (yazarın aritmetiği, fatura doğrulaması yok). [AEO Chart](https://aeochart.com/research/2026-aeo-pricing-benchmark) 32 aracın 22'sinin cevapları nasıl topladığını açıklamadığını ve hiçbirinin Apple Intelligence, Rufus, You.com, Brave AI ve SearchGPT için doğrulanmış kapsam vermediğini bildiriyor.

## Talep kanıtı ve kanıt eksikliği

Talep gerçek ama kalitesiz: insanlar "GEO işe yarıyor mu" sorusuna cevap arıyor. Kanıt tarafı zayıf.

- [Something Inc.](https://somethinginc.com/blog/ai-citations-evidence-review-2026/) sekiz müdahaleyi inceledi; yalnızca ikisinde nedensel tasarım var ve ikisi de boş sonuç: Profound'un markdown çalışması (381 sayfa, 6 site, yaklaşık %16, anlamlı değil) ve Ahrefs'in JSON-LD fark-içinde-fark çalışması (AI Overviews -%4,6, AI Mode +%2,4, ChatGPT +%2,2).
- [SE Ranking](https://seranking.com/blog/llms-txt/) yaklaşık 300 bin alan adında llms.txt benimsemesini %10,13 buldu ve atıfla ilişki bulamadı.
- [MDPI çalışması](https://www.mdpi.com/2504-2289/10/12/423) 200 sayfada paketli GEO için +%210 buldu; ama eski modeller ve bileşen etkisi yok.
- [Peham](https://thomas-peham.com/articles/geo-experiments) ortanca haftalık atıf değişiminin yaklaşık %19 olduğunu, başlığa "2026" eklenen sayfalarda +%56 ve +%61 görülürken dokunulmayan sayfanın +%63 çıktığını gösterdi.
- [redreamality](https://redreamality.com/blog/generative-engine-optimization-geo-trust-citation-chain/) sahte istatistik ve şişirilmiş araç tanımlarının ajan kararlarını bozduğunu anlatıyor (kendi bildirimi, çıkar çatışması olabilir).

Sonuç: "bu işi ciddiye alıp ölçülü ve aralıklı konuşan, boş sonucu da yayımlayan" boş bir pozisyon var. Bu pozisyon bizim ana farkımız olabilir; ama henüz kimse bunu doğrulamadı, hipotez.

## Hedef segmentler

| Segment | Neden ilgilenir | İlk temas | Başarı işareti |
|---|---|---|---|
| Geliştirici aracı kurucuları ve ajan kullanıcıları | Kod ajanı hangi aracı öneriyor sorusu somut, ölçülebilir | GitHub, HN, X, skill kayıt defterleri | Kurulum ve ilk rapor |
| SEO ajansları | Müşteriye kanıt göstermek zorunda | Bülten, LinkedIn, ortaklıklar | İki ajans tasarım ortağı |
| Kurum içi pazarlamacılar | Yöneticiye "GEO'ya yatırım yapalım mı" cevabı | Reddit, LinkedIn, canlı ölçüm sayfası | Triyaj raporunu paylaşma |
| Şüpheciler (SEO'cular, analistler) | "GEO sahte mi" sorusunun dürüst cevabı | Kanıt haritası, Gürültü Raporu | Atıf ve yeniden üretim |
| Türkiye | Yerel dil ve ülke kırılımı ekstra değer | Yerel topluluklar, E10 | En az üç yerel ortak |

Türkiye ikincil kalır; küresel kitlenin ilk ihtiyacı dilden bağımsız kanıt ve araçtır.

## Seçilme sebepleri (G1-G8)

Bunlar hipotezdir. Kanıtı onları destekleyen veriler, güvenilirliği ise müşteri görüşmeleri (E20-T10, E13-T7) belirleyecek.

- G1. Şüphecinin aracı. Dürüst hüküm, boş sonuçların yayımlanması, "GEO sana lazım mı" triyajı. Kanıt: yukarıdaki kanıt eksikliği; Reddit okuması. Ticketlar: E14, E18-T3.
- G2. Cevap başı şeffaf maliyet, platform ücreti yok (kendi API anahtarını getir). Kanıt: 6-55 kat fark iddiası (satıcı karşılaştırması). Ticketlar: E16-T3, E16-T4.
- G3. Ajanın içinde çalışır: skill, MCP, GitHub Action, CLI. Kanıt: [Evil Martians](https://evilmartians.com/chronicles/publishing-agent-skills-discovery-index) keşif dizini biçimi; claude-seo'nun marketplace dağıtımı. Ticketlar: E15.
- G4. Gerçek canlı ölçüm, öz-değerlendirme değil; kayıtsız ücretsiz ölçüm ve doğrulanabilir kart. Kanıt: HubSpot Grader teardown. Ticketlar: E16.
- G5. Açık laboratuvar: ön-kayıtlı deneyler, ham veri, replikasyon kiti. Kanıt: nedensel çalışma sayısı çok az. Ticketlar: E14.
- G6. Kod ajanı öneri izleyici: yardımsız seçim protokolü. Kanıt: [Amplifying](https://amplifying.ai/research/claude-code-picks) (2.430 yanıt, çıkarma %85,3, bir modelde Prisma %79'dan %0'a; satıcı, ücretli panel). Ticketlar: E17.
- G7. Sonuç döngüsü: "Nasıl duydunuz" ve sunucu logu ile GA4 arasındaki fark ([AgentRail](https://www.agentrail.co/blog/coding-agent-recommendations): 56 karşı 5, ikincil). Ticketlar: E18.
- G8. Topluluk adaptörleri ve dil/motor genişliği. Ticketlar: E19.

Her sebebin tek başına yeterli olmadığını kabul ediyoruz; amaç bir kitlenin birden fazla sebeple bizi tercih etmesi.

## Kanal planları

Kanal tahminleri blog ve küçük gözlemsel örneklere dayanır; kural metinleri uygulamadan önce platformun kendi sayfasından okunacak.

### GitHub

- Rakamlar: claude-seo 30 bin yıldıza [282 günde, 53 katkıcıyla](https://www.skool.com/ai-marketing-hub/claude-seo-hit-30000-stars-thank-you) ulaştı; OpenAEO önce bir kontrol listesiyle [10.221 yer imi](https://stringers.io/en/github/gh_wespreadjam__openaeo.html) aldı, sonra eklentiyle iki günde yaklaşık 650 yıldız (X üzerinden; kendi bildirimi).
- Plan: tek ekran README, 60 saniyelik demo, tek komut kurulum (E20-T1); yer imine değer varlık (kanıt haritası) önce, araç sonra (E20-T2); mevcut skill depolarına uzantı ve ortaklık (E15-T4).
- Liste uygunluğu: [awesome-ai-search-visibility](https://github.com/sasateguh/awesome-ai-search-visibility) en az 20 yıldız, son 365 gün içinde push, fork olmama ve açıklama şartı arıyor; kategoriler izleme 23, denetim 17, llms.txt 11, agent-skills 11, araştırma 4 depo. Kural sağlanmadan başvuru yok (E19-T4, E20-T8).
- Yıldız ilkesi: satın alma yok. [LaunchRepo](https://launchrepo.dev/blog/earn-github-stars/) StarScout çalışmasından yaklaşık 6 milyon şüpheli sahte yıldız ve silinmiş depolar bildiriyor.

### Hacker News

- Kurallar: [Show HN](https://news.ycombinator.com/showhn.html) denenebilir olmalı, tercihen kayıtsız, blog yazısı ve açılış sayfası uygun değil; [yönergeler](https://news.ycombinator.com/newsguidelines.html) oy istemeyi yasaklıyor.
- Veri: [arXiv 2511.04453](https://arxiv.org/html/2511.04453) 138 çiftte Show HN etiketinin anlamlı avantaj sağlamadığını, 12:00-17:00 UTC'nin daha iyi olduğunu söylüyor (gözlemsel). [SaaSCity](https://saascity.io/blog/show-hn-vs-launch-hn-12-month-commercialization-study) binlerce gönderide GitHub'a doğrudan açılışların ticarileşme oranını %0,56, ürün sitelerininkini %17,7 buluyor. HN yıldız getirir, gelir getirmez.
- Plan: önce Gürültü Raporu normal hikâye olarak, sonra kayıtsız canlı ölçüm sayfası Show HN olarak; yanıt kitabı hazır (E20-T4).

### Product Hunt

- Hazırlık: [Foundra](https://www.foundra.ai/key-reads/product-hunt-playbook-first-time-founders-2026-after-algorithm-shift) yaklaşık 500 takipçi ve 300 bekleme listesi, 4 hafta ısınma, 12:01 PT öneriyor (blog görüşü). [Infrasity](https://www.infrasity.com/blog/product-hunt-launch-for-developer-tools) varlık ölçülerini ve "Coming Soon" sayfalarının 28 Ağustos 2025'te kalktığını anlatıyor.
- Örnek: [Dub.co](https://dub.co/blog/product-hunt) 15 bin yıldız ve 25 bin kullanıcı listesiyle 1.085 oy ve 663 kayıt aldı. Bizde başlangıç kitlesi yok; bu yüzden PH eşik sağlanmadan yapılmaz (E20-T3, E20-T5).
- Plan: kapı (takipçi ve liste eşiği), kural sayfalarını okuma, forum başlığı, maker yorumu, 30 gün takip, 90 gün sonra yeniden lansman koşulu.

### Reddit ve topluluklar

- Alt dizinler: r/bigseo, r/SEO, r/GEO_optimization, r/GenEngineOptimization, r/AI_SearchOptimization, r/AskMarketing ([GrowMarketingPro](https://growmarketingpro.com/blog/reddit-ai-visibility-tools-study) okumasından; kural metinlerini henüz okumadım).
- Plan: değer-önce gönderiler, haftada 3-5 gerçek soruya yardım, tanıtım yok (E20-T6).

### Bülten, podcast, YouTube

- Hedef: 40 aday, doğrulanmış izleyici ve format, veri-öncelikli kısa mesaj (E20-T7). Henüz aday toplanmadı.

### Dizinler ve kayıt defterleri

- Skill ve MCP: [Evil Martians](https://evilmartians.com/chronicles/publishing-agent-skills-discovery-index) `/.well-known/agent-skills/index.json` biçimini, sha256 özetini, `npx skills add` ve `gh skill install` yollarını tarif ediyor. Anthropic'in Agent Skills standardını bir vakfa devrettiği ve resmi MCP kayıt defterinin önizlemede olduğu arama özetlerinde geçiyor ([Anthropic duyurusu](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation), [StackOne](https://www.stackone.com/blog/mcp-registry-how-to-get-listed/); özet düzeyi; tam okuma E15-T2/T3'te).
- Plan: E15-T2, E15-T3, E20-T8.

## Sıralama

| Dalga | Hafta | İçerik | Çıkış koşulu |
|---|---|---|---|
| Çıkış-1 Vitrin ve ilk kanıt | 0-4 | E14-T1, T2, T8; E15-T1, T7; E19-T4; E20-T1, T2, T3, T9; E21-T2 | Vitrin, iddia haritası, ön-kayıt şablonu yayında |
| Çıkış-2 Ajan yüzeyleri ve canlı ölçüm | 4-10 | E14-T5; E15-T2, T3, T4, T6; E16-T1..T4; E18-T1; E19-T1; E20-T6, T8 | Temiz makinede skill/MCP, canlı ölçüm sayfası |
| Çıkış-3 Kamusal lansman | 10-16 | E14-T3, T4, T6, T7; E15-T5; E16-T5; E17-T1, T2, T3, T4, T6; E18-T2, T3; E20-T4, T5, T7, T10 | İlk deney, Gürültü Raporu, HN ve PH |
| Çıkış-4 Ölçek ve gelir | 16-26 | E17-T5; E18-T4, T5; E19-T2, T3; E21-T1, T3, T4 | Fiyat testi sonucu, kapı kararı |

## Ölçütler ve bırakma koşulları

| Ölçüt | Ne gösterir | Bırakma veya yön değiştirme |
|---|---|---|
| Kurulum, ilk rapor, ikinci hafta dönüş (UTM'li) | Gerçek kullanım | 8 haftada ilk rapor sayısı çok düşükse vitrin ve komut yeniden yazılır |
| Yıldız kalitesi: yıldız başına benzersiz klon, issue, fork | Yıldız şişkinliği değil gerçek ilgi | Düşükse yıldız sayısı hedef olmaz |
| Kanıt haritası ve rapor atıfları | G1 ve G5 işliyor mu | Atıf yoksa kanıt programı daraltılır |
| Bekleme listesi ve fiyat sahte-kapı | Ödeme niyeti | Eşik geçilmezse bulut MVP yapılmaz (E21-T4) |
| Tasarım ortağı sayısı | Gerçek müşteri | 10 görüşmeden sonra G sebepleri yeniden puanlanır |

Eşikler ön-kayıtlı olmalı; sonuçtan sonra değiştirilmez.

## Dürüst sınırlar

- Kaynakların çoğu satıcı çıkarı taşıyan, blog düzeyinde veya arama özeti düzeyindedir; sayfa okunmuş olanlar yukarıda belirtildi.
- Seçilme sebepleri hipotezdir; müşteri görüşmeleri (E13-T7, E20-T10) sonuçlanana kadar kanıtsızdır.
- HN, PH ve Reddit beklentileri blog ve küçük gözlemsel örneklerden gelir.
- GitHub yıldızları bu alanda şişirilmiş olabilir; karşılaştırmalarda mutlak sayı değil oran kullanılır.
- Efor değerleri benim yargımdır.
- Reddit kuralları, G2/Capterra ve bülten hedefleri henüz araştırılmadı; ilgili ticketlar bunu kapsar.
- Kod tarafında Composio sahte taşıma ile, sağlayıcı ayrıştırıcıları canlı olmadan test edildi; Dockerfile derlenmedi; ön yüz henüz güncellenmedi; LICENSE kararı sahipte (#88).
