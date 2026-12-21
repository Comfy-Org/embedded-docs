# HappyWan Video Düzenleme

Bu düğüm, HappyWan modelini kullanarak metin talimatlarıyla mevcut bir videoyu düzenler. Düzenlenecek klibi bağlayın ve değişikliği açıklayın; referans görseller, videolar ve sesler ek bağlam olarak eklenebilir ve istemde `@Image1`, `@Video2` ve `@Audio1` olarak belirtilebilir. Çıktı, girdi videosunun uzunluğunu ve şeklini korur.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `model` | Kullanılacak HappyWan model varyantı. `happywan-prime`, daha yüksek sadakatli varyanttır ve fiyatı daha yüksektir. | DYNAMIC_COMBO | Evet | `"happywan"`<br>`"happywan-prime"` |

### happywan ve happywan-prime Girdileri

Her iki model varyantı, `resolution` dışında aynı parametre kümesini sunar: `happywan-prime` ayrıca `"4K"` ve `"4K HDR"` seçeneklerini sunar ve `"4K HDR"` bir HDR çıktı oluşturur.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `video` | Düzenlenecek video. | VIDEO | Evet | 2 ile 45 saniye arası, 24 ile 60 fps arası, her kenarda 240 ile 4096 px arası, en fazla 8:1, H.264 MP4 kodlamasından sonra en fazla 200 MB |
| `prompt` | Düzenlemeyi açıklar. Düzenlenen video `@Video1`'dir; diğer bağlı medyalara `@Image1`, `@Video2`, `@Audio1` olarak başvurun. Boş bırakılabilir. | STRING | Evet | En fazla 25000 karakter |
| `resolution` | Çıktı çözünürlüğü. (varsayılan: `"720P"`) | COMBO | Evet | `"480P"`<br>`"720P"`<br>`"1080P"`<br>`"4K"`<br>`"4K HDR"` |
| `audio` | Çıktı videosunun bir ses parçası içerip içermediği. (varsayılan: true) | BOOLEAN | Evet | true<br>false |
| `seed` | Tohum değeri, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar tohum değerinden bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |
| `watermark` | Sonuca yapay zeka tarafından oluşturulmuş bir filigran eklenip eklenmeyeceği. Gelişmiş seçenek. (varsayılan: false) | BOOLEAN | Evet | true<br>false |

### Referans Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `reference_images` | Genişletilebilir yuva: en fazla 50 referans görsel bağlayın. Referanslar, girdi sırasına göre image1 ile image50 arasındaki numaralarla adlandırılır. | IMAGE | Hayır | 0 ile 50 görsel arası |
| `reference_videos` | Genişletilebilir yuva: en fazla 9 ek referans video bağlayın. Düzenlenen video `@Video1` etiketini aldığından bunlar video2 ile video10 arasındaki numaralarla adlandırılır. | VIDEO | Hayır | 0 ile 9 video arası |
| `reference_audios` | Genişletilebilir yuva: en fazla 10 referans ses klibi bağlayın. Referanslar, girdi sırasına göre audio1 ile audio10 arasındaki numaralarla adlandırılır. | AUDIO | Hayır | 0 ile 10 ses klibi arası |

**Kısıtlamalar:**

- İstemde düzenlenen video her zaman `@Video1`'dir ve ek referans videolar `@Video2`'den başlar.
- Her referans görsel tam olarak bir görsel içermelidir, toplu görsel olmamalıdır, en az 240×240 piksel olmalıdır ve her iki yönde de 8:1'den daha aşırı olmamalıdır.
- Her referans video 2 ile 45 saniye arasında uzunlukta, 24 ile 60 fps arasında, her kenarda 240 ile 4096 piksel arasında ve her iki yönde de en fazla 8:1 olmalıdır. Düğüm, yüklemeden önce videoyu H.264 MP4 olarak yeniden kodlar ve bu kodlanmış kopya 200 MB'ın altında kalmalıdır; bu nedenle 200 MB'ın altındaki bir kaynak dosya yine de reddedilebilir. Düzenlenen video ile tüm referans videoların toplam süresi 45 saniyeyi aşmamalıdır. HDR videolar (HDR veya HDR PQ) kabul edilmez; SDR videolar bağlayın.
- Her referans ses klibi 2 ile 45 saniye arasında uzunlukta olmalıdır ve tüm referans ses kliplerinin toplam süresi 45 saniyeyi aşmamalıdır.
- Çıktı, girdi videosunun en-boy oranını ve süresini kullanır; bunlardan herhangi birini değiştirecek bir ayar yoktur.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
| --- | --- | --- |
| `video` | Düzenlenen video; girdiyle aynı uzunluk ve şekle sahiptir. | VIDEO |
| `last_frame` | Düzenlenen videonun son karesi; takip eden bir çekimin ilk karesi olarak kullanılabilir. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanVideoEditApi/tr.md)

---
**Source fingerprint (SHA-256):** `1ed4e3b6e138d05d63977008a19964f2496dcadfc44304d17b3f5d5203426b37`
