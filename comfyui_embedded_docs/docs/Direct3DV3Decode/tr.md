# Direct3D-V3 Kod Çözme

The Direct3D-V3 Decode düğümü, örneklenmiş SDF'nin yüzeyini Surface Nets ile girdi mesh'inin çerçevesinde çıkarır. Bir Direct3D-V3 örnekleme adımı tarafından üretilen latent'i tekrar bir mesh'e dönüştürür.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `örnekler` | Çözümlenecek örneklenmiş SDF latent satırları. Her satır, geldiği mesh'in çerçevesine yerleştirilir. | LATENT | Evet | Yok |

**Not:** Toplu iş tek bir latent satırı içerdiğinde çıktı tek bir mesh olur; birden fazla satır değişken bir mesh toplu işine paketlenir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-----------|-----------|
| `mesh` | Çıkarılan yüzey mesh'i. | MESH |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Direct3DV3Decode/tr.md)

---
**Source fingerprint (SHA-256):** `223113801987132073fcccecf5e5f90bd005c205508cd20283a253313c895c49`
