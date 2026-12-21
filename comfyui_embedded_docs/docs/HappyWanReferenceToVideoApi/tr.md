# HappyWan Referanstan Videoya

Bu düğüm, HappyWan modelini kullanarak bir metin istemine ek olarak isteğe bağlı referans görseller, videolar ve seslerden video üretir. Referans medya serbestçe birleştirilebilir ve istemde `@Image1`, `@Video1` ve `@Audio1` olarak belirtilebilir; böylece model referanslarınızdan bir karakteri, bir stili veya bir ses parçasını yeni klibe taşıyabilir.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `model` | Kullanılacak HappyWan model varyantı. `happywan-prime` daha yüksek doğruluklu varyanttır ve fiyatı daha yüksektir. | DYNAMIC_COMBO | Evet | `"happywan"`<br>`"happywan-prime"` |

### happywan ve happywan-prime Girdileri

Her iki model varyantı da `resolution` dışında aynı parametre kümesini sunar: `happywan-prime` ayrıca `"4K"` ve `"4K HDR"` seçeneklerini sunar ve `"4K HDR"` bir HDR çıktısı oluşturur.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `prompt` | Videoyu açıklar. Bağlı referans medyaya `@Image1`, `@Video1`, `@Audio1` olarak başvurun; bunlar girdi sırasına göre her tür için numaralandırılır. Boş bırakılabilir. | STRING | Evet | En fazla 25000 karakter |
| `resolution` | Çıktı çözünürlüğü. (varsayılan: `"720P"`) | COMBO | Evet | `"480P"`<br>`"720P"`<br>`"1080P"`<br>`"4K"`<br>`"4K HDR"` |
| `ratio` | Çıktı en boy oranı. `"adaptive"` ile çıktı şekli bağlı referans görseller ve videolardan türetilir; her ikisi de bağlı değilse 16:9 olur; yalnızca ses içeren referanslar şekli değiştirmez. | COMBO | Evet | `"adaptive"`<br>`"16:9"`<br>`"9:16"`<br>`"1:1"`<br>`"4:3"`<br>`"3:4"`<br>`"21:9"` |
| `duration` | Çıktı süresi saniye cinsinden. `"auto"` ile model uzunluğu seçer, en fazla 45 saniye. (varsayılan: `"5"`) | COMBO | Evet | `"auto"`<br>`"2"` ile `"45"` arası (tam sayı saniye) |
| `audio` | Çıktı videosunun bir ses parçası içerip içermediği. (varsayılan: true) | BOOLEAN | Evet | true<br>false |
| `seed` | Seed, düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |
| `watermark` | Sonuca yapay zekâ tarafından oluşturulmuş bir filigran eklenip eklenmeyeceği. Gelişmiş seçenek. (varsayılan: false) | BOOLEAN | Evet | true<br>false |

### Referans Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `reference_images` | Genişletilebilir yuva: en fazla 50 referans görsel bağlayın. Referanslar girdi sırasına göre image1 ile image50 arasında numaralandırılır. | IMAGE | Hayır | 0 ile 50 görsel arası |
| `reference_videos` | Genişletilebilir yuva: en fazla 10 referans video bağlayın. Referanslar girdi sırasına göre video1 ile video10 arasında numaralandırılır. | VIDEO | Hayır | 0 ile 10 video arası |
| `reference_audios` | Genişletilebilir yuva: en fazla 10 referans ses klibi bağlayın. Referanslar girdi sırasına göre audio1 ile audio10 arasında numaralandırılır. | AUDIO | Hayır | 0 ile 10 ses klibi arası |

**Kısıtlamalar:**

- Bir istem veya en az bir referans girdisi sağlayın; aksi takdirde düğüm bir hata verir.
- İstemdeki referans etiketleri bağlı girdilerle eşleşmelidir. Örneğin, `@Image1` bağlı ilk referans görseldir ve `@Video2` bağlı ikinci referans videodur; etiketler girdi sırasına göre her tür için ayrı ayrı numaralandırılır ve bağlı girdi sayısının ötesine işaret eden bir etiket reddedilir.
- Her referans görsel, toplu iş (batch) değil, tam olarak bir görüntü içermelidir; en az 240×240 piksel olmalıdır ve her iki yönde de 8:1'den daha uç bir orana sahip olmamalıdır.
- Her referans video 2 ile 45 saniye arasında, 24 ile 60 fps arasında, her bir kenarı 240 ile 4096 piksel arasında olmalı ve her iki yönde de en fazla 8:1 olmalıdır. Düğüm, yüklemeden önce videoyu H.264 MP4 olarak yeniden kodlar ve bu kodlanmış kopya 200 MB'ın altında kalmalıdır; bu nedenle 200 MB'ın altındaki bir kaynak dosya yine de reddedilebilir. Tüm referans videoların toplam süresi 45 saniyeyi aşmamalıdır. HDR videolar (HDR veya HDR PQ) kabul edilmez; bir SDR video bağlayın.
- Her referans ses klibi 2 ile 45 saniye arasında olmalıdır ve tüm referans ses kliplerinin toplam süresi 45 saniyeyi aşmamalıdır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
| --- | --- | --- |
| `video` | Üretilen video. `audio` etkinleştirildiğinde bir ses parçası içerir. | VIDEO |
| `last_frame` | Üretilen videonun son karesi; takip eden çekimin ilk karesi olarak kullanılabilir. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanReferenceToVideoApi/tr.md)

---
**Source fingerprint (SHA-256):** `83789b49acec94bb46b7e6ecda7e89f638ed568d5c2cfa48576a0f96b57afbf3`
