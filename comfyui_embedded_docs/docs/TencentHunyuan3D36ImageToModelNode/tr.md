# Hy3D 3.6: Image(s) to Model

Hunyuan3D 3.6 (Hy3D 3.6) ile bir veya daha fazla görüntüden dokulu bir 3D model oluşturun. Ön görünüm gereklidir ve sonucu iyileştirmek için en fazla üç görünüm daha bağlanabilir.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|---------|--------|
| `image` | Konunun ön görünümü. | IMAGE | Evet | - |
| `image_left` | Konunun sol görünümü. İsteğe bağlı. | IMAGE | Hayır | - |
| `image_right` | Konunun sağ görünümü. İsteğe bağlı. | IMAGE | Hayır | - |
| `image_back` | Konunun arka görünümü. İsteğe bağlı. | IMAGE | Hayır | - |
| `face_count` | Yaklaşık hedef yüz sayısı; sonuç farklı olabilir. (varsayılan: 500000) | INT | Evet | 1000 ile 2000000 arası |
| `generate_type` | Düğümün ürettiği çıktı. `"Geometry"` yalnızca GLB olarak dokusuz bir mesh döndürür. | DYNAMIC_COMBO | Evet | `"Normal"`<br>`"Geometry"` |
| `seed` | Seed, düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

### "Normal" Girdileri

Bu girdiler `generate_type` `"Normal"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|---------|--------|
| `texture_resolution` | Oluşturulan dokuların çözünürlüğü. (varsayılan: `"4k"`) | COMBO | Evet | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Fiziksel tabanlı render malzeme haritaları oluştur. (varsayılan: False) | BOOLEAN | Evet | True<br>False |
| `bake_lighting` | Aydınlatma ve gölgeleri dokuya pişir. Kapalıyken, 3D uygulamalarda doğru şekilde yeniden aydınlatılan düz temel renkleri korur. (varsayılan: False) | BOOLEAN | Evet | True<br>False |

**Kısıtlamalar:**

* Bağlanan her görüntünün her bir kenarı en az 128 piksel olmalıdır.
* Görüntüler yüklenmeden önce uzun kenarı en fazla 4900 piksel olacak şekilde küçültülür.
* `image_left`, `image_right` veya `image_back` girdilerinden herhangi birinin bağlanması isteği çok görünümlü moda geçirir.
* `face_count` yalnızca yaklaşık bir hedeftir; servis farklı bir sayıya sahip bir mesh döndürebilir.
* `generate_type` `"Geometry"` olarak ayarlandığında yalnızca GLB çıktısı doldurulur; OBJ ve doku çıktıları boş kalır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-----------|----------|-----------|
| `GLB` | GLB biçiminde oluşturulan model. | FILE3DGLB |
| `OBJ` | Dokularıyla birlikte OBJ biçiminde oluşturulan model. Yalnızca geometri çalıştırmalarında boştur. | FILE3DOBJ |
| `texture_image` | Temel renk dokusu. | IMAGE |
| `metallic` | Metalik haritası. | IMAGE |
| `normal` | Normal haritası. | IMAGE |
| `roughness` | Pürüzlülük haritası. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36ImageToModelNode/tr.md)

---
**Source fingerprint (SHA-256):** `0e256e70748dd22eeae7c89c2d9b3cfaf391631301d31d011913b27a5f5f2407`
