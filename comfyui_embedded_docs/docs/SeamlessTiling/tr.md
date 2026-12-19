# Kesintisiz Döşeme

Modelin, dikkat mekanizmasını görüntü kenarları çevresinde sararak sorunsuz biçimde döşenen görüntüler üretmesini sağlar. Kod çözme işleminin de kenarları sarması için bunu Seamless Tiling (VAE) ile birlikte kullanın.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model` | Yamalanacak model. | MODEL | Evet | - |
| `tile_x` | Dikkati sol ve sağ kenarlar boyunca sar (varsayılan: True). | BOOLEAN | Evet | True veya False |
| `tile_y` | Dikkati üst ve alt kenarlar boyunca sar (varsayılan: True). | BOOLEAN | Evet | True veya False |

**Not:** Desteklenen modeller Flux.1, Flux.3, Krea 2, Qwen Image ve Qwen Image Edit, Qwen Image 2.1, Z-Image, Ideogram 4 ve 4.6, MOSS-Image, MiniMax H3 (her video karesi sarılır) ve MiniMax H3 Image'dır. `tile_x` ve `tile_y` her ikisi de kapalı olduğunda yama hiçbir işlem yapmaz.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `model` | Kenar sarma etkinleştirilmiş yamalı model. | MODEL |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/SeamlessTiling/tr.md)

---
**Source fingerprint (SHA-256):** `95def701c14f4575da917f0e869bea1a679e05af08720f44d171d7bc86de336b`
