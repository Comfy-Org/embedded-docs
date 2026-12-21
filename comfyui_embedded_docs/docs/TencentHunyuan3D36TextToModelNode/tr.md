# Hy3D 3.6: Text to Model

Hunyuan3D 3.6 (Hy3D 3.6) ile bir metin isteminden dokulu bir 3D model oluşturun. Bir stil ve yüz bütçesi seçin; isteğe bağlı olarak dokusuz, yalnızca geometriden oluşan bir mesh döndürün.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `istem` | Oluşturulacak modelin metin açıklaması. En fazla 1024 karakter. | STRING | Evet | 1 ile 1024 karakter arası |
| `stil` | Oluşturulan modelin stili. `qinghuaci` mavi-beyaz porselendir. (varsayılan: `"none"`) | COMBO | Evet | `"none"`<br>`"cartoon"`<br>`"china_style"`<br>`"cyberpunk"`<br>`"qinghuaci"`<br>`"sculpture"` |
| `yüz_sayısı` | Yaklaşık hedef yüz sayısı; sonuç farklı olabilir. (varsayılan: 500000) | INT | Evet | 1000 ile 2000000 arası |
| `generate_type` | Düğümün ne oluşturduğu. `"Geometry"` yalnızca GLB olarak dokusuz bir ağ döndürür; OBJ çıktısı da bunu taşır. | DYNAMIC_COMBO | Evet | `"Normal"`<br>`"Geometry"` |
| `tohum` | Seed, düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar seed'den bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

### "Normal" Girdileri

Bu girdiler, `generate_type` değeri `"Normal"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | Oluşturulan dokuların çözünürlüğü. (varsayılan: `"4k"`) | COMBO | Evet | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Fiziksel tabanlı işleme (PBR) malzeme haritaları oluşturun. (varsayılan: False) | BOOLEAN | Evet | True<br>False |
| `bake_lighting` | Işıklandırmayı ve gölgeleri dokuya bake edin. Kapalı olduğunda, 3D uygulamalarda doğru şekilde yeniden aydınlatılabilen düz temel renkleri korur. (varsayılan: False) | BOOLEAN | Evet | True<br>False |

**Kısıtlar:**

* İstem, en az 1 ve en fazla 1024 karakter içermelidir.
* `yüz_sayısı` yalnızca yaklaşık bir hedeftir; döndürülen mesh farklı bir yüz sayısına sahip olabilir.
* API yanıtında OBJ dosyası bulunmadığında OBJ çıktısı aynı GLB dosyasını taşır; `"Geometry"` çalıştırmaları hiç OBJ döndürmez, bu yüzden GLB çıktısı ağı barındırır ve doku çıktıları boş kalır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `GLB` | Oluşturulan model, GLB biçiminde. | FILE3DGLB |
| `OBJ` | Oluşturulan model OBJ biçiminde. Dokular ayrı doku çıktıları aracılığıyla gelir. Yanıt bir OBJ dosyası içermediğinde bu çıktı, GLB çıktısıyla aynı GLB dosyasını taşır. | FILE3DOBJ |
| `texture_image` | Temel renk dokusu. | IMAGE |
| `metalik` | Metalik haritası. Yalnızca geometri çalıştırmalarında boştur; bir OBJ sonucunda metalik harita yoksa 1x1 siyah bir görüntüdür. | IMAGE |
| `normal` | Normal haritası. Yalnızca geometri çalıştırmalarında boştur; bir OBJ sonucunda normal harita yoksa 1x1 siyah bir görüntüdür. | IMAGE |
| `pürüzlülük` | Pürüzlülük haritası. Yalnızca geometri çalıştırmalarında boştur; bir OBJ sonucunda pürüzlülük haritası yoksa 1x1 siyah bir görüntüdür. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36TextToModelNode/tr.md)

---
**Source fingerprint (SHA-256):** `c178bffefd97ef71e3d1ee19179d4b6fce9fbcb6080c79ac07e96f33b832d2d4`
