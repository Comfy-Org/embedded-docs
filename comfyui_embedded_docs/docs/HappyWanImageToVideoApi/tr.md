# HappyWan Image to Video

Bu düğüm, HappyWan modelini kullanarak bir ilk kareden, bir son kareden veya her ikisinden video oluşturur. İki kareden en az birini bağlayın ve istediğiniz hareketi tanımlayın; düğüm isteği Wan API'sine gönderir ve bitmiş klibi son karesiyle birlikte döndürür, böylece videonun bittiği yerden daha fazla çekim zincirleyebilirsiniz.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
| --- | --- | --- | --- | --- |
| `model` | Kullanılacak HappyWan model varyantı. `happywan-prime` daha yüksek sadakatli varyanttır ve daha yüksek fiyatlandırılmıştır. | DYNAMIC_COMBO | Evet | `"happywan"`<br>`"happywan-prime"` |

### happywan ve happywan-prime Girdileri

Her iki model varyantı da aynı parametre kümesini sunar.

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
| --- | --- | --- | --- | --- |
| `first_frame` | Videonun başladığı kare. `first_frame`, `last_frame` veya her ikisini bağlayın; hiçbiri bağlı değilse düğüm başarısız olur. | IMAGE | Hayır | Tek görüntü, en az 240×240 piksel, en fazla 8:1 en-boy oranı |
| `last_frame` | Videonun bittiği kare. `first_frame`, `last_frame` veya her ikisini bağlayın. | IMAGE | Hayır | Tek görüntü, en az 240×240 piksel, en fazla 8:1 en-boy oranı |
| `prompt` | Hareketi ve sahneyi tanımlar. Boş bırakılabilir. | STRING | Evet | 25000 karaktere kadar |
| `resolution` | Çıktı çözünürlüğü. (varsayılan: `"720P"`) | COMBO | Evet | `"480P"`<br>`"720P"`<br>`"1080P"` |
| `ratio` | Çıktı en-boy oranı. `"adaptive"` ile çıktı, ilk karenin şeklini korur veya yalnızca son kare bağlıysa son karenin şeklini korur; diğer değerler kareyi kırpar. | COMBO | Evet | `"adaptive"`<br>`"16:9"`<br>`"9:16"`<br>`"1:1"`<br>`"4:3"`<br>`"3:4"`<br>`"21:9"` |
| `duration` | Saniye cinsinden çıktı süresi. `"auto"` ile model, 45 saniyeye kadar süreyi seçer. (varsayılan: `"5"`) | COMBO | Evet | `"auto"`<br>`"2"` ile `"45"` arası (tamsayı saniye) |
| `audio` | Çıktı videosunun bir ses parçası içerip içermediği. (varsayılan: true) | BOOLEAN | Evet | true<br>false |
| `seed` | Seed, düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar seed'den bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |
| `watermark` | Sonuca yapay zeka tarafından oluşturulmuş bir filigran eklenip eklenmeyeceği. Gelişmiş seçenek. (varsayılan: false) | BOOLEAN | Evet | true<br>false |

**Kısıtlamalar:**

- `first_frame` ve `last_frame`'den en az biri bağlı olmalıdır, aksi takdirde düğüm bir hata verir.
- Bağlanan her kare tek bir görüntü olmalı, bir toplu iş olmamalı, en az 240×240 piksel olmalı ve her iki yönde de 8:1'den daha aşırı olmamalıdır.
- `ratio` `"adaptive"` olarak ayarlandığında, çıktı bağlı karenin şeklini alır. Diğer herhangi bir değer, kareyi o orana kırpar.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
| --- | --- | --- |
| `video` | Oluşturulan video. `audio` etkinleştirildiğinde bir ses parçası içerir. | VIDEO |
| `last_frame` | Oluşturulan videonun son karesi, sonraki bir çekimin ilk karesi olarak kullanılabilir. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanImageToVideoApi/tr.md)

---
**Source fingerprint (SHA-256):** `928c14867756775354005e942ef7a21d1cec54b1d9d93faf068dc614eaedd354`
