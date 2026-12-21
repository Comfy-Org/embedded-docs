# HappyWan Video Uzatma

Bu düğüm, HappyWan modelini kullanarak bir videoyu ileri veya geri doğru uzatır. Klibi bağlayın ve sonra ne olacağını ya da ondan önce ne olduğunu açıklayın; düğüm yalnızca yeni oluşturulan bölümü döndürür. Daha uzun tek bir klip elde etmek için özgün bölüm ile yeni bölümü Concatenate Video düğümüyle birleştirin.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `model` | Kullanılacak HappyWan model varyantı. `happywan-prime` daha yüksek sadakatli varyanttır ve fiyatı daha yüksektir. | DYNAMIC_COMBO | Evet | `"happywan"`<br>`"happywan-prime"` |

### happywan ve happywan-prime Girdileri

Her iki model varyantı, `resolution` dışında aynı parametre kümesini sunar: `happywan-prime` ayrıca `"4K"` ve `"4K HDR"` seçeneklerini de sunar ve `"4K HDR"` bir HDR çıktısı oluşturur.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `video` | Uzatılacak video. İstem metnini bu klibin devamı olarak yazın. | VIDEO | Evet | 2 ile 45 saniye arası, 24 ile 60 fps arası, her kenar 240 ile 4096 px arası, en fazla 8:1, H.264 MP4 kodlamasından sonra en fazla 200 MB |
| `prompt` | Videonun ardından ne olacağını açıklar. Geriye doğru uzatmak için ondan önce ne olduğunu açıklayın, örneğin "Bu klipten önce, ...". Boş bırakılabilir. | STRING | Evet | En fazla 25000 karakter |
| `resolution` | Çıktı çözünürlüğü. (varsayılan: `"720P"`) | COMBO | Evet | `"480P"`<br>`"720P"`<br>`"1080P"`<br>`"4K"`<br>`"4K HDR"` |
| `duration` | Yeni bölümün saniye cinsinden süresi. `"auto"` seçildiğinde model uzunluğu seçer, en fazla 45 saniye. (varsayılan: `"5"`) | COMBO | Evet | `"auto"`<br>`"2"` ile `"45"` arası (tam sayı saniye) |
| `audio` | Çıktı videosunun bir ses parçası içerip içermeyeceği. (varsayılan: true) | BOOLEAN | Evet | true<br>false |
| `seed` | Tohum, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar tohumdan bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |
| `watermark` | Sonuca AI tarafından oluşturulmuş bir filigran eklenip eklenmeyeceği. Gelişmiş seçenek. (varsayılan: false) | BOOLEAN | Evet | true<br>false |

**Kısıtlamalar:**

- Girdi videosu 2 ile 45 saniye arasında uzunlukta, 24 ile 60 fps arasında, her iki kenarı 240 ile 4096 piksel arasında ve her iki yönde en fazla 8:1 oranında olmalıdır. Düğüm, yüklemeden önce videoyu H.264 MP4 olarak yeniden kodlar ve bu kodlanmış kopya 200 MB'ın altında kalmalıdır; bu nedenle 200 MB'ın altındaki bir kaynak dosya yine de reddedilebilir. HDR videolar (HDR veya HDR PQ) kabul edilmez; bir SDR video bağlayın.
- Çıktı yalnızca yeni bölümü içerir; kaynak video dahil edilmez. İki bölümü birleştirmek için Concatenate Video kullanın.
- Çıktı, girdi videosunun en boy oranını korur ve süresi seçtiğiniz `duration` değeridir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
| --- | --- | --- |
| `video` | Yeni oluşturulan devam bölümü. Girdi videosunu içermez. | VIDEO |
| `last_frame` | Devam bölümünün son karesi; sonraki çekimin ilk karesi olarak kullanılabilir. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanVideoExtendApi/tr.md)

---
**Source fingerprint (SHA-256):** `0b718a4335db41e192ea022a1f248beb4c82e7eac56428ab9be6127aa138923b`
