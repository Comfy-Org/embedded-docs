# HappyWan Görüntüden Videoya

Bu düğüm, HappyWan modelini kullanarak bir ilk kareden, bir son kareden veya her ikisinden bir video oluşturur. İki kareden en az birini bağlayın ve istediğiniz hareketi açıklayın; düğüm isteği Wan API'sine gönderir ve tamamlanmış klibi son karesiyle birlikte döndürür; böylece videonun bittiği yerden sonraki çekimleri zincirleyebilirsiniz.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `model` | Kullanılacak HappyWan model varyantı. `happywan-prime` daha yüksek doğruluklu varyanttır ve fiyatı daha yüksektir. | DYNAMIC_COMBO | Evet | `"happywan"`<br>`"happywan-prime"` |

### happywan ve happywan-prime Girdileri

Her iki model varyantı da `resolution` dışında aynı parametre kümesini sunar: `happywan-prime` ayrıca `"4K"` ve `"4K HDR"` sunar ve `"4K HDR"` bir HDR çıktısı üretir.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `first_frame` | Videonun başladığı kare. `first_frame`, `last_frame` veya her ikisini bağlayın; ikisi de bağlı değilse düğüm başarısız olur. | IMAGE | Hayır | Tek görüntü, her kenar 240 ile 8000 piksel arası, en boy oranı en fazla 8:1 |
| `last_frame` | Videonun bittiği kare. `first_frame`, `last_frame` veya her ikisini bağlayın. | IMAGE | Hayır | Tek görüntü, her kenar 240 ile 8000 piksel arası, en boy oranı en fazla 8:1 |
| `prompt` | Hareketi ve sahneyi açıklar. Boş bırakılabilir. | STRING | Evet | En fazla 25000 karakter |
| `resolution` | Çıktı çözünürlüğü. (varsayılan: `"720P"`) | COMBO | Evet | `"480P"`<br>`"720P"`<br>`"1080P"`<br>`"4K"`<br>`"4K HDR"` |
| `ratio` | Çıktı en boy oranı. `"adaptive"` ile çıktı, ilk karenin veya yalnızca son kare bağlıysa son karenin şeklini korur; diğer değerler kareyi kırpar. | COMBO | Evet | `"adaptive"`<br>`"16:9"`<br>`"9:16"`<br>`"1:1"`<br>`"4:3"`<br>`"3:4"`<br>`"21:9"` |
| `duration` | Saniye cinsinden çıktı süresi. `"auto"` ile model, 45 saniyeye kadar uzunluğu seçer. (varsayılan: `"5"`) | COMBO | Evet | `"auto"`<br>`"2"` ile `"45"` arası (tam sayı saniye) |
| `audio` | Çıktı videosunun bir ses kanalı içerip içermediği. (varsayılan: true) | BOOLEAN | Evet | true<br>false |
| `seed` | Tohum, düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar tohumdan bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |
| `watermark` | Sonuca yapay zeka tarafından oluşturulmuş bir filigran eklenip eklenmeyeceği. Gelişmiş seçenek. (varsayılan: false) | BOOLEAN | Evet | true<br>false |

**Kısıtlamalar:**

- `first_frame` ve `last_frame` değerlerinden en az biri bağlı olmalıdır; aksi halde düğüm bir hata verir.
- Bağlanan her kare tek bir görüntü olmalıdır, toplu görüntü olmamalıdır, her kenarı 240 ile 8000 piksel arasında olmalıdır ve her iki yönde de 8:1 oranından daha aşırı olmamalıdır.
- `ratio` değeri `"adaptive"` olarak ayarlandığında çıktı, bağlanan karenin şeklini alır. Diğer herhangi bir değer kareyi bu orana kırpar.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
| --- | --- | --- |
| `video` | Oluşturulan video. `audio` etkinleştirildiğinde bir ses kanalı içerir. | VIDEO |
| `last_frame` | Oluşturulan videonun son karesi; sonraki bir çekimin ilk karesi olarak kullanılabilir. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanImageToVideoApi/tr.md)

---
**Source fingerprint (SHA-256):** `23527e4ff2e46ecbc7bdb0d8bb25980d9b3806691bcf2c08998b0eec0e13b7bc`
