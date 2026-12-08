# HappyWan Video Edit

Bu düğüm, HappyWan modelini kullanarak metin talimatlarıyla mevcut bir videoyu düzenler. Düzenlenecek klibi bağlayın ve değişikliği tanımlayın; referans görüntüler, videolar ve sesler ek bağlam olarak eklenebilir ve istemde `@Image1`, `@Video2` ve `@Audio1` olarak atıfta bulunulabilir. Çıktı, giriş videosunun uzunluğunu ve şeklini korur.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `model` | Kullanılacak HappyWan model varyantı. `happywan-prime` daha yüksek sadakatli varyanttır ve fiyatı daha yüksektir. | DYNAMIC_COMBO | Evet | `"happywan"`<br>`"happywan-prime"` |

### happywan ve happywan-prime Girdileri

Her iki model varyantı da aynı parametre kümesini sunar.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `video` | Düzenlenecek video. | VIDEO | Evet | 2 ile 45 saniye arası, 24 ile 60 fps arası, her kenar için 240 ile 4096 piksel arası, en fazla 8:1, H.264 MP4 kodlamasından sonra en fazla 100 MB |
| `prompt` | Düzenlemeyi tanımlar. Düzenlenen video `@Video1`'dir; diğer bağlı medyalara `@Image1`, `@Video2`, `@Audio1` olarak atıfta bulunun. Boş bırakılabilir. | STRING | Evet | En fazla 25000 karakter |
| `resolution` | Çıktı çözünürlüğü. (varsayılan: `"720P"`) | COMBO | Evet | `"480P"`<br>`"720P"`<br>`"1080P"` |
| `audio` | Çıktı videosunun bir ses parçası içerip içermediği. (varsayılan: true) | BOOLEAN | Evet | true<br>false |
| `seed` | Tohum, düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar tohumdan bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |
| `watermark` | Sonuca yapay zeka tarafından oluşturulmuş bir filigran eklenip eklenmeyeceği. Gelişmiş seçenek. (varsayılan: false) | BOOLEAN | Evet | true<br>false |

### Referans Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `reference_images` | Büyütülebilir yuva: 50 adede kadar referans görüntü bağlayın. Referanslar, giriş sırasına göre image1 ile image50 arası olarak numaralandırılır. | IMAGE | Hayır | 0 ile 50 görsel arası |
| `reference_videos` | Büyütülebilir yuva: 9 adede kadar ek referans video bağlayın. Düzenlenen video `@Video1` etiketini aldığı için video2 ile video10 arası olarak numaralandırılırlar. | VIDEO | Hayır | 0 ile 9 video arası |
| `reference_audios` | Büyütülebilir yuva: 10 adede kadar referans ses klibi bağlayın. Referanslar, giriş sırasına göre audio1 ile audio10 arası olarak numaralandırılır. | AUDIO | Hayır | 0 ile 10 ses klibi arası |

**Kısıtlar:**

- Düzenlenen video, istemde her zaman `@Video1`'dir ve ek referans videolar `@Video2`'den başlar.
- Her referans görüntü tam olarak bir görüntü içermelidir, bir toplu iş değil; en az 240×240 piksel olmalıdır ve her iki yönde de 8:1'den daha uç olmamalıdır.
- Her referans video 2 ile 45 saniye arası uzunlukta, 24 ile 60 fps arası, her kenarda 240 ile 4096 piksel arası olmalı ve her iki yönde de en fazla 8:1 olmalıdır. Düğüm, yüklemeden önce videoyu H.264 MP4 olarak yeniden kodlar ve bu kodlanmış kopya 100 MB'ın altında kalmalıdır; bu nedenle 100 MB'ın altındaki bir kaynak dosya yine de reddedilebilir. Düzenlenen videonun ve tüm referans videoların toplam süresi 45 saniyeyi aşmamalıdır.
- Her referans ses klibi 2 ile 45 saniye arası uzunlukta olmalıdır ve tüm referans ses kliplerinin toplam süresi 45 saniyeyi aşmamalıdır.
- Çıktı, giriş videosunun en-boy oranını ve süresini kullanır; ikisini de değiştirecek bir ayar yoktur.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
| --- | --- | --- |
| `video` | Girişle aynı uzunluk ve şekle sahip, düzenlenmiş video. | VIDEO |
| `last_frame` | Düzenlenmiş videonun son karesi; sonraki bir çekimin ilk karesi olarak kullanılabilir. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanVideoEditApi/tr.md)

---
**Source fingerprint (SHA-256):** `91a200ba34695eb53fc4d30d92f216878abf0dbbfbb2a4544cd63cdc6e82e80b`
