# HappyWan Video Extend

Bu düğüm, HappyWan modelini kullanarak bir videoyu ileri veya geri yönde devam ettirir. Klibi bağlayın ve bundan sonra ne olduğunu ya da bundan önce ne olduğunu açıklayın; düğüm yalnızca yeni oluşturulan kısmı döndürür. Daha uzun tek bir klip elde etmek için orijinal ile yeni kısmı Concatenate Video düğümüyle birleştirin.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `model` | Kullanılacak HappyWan model varyantı. `happywan-prime` daha yüksek sadakatli varyanttır ve fiyatı daha yüksektir. | DYNAMIC_COMBO | Evet | `"happywan"`<br>`"happywan-prime"` |

### happywan ve happywan-prime Girdileri

Her iki model varyantı da aynı parametre kümesini sunar.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `video` | Uzatılacak video. İstem metnini bu klibin devamı olarak yazın. | VIDEO | Evet | 2 ile 45 saniye arası, 24 ile 60 fps arası, her kenar 240 ile 4096 piksel arası, en fazla 8:1, H.264 MP4 kodlamasından sonra en fazla 100 MB |
| `prompt` | Videodan sonra ne olduğunu açıklar. Geriye doğru uzatmak için videodan önce ne olduğunu açıklayın, örneğin "Bu klipten önce, ...". Boş bırakılabilir. | STRING | Evet | En fazla 25000 karakter |
| `resolution` | Çıktı çözünürlüğü. (varsayılan: `"720P"`) | COMBO | Evet | `"480P"`<br>`"720P"`<br>`"1080P"` |
| `duration` | Yeni bölümün saniye cinsinden süresi. `"auto"` ile model uzunluğu seçer, en fazla 45 saniye. (varsayılan: `"5"`) | COMBO | Evet | `"auto"`<br>`"2"` ile `"45"` arası (tam sayı saniye) |
| `audio` | Çıktı videosunun bir ses parçası içerip içermediği. (varsayılan: true) | BOOLEAN | Evet | true<br>false |
| `seed` | `seed`, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar `seed` değerinden bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |
| `watermark` | Sonuca yapay zekâ tarafından oluşturulmuş bir filigran eklenip eklenmeyeceği. Gelişmiş seçenek. (varsayılan: false) | BOOLEAN | Evet | true<br>false |

**Kısıtlar:**

- Girdi videosu 2 ile 45 saniye arası uzunlukta, 24 ile 60 fps arası, her kenarı 240 ile 4096 piksel arası ve her iki yönde de en fazla 8:1 olmalıdır. Düğüm, yüklemeden önce videoyu H.264 MP4 olarak yeniden kodlar ve bu kodlanmış kopya 100 MB'ın altında kalmalıdır; bu nedenle 100 MB'ın altındaki bir kaynak dosya yine de reddedilebilir.
- Çıktı yalnızca yeni bölümü içerir; kaynak video dahil edilmez. İkisini birleştirmek için Concatenate Video kullanın.
- Çıktı, girdi videosunun en-boy oranını korur ve süresi seçtiğiniz `duration` değeridir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
| --- | --- | --- |
| `video` | Yeni oluşturulan devam bölümü. Girdi videosunu içermez. | VIDEO |
| `last_frame` | Devam bölümünün son karesi; sonraki bir çekimin ilk karesi olarak kullanılabilir. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanVideoExtendApi/tr.md)

---
**Source fingerprint (SHA-256):** `6e5708278abcb05759019201abc7a8118f88d883ba263701dd764db82a9216d8`
