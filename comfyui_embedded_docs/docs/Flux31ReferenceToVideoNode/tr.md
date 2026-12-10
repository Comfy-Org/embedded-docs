# Flux 3.1 Reference to Video

Flux 3.1 Reference to Video düğümü, FLUX 3.1 ile 1 ile 8 arası referanstan senkronize sesli bir video oluşturur. Görüntüler özneleri ve sahne ortamlarını taşır, bir klip hareketini kazandırır veya yerinde düzenlenir, ses ise müziği veya seslendirmeyi oluşturur. Referanslara istemde `@Image1`, `@Video1` ve `@Audio1` olarak başvurulur; her tür, bağlantı sırasına göre kendi içinde numaralandırılır.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `images` | İstemde `@Image1`, `@Image2` vb. olarak adlandırılan referans görüntüleri. Toplu bir girdi, her görüntü için bir kez sayılır. | IMAGE | Hayır | 0 ile 8 görsel arası |
| `videos` | `@Video1`, `@Video2` vb. olarak adlandırılan referans klipleri. Her klibin yalnızca ilk 20 saniyesi kullanılır. | VIDEO | Hayır | 0 ile 8 klip arası |
| `audios` | `@Audio1`, `@Audio2` vb. olarak adlandırılan referans ses. Her klip 60 saniyeye kadar olabilir. | AUDIO | Hayır | 0 ile 8 klip arası |
| `prompt` | Klibin neyi göstermesi ve nasıl ses çıkarması gerektiğini ve her referansın ne için kullanılacağını belirtir; bunlara `@Image1`, `@Video1` ve `@Audio1` olarak başvurun. Bir klibi düzenlemek için onu video olarak bağlayın ve nelerin değişeceğini, nelerin aynı kalacağını söyleyin. (varsayılan: "") | STRING | Evet | En fazla 32,768 karakter |
| `mode` | "quality" en iyi sonucu verir, özellikle referanslarla; "fast" daha hızlı sonuç döndürür ve saniye başına daha az maliyetlidir. (varsayılan: "quality") | COMBO | Evet | "fast"<br>"quality" |
| `aspect_ratio` | Çıktı en-boy oranı. "auto", istemden ve mevcut girdilerden seçilir. (varsayılan: "auto") | COMBO | Evet | "auto"<br>"21:9"<br>"2:1"<br>"16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"9:21" |
| `duration` | Saniye cinsinden klip uzunluğu. (varsayılan: "5") | COMBO | Evet | "5" ile "20" arası (tam sayı saniye) |
| `resolution` | Çıktı çözünürlüğü. Boyutlar 32'nin katlarıdır; bu nedenle 16:9'da 720p, 1280x704'tür. (varsayılan: "720p") | COMBO | Evet | "720p"<br>"1080p"<br>"1440p"<br>"2160p" |
| `safety_tolerance` | Moderasyon toleransı; 0 en katı değerdir. (gelişmiş parametre, varsayılan: 4) | INT | Evet | 0 ile 4 arası |
| `seed` | Düğümün yeniden çalışıp çalışmayacağını belirleyen tohum; FLUX kendi tohumunu seçer, bu nedenle gerçek sonuçlar bu değerden bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 4294967295 arası |

**Kısıtlar:**

- `images`, `videos` ve `audios` genelinde toplamda 1 ile 8 arası referans bağlayın. Düğüm, bir toplu girdinin her görüntüsünü ayrı ayrı sayar.
- İstemdeki bir referans etiketi bağlı bir girdiyle eşleşmelidir. Örneğin, yalnızca bir görüntü bağlıyken `@Image2` başarısız olur ve hiç ses bağlı değilken `@Audio1` başarısız olur.
- İstem en az bir karakter içermelidir.
- Görüntülenen fiyat `mode`, `resolution` ve `duration` değerlerine göre belirlenir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `video` | Senkronize ses ile birlikte oluşturulan video klibi. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Flux31ReferenceToVideoNode/tr.md)

---
**Source fingerprint (SHA-256):** `721c927a89515b9796d7660f0036376e969daa72cec91941574378014bac0440`
