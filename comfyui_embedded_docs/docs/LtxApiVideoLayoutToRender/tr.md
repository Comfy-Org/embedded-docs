# LTX Video Layout to Render

Bir referans görselin görünümünde, örneğin kil render veya görüntü alanı playblast gibi bir 3B düzen render edin. Düzen kamerayı, hareketi ve zamanlamayı belirler; görünüm görseli ilk kare olur. Çıktı, girdi videosunun boyutunu, kare hızını, kare sayısını ve sesini korur.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `video` | Düzen videosu. Saniyede 20 ile 60 kare arasında olmalı, 2 ile 385 kare içermeli, uzun kenarı en fazla 1920 piksel ve kısa kenarı en az 512 piksel olmalıdır. | VIDEO | Evet | — |
| `look` | Düzenin son görünümde render edilmiş ilk karesi; örneğin bir görsel düzenleme modeliyle. Videoya göre ortadan kırpılır ve başka bir sahneyi gösteren bir görünüm, düzenin içeriğini değiştirir. Tam olarak bir görsel bağlayın; toplu görüntü reddedilir. | IMAGE | Evet | — |
| `keyframes` | Klibe sabitlenecek daha kaç render edilmiş düzen karesi olduğunu belirtir. Bir sayı seçildiğinde aşağıda o kadar `image_N` / `frame_N` çifti görünür. | DYNAMIC_COMBO | Evet | `"0"`<br>`"1"`<br>`"2"`<br>`"3"` |
| `prompt` | Render'ı tanımlayın. Sonucu görünüm görseli yönlendirir; bu nedenle varsayılan, düzenle eşleştiğinde çalışır. Burada adı geçen nesneler, düzende hiç olmasa bile görünebilir. Boş olamaz. (varsayılan: "Render the layout in the look of the reference.") | STRING | Evet | 1 ile 5000 karakter arası |
| `seed` | Tohum, düğümün yeniden çalıştırılıp çalıştırılmayacağını belirler; sonuçlar tohumdan bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 4294967295 arası |

### Anahtar Kare Girdileri

Bu girdiler en az bir anahtar kare seçildiğinde görünür; seçilen sayıya göre `image_1` / `frame_1` ile `image_N` / `frame_N` arasında adlandırılır.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `image_N` | Görünüm görseliyle aynı görünümde render edilmiş bir düzen karesi. Görünümü değiştiren bir sabit görüntü render'a taşınmaz. Anahtar kare başına tam olarak bir görsel bağlayın; toplu görüntü reddedilir. | IMAGE | Evet | — |
| `frame_N` | Bu sabit görüntünün render edildiği düzen karesi; Get Image from Batch düğümünün `batch_index` girdisinde olduğu gibi 0'dan başlayarak sayılır. Videoda bulunmalıdır. (varsayılan: 0) | INT | Evet | 0 ile 384 arası |
| `strength` | Sabit görüntülerin karelerini ne kadar sıkı sabitlediğini belirtir. 1 civarında klip, bir sabit görüntüden önce bir kare atlayabilir; 0.5'in altında görünümden farklı olan bir sabit görüntü birkaç kare boyunca yanıp söner. (varsayılan: 0.75) | FLOAT | Evet | 0.0 ile 1.0 arası (adım: 0.05) |

**Not:** İki anahtar kare aynı kareyi kullanamaz. En-boy oranı videodan yaklaşık %1'den fazla farklı olan bir anahtar kare, yüklenmeden önce video boyutuna yeniden ölçeklenir; bu nedenle mümkünse sabit görüntüyü klibin çerçevelemesiyle render edin.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `video` | Düzenlemeye görünüm uygulanmış render edilmiş video. Girdi videosunun boyutunu, kare hızını, kare sayısını ve sesini korur. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/LtxApiVideoLayoutToRender/tr.md)

---
**Source fingerprint (SHA-256):** `55e7d51501dfe24b99b7069bcd0dc5ecbcbf75525a81d000ca0cc0b63b61d5cd`
