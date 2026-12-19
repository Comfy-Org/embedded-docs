# Hi3D: Çok Renkli Model

Dokulu bir modeli Hi3D ile çok malzemeli 3D baskı için birkaç düz renge indirgeyin. Her renk bölgesi kendi mesh'i olarak geri döner, böylece bir dilimleyici ona bir filament atayabilir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model_3d` | Dokulu bir GLB modeli. | FILE3D | Evet | GLB |
| `renkler` | Korunacak düz renk sayısı; 0 değeri, modelin ihtiyaç duyduğu sayıda renk kullanır (varsayılan: 4). | INT | Evet | 0 ile 8 arası |
| `biçim` | Çıktı dosyası biçimi. 3MF dilimleyicilerde açılır; önizlemesi yoktur (varsayılan: `"GLB"`). | COMBO | Evet | `"GLB"`<br>`"3MF"` |
| `tohum` | Düğümün yeniden çalışıp çalışmayacağını kontrol eden tohum; sonuçlar tohumdan bağımsız olarak deterministik değildir (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası |

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `model_3d` | Seçilen biçimdeki yeniden renklendirilmiş model. | FILE3D |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DMulticolorModelNode/tr.md)

---
**Source fingerprint (SHA-256):** `6726661a97b5b66d0c8323c0977fb8ca69fc1493e6ea0cfd6405f5c673099988`
