# Flux 3.1 Text to Video

Flux 3.1 Metinden Videoya düğümü, FLUX 3.1 ile bir metin isteminden senkronize sesli video üretir. İstem, üretimden önce hizmet tarafından yorumlanır ve genişletilir; düğüm, klip hazır olduğunda tamamlanmış klibi döndürür.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|---------|--------|
| `prompt` | Ne istediğinizi sade bir dille belirtin; istem, üretimden önce yorumlanır ve genişletilir. Katmanlı ses için ortam sesini, müziği ve konuşmayı ayrı ayrı tanımlayın. (varsayılan: "") | STRING | Evet | En fazla 32,768 karakter |
| `mode` | `"quality"` en iyi sonucu verir, özellikle referanslarla; `"fast"` daha hızlı sonuç verir ve saniye başına daha düşük maliyetlidir. (varsayılan: "quality") | COMBO | Evet | "fast"<br>"quality" |
| `aspect_ratio` | Çıktı en-boy oranı. `"auto"`, istemden ve mevcut girdilerden seçilir. (varsayılan: "auto") | COMBO | Evet | "auto"<br>"21:9"<br>"2:1"<br>"16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"9:21" |
| `duration` | Klibin saniye cinsinden uzunluğu. (varsayılan: "5") | COMBO | Evet | `"5"` ile `"20"` arası (tam sayı saniye) |
| `resolution` | Çıktı çözünürlüğü. Boyutlar 32'nin katlarıdır; bu nedenle 16:9'da 720p, 1280x704'tür. (varsayılan: "720p") | COMBO | Evet | "720p"<br>"1080p"<br>"1440p"<br>"2160p" |
| `safety_tolerance` | Moderasyon toleransı; 0 en katı değerdir. (gelişmiş parametre, varsayılan: 4) | INT | Evet | 0 ile 4 arası |
| `seed` | Düğümün yeniden çalışıp çalışmayacağını belirleyen tohum; FLUX kendi tohumunu seçer, bu nedenle gerçek sonuçlar bu değerden bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 4294967295 arası |

**Not:** İstem en az bir karakter içermelidir. FLUX 3 video düğümleriyle karşılaştırıldığında, 3.1 modeli dikey "9:21" en-boy oranını ekler. Görüntülenen fiyat `mode`, `resolution` ve `duration` değerlerine göre belirlenir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-----------|----------|-----------|
| `video` | Senkronize ses içeren üretilmiş video klibi. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Flux31TextToVideoNode/tr.md)

---
**Source fingerprint (SHA-256):** `d6295fe89deeb5a309edb22833099e10471e874ff7973d5ca0d7aed942186035`
