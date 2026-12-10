# Flux 3.1 Image to Video

Flux 3.1 Görüntüden Videoya düğümü, bir görüntüyü FLUX 3.1 ile canlandırır: görüntü, senkronize ses de taşıyan bir klibin açılış karesi olur. İstem, sahnenin nasıl hareket edeceğini ve ses çıkaracağını açıklar ve düğüm hazır olduğunda bitmiş klibi döndürür.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `start_frame` | Klibin açılış karesi. | IMAGE | Evet | N/A |
| `prompt` | Sahnenin nasıl hareket edeceği ve ses çıkaracağı; istem, üretimden önce yorumlanır ve genişletilir. (varsayılan: "") | STRING | Evet | 32.768 karaktere kadar |
| `mode` | "quality" en iyi sonucu verir, özellikle referanslarla; "fast" daha çabuk döner ve saniye başına daha az maliyetlidir. (varsayılan: "quality") | COMBO | Evet | "fast"<br>"quality" |
| `aspect_ratio` | Çıktı en-boy oranı. "auto", istemden ve herhangi bir girdiden seçilir. (varsayılan: "auto") | COMBO | Evet | "auto"<br>"21:9"<br>"2:1"<br>"16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"9:21" |
| `duration` | Saniye cinsinden klip uzunluğu. (varsayılan: "5") | COMBO | Evet | "5" ile "20" arası (tam sayı saniye) |
| `resolution` | Çıktı çözünürlüğü. Boyutlar 32'nin katlarıdır, bu nedenle 16:9'da 720p, 1280x704'tür. (varsayılan: "720p") | COMBO | Evet | "720p"<br>"1080p"<br>"1440p"<br>"2160p" |
| `safety_tolerance` | Moderasyon toleransı, 0 en katıdır. (gelişmiş parametre, varsayılan: 4) | INT | Evet | 0 ile 4 arası |
| `seed` | Düğümün yeniden çalışıp çalışmayacağını belirlemek için tohum; FLUX kendi tohumunu seçer, bu nedenle gerçek sonuçlar bu değerden bağımsız olarak belirlenimci değildir. (varsayılan: 42) | INT | Evet | 0 ile 4294967295 arası |

**Not:** İstem en az bir karakter içermelidir. `start_frame` görüntüsü, üretim başlamadan önce hizmete yüklenir. Görüntülenen fiyat `mode`, `resolution` ve `duration` değerlerine göre belirlenir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `video` | Senkronize ses içeren oluşturulan video klibi. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Flux31ImageToVideoNode/tr.md)

---
**Source fingerprint (SHA-256):** `11de63f397eaa6b02e6a4afe443ccb04b29463be1c5bd33180ae6f54019573ab`
