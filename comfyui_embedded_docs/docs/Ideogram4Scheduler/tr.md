# Ideogram 4 Zamanlayıcı

Ideogram 4 Scheduler düğümü, Ideogram 4 referans çizelgesine dayalı olarak difüzyon örnekleme süreci için bir sigma değerleri (gürültü seviyeleri) dizisi oluşturur. Görüntü boyutlarına uyum sağlayan ve istatistiksel parametreler aracılığıyla ince ayar yapılmasına olanak tanıyan özel bir gürültü çizelgesi üretir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `adımlar` | Çizelgenin oluşturulacağı örnekleme adımı sayısı (varsayılan: 20). Çıktı, `steps + 1` sigma değeri içerir. Ideogram 4.6 için 12 kullanın. | INT | Evet | 1 ile 200 arası |
| `genişlik` | Görüntünün piksel cinsinden genişliği (varsayılan: 1024). 512×512 referansa göre çözünürlük, gürültü çizelgesini kaydırır. | INT | Evet | 256 ile 8192 arası (adım: 16) |
| `yükseklik` | Görüntünün piksel cinsinden yüksekliği (varsayılan: 1024). 512×512 referansa göre çözünürlük, gürültü çizelgesini kaydırır. | INT | Evet | 256 ile 8192 arası (adım: 16) |
| `mu` | Logit-normal dağılımı için ortalama parametresi; merkezi gürültü düzeyini kontrol eder (varsayılan: 0.0). Ideogram 4.6 için 1.25 kullanın. | FLOAT | Evet | -10.0 ile 10.0 arası (adım: 0.05) |
| `std` | Logit-normal dağılımı için standart sapma parametresi; gürültü seviyelerinin yayılımını kontrol eder (varsayılan: 1.75). Ideogram 4.6 için 2.25 kullanın. | FLOAT | Evet | 0.1 ile 5.0 arası (adım: 0.05) |
| `alpha` | Çizelge ortalamasının çözünürlük kayması; `mu + alpha * log((width × height) / (512 × 512))` olarak uygulanır (varsayılan: 0.5). Ideogram 4.6 için 0.25 kullanın. | FLOAT | Hayır | 0.0 ile 2.0 arası (adım: 0.05) |

Not: Çizelge, referans zamanı üzerinde bir logit-normal dağılımdan türetilir. `alpha * log((width × height) / (512 × 512))` değerine eşit çözünürlük terimi `mu` değerine eklenir; böylece daha büyük veya daha küçük görüntüler, aynı `mu` değerinde 512×512 referansa göre çizelgeyi kaydırır. Ideogram 4 referans çizelgedir; Ideogram 4.6 için `steps` 12, `mu` 1.25, `std` 2.25 ve `alpha` 0.25 kullanın.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `SIGMAS` | Gürültü çizelgesini temsil eden sigma değerlerinden oluşan ve uzunluğu `steps + 1` olan bir tensör. Değerler yüksek gürültüden düşük gürültüye doğru azalır; tam gürültü giderme için son değer 0.0 olarak ayarlanır. | SIGMAS |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram4Scheduler/tr.md)

---
**Source fingerprint (SHA-256):** `6a1a770ca8c23c5ac2e01c88a64d677a7fe127e57a24de9edf4853318efa8c51`
