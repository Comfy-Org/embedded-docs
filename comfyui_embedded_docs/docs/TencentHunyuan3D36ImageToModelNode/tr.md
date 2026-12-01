# Hy3D 3.6: Image(s) to Model

Hunyuan3D 3.6 (Hy3D 3.6) ile bir veya daha fazla görüntüden dokulu bir 3B model oluşturun. Ön görünüm gereklidir ve sonucu iyileştirmek için en fazla üç ek görünüm bağlanabilir.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `image` | Nesnenin ön görünümü. | IMAGE | Evet | - |
| `image_left` | Nesnenin sol görünümü. İsteğe bağlı. | IMAGE | Hayır | - |
| `image_right` | Nesnenin sağ görünümü. İsteğe bağlı. | IMAGE | Hayır | - |
| `image_back` | Nesnenin arka görünümü. İsteğe bağlı. | IMAGE | Hayır | - |
| `face_count` | Yaklaşık hedef yüz sayısı; sonuç farklı olabilir. (varsayılan: 500000) | INT | Evet | 1000 ile 2000000 arası |
| `generate_type` | Düğümün ne ürettiği. `"Geometry"` yalnızca GLB olarak dokusuz bir ağ döndürür. | DYNAMIC_COMBO | Evet | `"Normal"`<br>`"Geometry"` |
| `seed` | Seed, düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar seed'den bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

### "Normal" Girdileri

Bu girdiler `generate_type` `"Normal"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | Oluşturulan dokuların çözünürlüğü. (varsayılan: `"4k"`) | COMBO | Evet | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Fiziksel tabanlı işleme (PBR) malzeme haritaları oluştur. (varsayılan: False) | BOOLEAN | Evet | True<br>False |
| `bake_lighting` | Işıklandırma ve gölgeleri dokuya işle. Kapalı olduğunda, 3B uygulamalarda doğru şekilde yeniden aydınlatılan düz temel renkleri korur. (varsayılan: False) | BOOLEAN | Evet | True<br>False |

**Kısıtlamalar:**

* Her görüntü yüklemeden önce uzun kenarı en fazla 4900 piksele kadar küçültülür ve sonrasında her bir kenarı en az 128 piksel olmalıdır.
* `image_left`, `image_right` veya `image_back` bağlantılarından herhangi biri isteği çok görünümlü moda geçirir.
* `face_count` yalnızca yaklaşık bir hedeftir; döndürülen ağ farklı bir yüz sayısına sahip olabilir.
* `generate_type` `"Geometry"` olarak ayarlandığında yalnızca GLB çıktısı doldurulur; OBJ ve doku çıktıları boş kalır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `GLB` | GLB formatında oluşturulan model. | FILE3DGLB |
| `OBJ` | OBJ formatında oluşturulan model, dokularıyla birlikte. Yalnızca geometri çalışmalarında boş. | FILE3DOBJ |
| `texture_image` | Temel renk dokusu. | IMAGE |
| `metallic` | Metalik haritası. Sonuçta yoksa siyah 1x1 görüntü. | IMAGE |
| `normal` | Normal haritası. Sonuçta yoksa siyah 1x1 görüntü. | IMAGE |
| `roughness` | Pürüzlülük haritası. Sonuçta yoksa siyah 1x1 görüntü. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36ImageToModelNode/tr.md)

---
**Source fingerprint (SHA-256):** `0e256e70748dd22eeae7c89c2d9b3cfaf391631301d31d011913b27a5f5f2407`
