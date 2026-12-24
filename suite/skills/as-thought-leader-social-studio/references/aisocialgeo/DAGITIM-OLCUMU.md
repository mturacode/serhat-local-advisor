# Dağıtım ölçümü: UTM şeması ve olaylar (E20-T9)

Kural: hangi kanalın gerçek kullanıcı getirdiği ölçülmezse kanal bütçesi kör harcanır.
Bu belge şemayı dondurur; sayılar yalnızca kayıtlı olaylardan okunur.

## UTM şeması

| Parametre | Değer kümesi | Örnek |
|---|---|---|
| `utm_source` | Kanal adı (aşağıdaki izin listesi) | `community` |
| `utm_medium` | Taşıyıcı: `link`, `post`, `video`, `talk`, `listing` | `post` |
| `utm_campaign` | Tekil iş adı, tarihli | `lansman-2026-12` |
| `utm_content` | Varyant (isteğe bağlı) | `kisa-demo` |

İzinli kanallar (`DISTRIBUTION_CHANNELS`): `direct`, `search`, `social`,
`referral`, `email`, `community`, `launch`, `other`.

## Olaylar (`DISTRIBUTION_EVENTS`)

| Olay | Anlamı | Kaynak |
|---|---|---|
| `visit` | Site/uygulama ziyareti | `POST /api/distribution/event` |
| `install` | Kurulum tamamlandı | `POST /api/distribution/event` |
| `first_report` | İlk rapor açıldı | `POST /api/distribution/event` |
| `week2_return` | İkinci hafta dönüş | `POST /api/distribution/event` |

Uç nokta kişisel veri almaz (yalnızca kanal, olay, zaman); IP başına saatte 60
kayıt tavanı vardır. E12-T1 TTFV (ilk rapor süresi) `visit` → `first_report`
çiftinden hesaplanır; eşleşmeyen ziyaretler paydada kalır.

## Yıldız kalitesi

Haftada bir `POST /api/admin/distribution/star-snapshot` (yönetici anahtarı) ile
kaydedilir: yıldız, benzersiz klon, issue, fork. Panel ham sayıları ve iki oranı
gösterir (`stars_per_clone`, `issues_per_100_stars`); eşik ve yorum yazılmaz,
yorum insana aittir.

## Dürüst sınır

- UTM bağlantısız kurulumlar ölçülmez (belgede ve panelde yazıyor).
- Yıldız sayıları şişirilmiş olabilir; sinyal değil, yalnızca kayıtlı sayıdır.
- Anlık görüntü elle girilir; otomasyon iddiası yok.
