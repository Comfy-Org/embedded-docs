# Pruna P-Video-2 Pro Lipsync

Pruna P-Video-2 Pro Lipsync kullanarak bir videodaki kişinin dudaklarını yeni konuşmaya senkronize edin. Konuşma, ses parçası hâline gelir ve çıktı 24 fps'de oluşturulur.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `video` | Görünür bir yüz içeren video; en az 1 saniye uzunluğunda ve H.264 MP4 olarak en fazla 200 MB olmalıdır. Birden fazla yüz varsa yalnızca biri senkronize edilir. Çıktı en fazla 1080p'dir. | VIDEO | Evet | En az 1 saniye; H.264 MP4 olarak en fazla 200 MB |
| `audio` | Yeni konuşma; en az 1 saniye uzunluğunda olmalıdır. Çıktı, video ile sesin kısa olanı kadar uzundur; en az biri 60 saniye veya daha kısa olmalıdır. | AUDIO | Evet | En az 1 saniye |
| `seed` | Üretim tohumu (varsayılan: 42). Aynı tohum sonucu tekrarlar. | INT | Evet | 0 ile 2147483647 arası<br>Adım: 1 |

**Notlar:**

- Videonun görünür bir yüze sahip olması ve en az 1 saniye uzunluğunda olması gerekir; ses de en az 1 saniye uzunluğunda olmalıdır.
- Çıktı, video ile sesin kısa olanı kadar uzundur; bu nedenle en az biri 60 saniye veya daha kısa olmalıdır, aksi hâlde düğüm bir hata verir.
- Video, H.264 MP4 olarak en fazla 200 MB olabilir ve çıktı en fazla 1080p'dir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
| --- | --- | --- |
| `video` | Yeni konuşmaya dudakları senkronize edilmiş video. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/PrunaLipsyncNode/tr.md)

---
**Source fingerprint (SHA-256):** `1869a471b1e7bff76e47850f73831b6e14c1f08c4ddcac5665d834d381040734`
