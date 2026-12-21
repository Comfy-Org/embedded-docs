# Hy3D 3.6: Image(s) to Model

Hunyuan3D 3.6 (Hy3D 3.6) ile bir veya daha fazla görüntüden dokulu bir 3D model oluşturun. Ön görünüm gereklidir ve sonucu iyileştirmek için en fazla üç görünüm daha bağlanabilir.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `görüntü` | Öznenin ön görünümü. | IMAGE | Evet | - |
| `sol_görüntü` | Öznenin sol görünümü. İsteğe bağlı. | IMAGE | Hayır | - |
| `sağ_görüntü` | Öznenin sağ görünümü. İsteğe bağlı. | IMAGE | Hayır | - |
| `arka_görüntü` | Öznenin arka görünümü. İsteğe bağlı. | IMAGE | Hayır | - |
| `yüz_sayısı` | Yaklaşık hedef yüz sayısı; sonuç farklı olabilir. (varsayılan: 500000) | INT | Evet | 1000 ile 2000000 arası |
| `oluşturma_türü` | Düğümün ne üreteceği. `"Geometry"` yalnızca dokusuz bir ağ (mesh) GLB olarak döndürür; OBJ çıktısı da aynı GLB'yi taşır. | DYNAMIC_COMBO | Evet | `"Normal"`<br>`"Geometry"` |
| `tohum` | Seed, düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

### "Normal" Girdileri

Bu girdiler `oluşturma_türü` değeri `"Normal"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | Oluşturulan dokuların çözünürlüğü. (varsayılan: `"4k"`) | COMBO | Evet | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Fiziksel tabanlı işleme (PBR) malzeme haritaları oluştur. (varsayılan: False) | BOOLEAN | Evet | True<br>False |
| `bake_lighting` | Işıklandırmayı ve gölgeleri dokuya pişir. Kapalı olduğunda, 3D uygulamalarda doğru şekilde yeniden ışıklandırılabilen düz temel renkleri korur. (varsayılan: False) | BOOLEAN | Evet | True<br>False |

**Kısıtlar:**

* Her görüntü yüklenmeden önce uzun kenarda en fazla 4900 piksele küçültülür ve sonrasında yine de her kenarda en az 128 piksel olmalıdır.
* `sol_görüntü`, `sağ_görüntü` veya `arka_görüntü` girdilerinden herhangi birinin bağlanması isteği çok görünümlü moda geçirir.
* `yüz_sayısı` yalnızca yaklaşık bir hedeftir; döndürülen mesh farklı bir yüz sayısına sahip olabilir.
* API yanıtında OBJ dosyası bulunmadığında OBJ çıktısı aynı GLB dosyasını taşır; `"Geometry"` çalıştırmaları hiç OBJ döndürmez, bu yüzden GLB çıktısı ağı barındırır ve doku çıktıları boş kalır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `GLB` | Oluşturulan model (GLB biçiminde). | FILE3DGLB |
| `OBJ` | Oluşturulan model, dokularıyla birlikte OBJ biçiminde. Yanıt bir OBJ dosyası içermediğinde bu çıktı, GLB çıktısıyla aynı GLB dosyasını taşır. | FILE3DOBJ |
| `doku_görüntüsü` | Temel renk dokusu. | IMAGE |
| `metalik` | Metalik haritası. Yalnızca geometri çalıştırmalarında boş; bir OBJ sonucunda metalik harita yoksa siyah 1x1 görüntü. | IMAGE |
| `normal` | Normal haritası. Yalnızca geometri çalıştırmalarında boş; bir OBJ sonucunda normal harita yoksa siyah 1x1 görüntü. | IMAGE |
| `pürüzlülük` | Pürüzlülük haritası. Yalnızca geometri çalıştırmalarında boş; bir OBJ sonucunda pürüzlülük haritası yoksa siyah 1x1 görüntü. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36ImageToModelNode/tr.md)

---
**Source fingerprint (SHA-256):** `de674017776b7371d1cef882a787c361a7a71cd1d2b0592388c163738afa4710`
