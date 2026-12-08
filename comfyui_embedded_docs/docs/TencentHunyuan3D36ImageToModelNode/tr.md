# Hy3D 3.6: Image(s) to Model

Hunyuan3D 3.6 (Hy3D 3.6) ile bir veya daha fazla görüntüden dokulu bir 3D model oluşturun. Ön görünüm gereklidir ve sonucu iyileştirmek için en fazla üç görünüm daha bağlanabilir.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `image` | Öznenin ön görünümü. | IMAGE | Evet | - |
| `image_left` | Öznenin sol görünümü. İsteğe bağlı. | IMAGE | Hayır | - |
| `image_right` | Öznenin sağ görünümü. İsteğe bağlı. | IMAGE | Hayır | - |
| `image_back` | Öznenin arka görünümü. İsteğe bağlı. | IMAGE | Hayır | - |
| `face_count` | Yaklaşık hedef yüz sayısı; sonuç farklı olabilir. (varsayılan: 500000) | INT | Evet | 1000 ile 2000000 arası |
| `generate_type` | Düğümün ne oluşturduğu. `"Geometry"` yalnızca GLB olarak dokusuz bir mesh döndürür. | DYNAMIC_COMBO | Evet | `"Normal"`<br>`"Geometry"` |
| `seed` | Seed, düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

### "Normal" Girdileri

Bu girdiler `generate_type` değeri `"Normal"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | Oluşturulan dokuların çözünürlüğü. (varsayılan: `"4k"`) | COMBO | Evet | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Fiziksel tabanlı işleme (PBR) malzeme haritaları oluştur. (varsayılan: False) | BOOLEAN | Evet | True<br>False |
| `bake_lighting` | Işıklandırmayı ve gölgeleri dokuya pişir. Kapalı olduğunda, 3D uygulamalarda doğru şekilde yeniden ışıklandırılabilen düz temel renkleri korur. (varsayılan: False) | BOOLEAN | Evet | True<br>False |

**Kısıtlar:**

* Her görüntü yüklenmeden önce uzun kenarda en fazla 4900 piksele küçültülür ve sonrasında yine de her kenarda en az 128 piksel olmalıdır.
* `image_left`, `image_right` veya `image_back` girdilerinden herhangi birinin bağlanması isteği çok görünümlü moda geçirir.
* `face_count` yalnızca yaklaşık bir hedeftir; döndürülen mesh farklı bir yüz sayısına sahip olabilir.
* `generate_type` değeri `"Geometry"` olarak ayarlandığında yalnızca GLB çıktısı doldurulur; OBJ ve doku çıktıları boş kalır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `GLB` | Oluşturulan model (GLB biçiminde). | FILE3DGLB |
| `OBJ` | Oluşturulan model, dokularıyla birlikte OBJ biçiminde. Yalnızca geometri çalıştırmalarında boş. | FILE3DOBJ |
| `texture_image` | Temel renk dokusu. | IMAGE |
| `metallic` | Metalik haritası. Yalnızca geometri çalıştırmalarında boş; bir OBJ sonucunda metalik harita yoksa siyah 1x1 görüntü. | IMAGE |
| `normal` | Normal haritası. Yalnızca geometri çalıştırmalarında boş; bir OBJ sonucunda normal harita yoksa siyah 1x1 görüntü. | IMAGE |
| `roughness` | Pürüzlülük haritası. Yalnızca geometri çalıştırmalarında boş; bir OBJ sonucunda pürüzlülük haritası yoksa siyah 1x1 görüntü. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36ImageToModelNode/tr.md)

---
**Source fingerprint (SHA-256):** `0e256e70748dd22eeae7c89c2d9b3cfaf391631301d31d011913b27a5f5f2407`
