# Hi3D: Model Dokulama

Hi3D ile mevcut bir GLB modelini tek bir referans görüntüsünden boyayın. Geometri korunur, yalnızca yüzey değişir; böylece yeniden ağ oluşturmadan bir taramayı veya kil modelini yeniden kaplar.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model_3d` | Dokulu veya dokusuz herhangi bir GLB modeli. Geometri korunur. | FILE3D | Evet | GLB |
| `görüntü` | Yeni renkleri sağlayan referans görüntü. | IMAGE | Evet | Tek görüntü |
| `model` | Doku katmanı. `"Flash"` 4096 px doku yazar, `"Quality"` 8192 px (varsayılan: `"Quality"`). | COMBO | Evet | `"Flash"`<br>`"Quality"` |
| `pbr` | Metalik-pürüzlülük haritası ekler (varsayılan: True). | BOOLEAN | Evet | True veya False |
| `seed` | Düğümün yeniden çalışıp çalışmayacağını kontrol eden tohum; sonuçlar tohumdan bağımsız olarak deterministik değildir (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası |

**Not:** Girdi bir GLB dosyası olmalıdır. Düğüm, yüklemeden önce formatı kontrol eder ve başka her şeyi reddeder.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `GLB` | Yeniden boyanmış model, GLB biçiminde. | FILE3DGLB |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DTextureModelNode/tr.md)

---
**Source fingerprint (SHA-256):** `50dad7242d6389d6dc99b4fbbb1ec3d750efb3d6d71a279ebe3ea9f7e3fa0cc3`
