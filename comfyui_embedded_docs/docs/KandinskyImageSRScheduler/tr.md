# Kandinsky ImageSR Zamanlayıcı

Kandinsky ImageSR Scheduler düğümü, tek bir Euler adımında büyütülmüş bir görüntüyü rafine eden Kandinsky ImageSR için sigma zamanlamasını oluşturur. Görüntüyü `scale` ile bikübik olarak büyütün, %25 örtüşmeli 1024x1024 veya daha büyük döşemelere ayırın, FLUX.1 VAE ile kodlayın, tek adımı örnekleyin ve çözülen döşemeleri aynı örtüşmeyle birleştirin. Daha büyük döşemeler biraz daha yüksek puan alır ve daha fazla VRAM kullanır.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `ölçek` | Görüntünün büyütüldüğü faktör, daha büyük olanlar için 4. 1, 2 ve 4 arasındaki değerler referans seviyeleri arasında enterpolasyon yapar (varsayılan: 2.0). | FLOAT | Evet | 1.0 ile 4.0 arası (adım: 0.01) |
| `yaratıcılık` | Daha yüksek değer, daha fazla yeni detay üretir. Kesirli değerler referans seviyeleri arasında enterpolasyon yapar (varsayılan: 4.0). | FLOAT | Evet | 0.0 ile 8.0 arası (adım: 0.1) |

**Not:** `creativity`, tek adımın başlangıç sigma değerini ayarlar. Çıktı, sıfırda sonlanan iki değerli bir zamanlamadır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `SIGMAS` | Kandinsky ImageSR'nin tek Euler adımı için iki değerli sigma zamanlaması. | SIGMAS |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/KandinskyImageSRScheduler/tr.md)

---
**Source fingerprint (SHA-256):** `586cab5f56865ad4282f4f5aefc34e00318bfdd6f350889b4012172391c32ba9`
