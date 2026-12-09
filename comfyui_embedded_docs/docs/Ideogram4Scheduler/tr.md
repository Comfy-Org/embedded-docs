# Ideogram 4 Zamanlayıcı

Ideogram 4 Scheduler düğümü, Ideogram 4 referans zamanlamasına dayalı olarak difüzyon örnekleme süreci için bir dizi sigma değeri (gürültü seviyesi) üretir. Görüntü boyutlarına uyum sağlayan ve istatistiksel parametreler aracılığıyla ince ayar yapılmasına olanak tanıyan özel bir gürültü zamanlaması oluşturur.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|----------|--------|
| `adımlar` | Zamanlamanın oluşturulacağı örnekleme adımı sayısı (varsayılan: 20). Çıktı, `steps + 1` sigma değeri içerir. Ideogram 4.6 için 12 kullanın. | INT | Evet | 1 ile 200 arası |
| `genişlik` | Görüntünün piksel cinsinden genişliği (varsayılan: 1024). 512×512 referansına göre çözünürlük, gürültü zamanlamasını kaydırır. | INT | Evet | 256 ile 8192 arası (adım: 16) |
| `yükseklik` | Görüntünün piksel cinsinden yüksekliği (varsayılan: 1024). 512×512 referansına göre çözünürlük, gürültü zamanlamasını kaydırır. | INT | Evet | 256 ile 8192 arası (adım: 16) |
| `mu` | Logit-normal dağılım için ortalama parametresi; merkezi gürültü seviyesini kontrol eder (varsayılan: 0.0). Ideogram 4.6 için 1.25 kullanın. | FLOAT | Evet | -10.0 ile 10.0 arası (adım: 0.05) |
| `std` | Logit-normal dağılım için standart sapma parametresi; gürültü seviyelerinin yayılımını kontrol eder (varsayılan: 1.75). Ideogram 4.6 için 2.25 kullanın. | FLOAT | Evet | 0.1 ile 5.0 arası (adım: 0.05) |
| `alpha` | Zamanlama ortalamasının çözünürlük kaydırması; `mu + alpha * log((width × height) / (512 × 512))` olarak uygulanır (varsayılan: 0.5). Ideogram 4.6 için 0.25 kullanın. | FLOAT | Hayır | 0.0 ile 2.0 arası (adım: 0.05) |

Not: Zamanlama, referans zaman üzerinden bir logit-normal dağılımdan türetilir. `alpha * log((width × height) / (512 × 512))` değerine eşit çözünürlük terimi `mu` değerine eklenir; böylece aynı `mu` değerinde daha büyük veya daha küçük görüntüler zamanlamayı 512×512 referansına göre kaydırır; `alpha` 0 olduğunda bu terim her görüntü boyutunda sıfırdır. Ideogram 4 referans zamanlamadır; Ideogram 4.6 için `steps` 12, `mu` 1.25, `std` 2.25 ve `alpha` 0.25 kullanın.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-----------|----------|-----------|
| `SIGMAS` | Gürültü zamanlamasını temsil eden ve uzunluğu `steps + 1` değerine eşit olan bir sigma değerleri tensörü. Değerler yüksek gürültüden düşük gürültüye doğru azalır ve tam gürültü giderimi için son değer 0.0 olarak ayarlanır. | SIGMAS |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram4Scheduler/tr.md)

---
**Source fingerprint (SHA-256):** `6a1a770ca8c23c5ac2e01c88a64d677a7fe127e57a24de9edf4853318efa8c51`
