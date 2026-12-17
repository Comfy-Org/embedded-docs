# Hi3D: Modeli Dokulandır (Çoklu Görünüm)

Hi3D ile mevcut bir GLB modelini ön görünüm artı isteğe bağlı arka, sol ve sağ görünümlerden boyayın. Geometri korunur; görünümler yalnızca dokuyu yönlendirir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model_3d` | Dokulu veya dokusuz herhangi bir GLB modeli. Geometri korunur. | FILE3D | Evet | GLB |
| `ön` | Modele yeni renkleri sağlayan ön görünüm. Zorunlu. | IMAGE | Evet | Tek görüntü |
| `arka` | Modelin isteğe bağlı arka görünümü. | IMAGE | Hayır | Tek görüntü |
| `sol` | Modelin sol tarafının isteğe bağlı görünümü. | IMAGE | Hayır | Tek görüntü |
| `sağ` | Modelin sağ tarafının isteğe bağlı görünümü. | IMAGE | Hayır | Tek görüntü |
| `pbr` | Metalik-pürüzlülük haritası ekler (varsayılan: True). | BOOLEAN | Evet | True veya False |
| `seed` | Düğümün yeniden çalışıp çalışmayacağını kontrol eden tohum; sonuçlar tohumdan bağımsız olarak deterministik değildir (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası |

**Not:** Girdi bir GLB dosyası olmalıdır. Düğüm, yüklemeden önce biçimi kontrol eder ve başka her şeyi reddeder. Yalnızca `front` zorunludur; `back`, `left` ve `right` öğelerinin herhangi bir kombinasyonunu bağlayın.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `GLB` | GLB biçiminde yeniden boyanmış model. | FILE3DGLB |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DTextureModelMultiViewNode/tr.md)

---
**Source fingerprint (SHA-256):** `6de4c671c100724b5c7a46483f559133adef1543045c37bff7d83f607ad8fb47`
