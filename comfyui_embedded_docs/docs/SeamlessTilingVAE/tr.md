# Kesintisiz Döşeme (VAE)

VAE'nin kodlama ve kod çözme işlemlerini, görüntü kenarları etrafında sarılacak şekilde gerçekleştirir; böylece döşemeli görüntülerde dikiş izi kalmaz. Modeli aynı şekilde yamalayan Seamless Tiling ile birlikte kullanın.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `vae` | Yamalanacak VAE. | VAE | Evet | - |
| `tile_x` | Sol ve sağ kenarları sar (varsayılan: True). | BOOLEAN | Evet | True / False |
| `tile_y` | Üst ve alt kenarları sar (varsayılan: True). | BOOLEAN | Evet | True / False |

**Not:** Görüntünün döşenmemesi gerektiğinde, karşıt kenarlarının birbirine karışmaması için her iki seçeneği de false olarak ayarlayın.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `vae` | Kenar sarma etkinleştirilmiş yamalanmış VAE. | VAE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/SeamlessTilingVAE/tr.md)

---
**Source fingerprint (SHA-256):** `bfbdf592d3f211b00dbbbef603765e74b158d8a6d4ddfea2137aeb86747fdf8c`
