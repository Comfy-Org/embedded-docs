# Empty ACE Music Flash Latent Audio

ACE Music v1 Flash modeli için istenen saniye sayısına göre boyutlandırılmış boş bir ses latent'i oluşturur. Örnekleyici ve kod çözücünün, ACE Music Flash Generate Music tarafından üretilen müzik uzunluğuyla eşleşen bir tuval üzerinde çalışması için latent beklenen yere bağlayın.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `seconds` | Ses latent'inin saniye cinsinden uzunluğu (varsayılan: 30). | FLOAT | Evet | 0.04 ile 600 arası (adım: 0.04) |
| `batch_size` | Partideki latent örnek sayısı (varsayılan: 1). | INT | Evet | 1 ile 4096 arası |

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `LATENT` | Boş ses latent'i; 128 kanala ve sesin her 1/25 saniyesi başına bir çerçeveye sahiptir. | LATENT |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/EmptyAceMusicFlashLatentAudio/tr.md)

---
**Source fingerprint (SHA-256):** `4a22e55b49ddae5fd02170fb7a32fa9affa95b0a47f1dbe6a99b38bdd71bbb8d`
