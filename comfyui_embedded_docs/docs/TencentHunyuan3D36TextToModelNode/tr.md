# Hy3D 3.6: Text to Model

Hunyuan3D 3.6 (Hy3D 3.6) ile bir metin isteminden dokulu 3D model oluşturun. Bir stil ve yüz sayısı bütçesi seçin; isteğe bağlı olarak dokusuz, yalnızca geometriden oluşan bir mesh döndürün.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Oluşturulacak modelin metin açıklaması. En fazla 1024 karakter. | STRING | Evet | 1 ile 1024 karakter arası |
| `style` | Oluşturulan modelin stili. `qinghuaci` mavi-beyaz porselendir. (varsayılan: `"none"`) | COMBO | Evet | `"none"`<br>`"cartoon"`<br>`"china_style"`<br>`"cyberpunk"`<br>`"qinghuaci"`<br>`"sculpture"` |
| `face_count` | Yaklaşık hedef yüz sayısı; sonuç farklı olabilir. (varsayılan: 500000) | INT | Evet | 1000 ile 2000000 arası |
| `generate_type` | Düğümün ne ürettiğini belirtir. `"Geometry"` yalnızca GLB olarak dokusuz bir mesh döndürür. | DYNAMIC_COMBO | Evet | `"Normal"`<br>`"Geometry"` |
| `seed` | Seed, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

### "Normal" Girdileri

Bu girdiler, `generate_type` `"Normal"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | Oluşturulan dokuların çözünürlüğü. (varsayılan: `"4k"`) | COMBO | Evet | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Fiziksel tabanlı işleme malzeme haritaları oluşturur. (varsayılan: False) | BOOLEAN | Evet | True<br>False |
| `bake_lighting` | Işıklandırma ve gölgeleri dokuya pişirir. Kapalı olduğunda, 3D uygulamalarda doğru şekilde yeniden ışıklandırılan düz temel renkleri korur. (varsayılan: False) | BOOLEAN | Evet | True<br>False |

**Kısıtlamalar:**

* İstem en az 1, en fazla 1024 karakter içermelidir.
* `face_count` yalnızca yaklaşık bir hedeftir; döndürülen mesh farklı bir yüz sayısına sahip olabilir.
* `generate_type` `"Geometry"` olarak ayarlandığında yalnızca GLB çıktısı doldurulur; OBJ ve doku çıktıları boş kalır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `GLB` | Oluşturulan model, GLB biçiminde. | FILE3DGLB |
| `OBJ` | Oluşturulan model, OBJ biçiminde. Dokular ayrı doku çıktıları aracılığıyla gelir ve yalnızca geometri çalıştırmalarında bu çıktı boştur. | FILE3DOBJ |
| `texture_image` | Temel renk dokusu. | IMAGE |
| `metallic` | Metalik harita. Sonuçta bu harita yoksa 1x1 siyah görüntü. | IMAGE |
| `normal` | Normal haritası. Sonuçta bu harita yoksa 1x1 siyah görüntü. | IMAGE |
| `roughness` | Pürüzlülük haritası. Sonuçta bu harita yoksa 1x1 siyah görüntü. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36TextToModelNode/tr.md)

---
**Source fingerprint (SHA-256):** `491a89d621e01e1e7bbb3d3eeb68b4a92e97576878c67bebd572451c8efca081`
