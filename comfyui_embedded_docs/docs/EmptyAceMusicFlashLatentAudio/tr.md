# Empty ACE Music Flash Latent Audio

ACE Music v1 Flash modeli için istenen saniye sayısına göre boyutlandırılmış boş bir ses latentı oluşturur. Latentı, latent beklenen yere bağlayın ve şarkı maksimum süreden önce bittiğinde latentın şarkıyla hâlâ eşleşmesi için ACE Music Flash Generate Music düğümünün `seconds` çıktısını bu düğümün `seconds` girdisine bağlayın.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `seconds` | Ses latentının saniye cinsinden uzunluğu (varsayılan: 30). | FLOAT | Evet | 0.04 ile 600 arası (adım: 0.04) |
| `batch_size` | Toplu işteki latent örneklerinin sayısı (varsayılan: 1). | INT | Evet | 1 ile 4096 arası |

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `LATENT` | Boş ses latentı; 128 kanal ve sesin her 1/25 saniyesi için bir kare içerir. | LATENT |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/EmptyAceMusicFlashLatentAudio/tr.md)

---
**Source fingerprint (SHA-256):** `4a22e55b49ddae5fd02170fb7a32fa9affa95b0a47f1dbe6a99b38bdd71bbb8d`
