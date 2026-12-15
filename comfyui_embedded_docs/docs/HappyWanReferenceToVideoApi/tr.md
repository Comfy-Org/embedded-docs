# HappyWan Reference to Video

Bu düğüm, HappyWan modelini kullanarak bir metin isteminden ve isteğe bağlı referans görseller, videolar ve seslerden video oluşturur. Referans medya serbestçe birleştirilebilir ve istemde `@Image1`, `@Video1` ve `@Audio1` olarak anılabilir; böylece model bir karakteri, stili veya film müziğini referanslarınızdan yeni klibe taşıyabilir.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `model` | Kullanılacak HappyWan model varyantı. `happywan-prime` daha yüksek sadakatli varyanttır ve daha yüksek fiyatlandırılır. | DYNAMIC_COMBO | Evet | `"happywan"`<br>`"happywan-prime"` |

### happywan ve happywan-prime Girdileri

Her iki model varyantı da aynı parametre kümesini sunar.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `prompt` | Videoyu açıklar. Bağlı referans medyaya, girdi sırasına göre her tür için numaralandırılmış olarak `@Image1`, `@Video1`, `@Audio1` biçiminde başvurun. Boş bırakılabilir. | STRING | Evet | 25000 karaktere kadar |
| `resolution` | Çıktı çözünürlüğü. (varsayılan: `"720P"`) | COMBO | Evet | `"480P"`<br>`"720P"`<br>`"1080P"` |
| `ratio` | Çıktı en-boy oranı. `"adaptive"` ile çıktı şekli bağlı referans görsellerden ve videolardan türetilir; hiçbiri bağlı değilse 16:9 olur; yalnızca ses içeren referanslar şekli değiştirmez. | COMBO | Evet | `"adaptive"`<br>`"16:9"`<br>`"9:16"`<br>`"1:1"`<br>`"4:3"`<br>`"3:4"`<br>`"21:9"` |
| `duration` | Saniye cinsinden çıktı süresi. `"auto"` ile model uzunluğu seçer, 45 saniyeye kadar. (varsayılan: `"5"`) | COMBO | Evet | `"auto"`<br>`"2"` ile `"45"` arası (tam sayı saniye) |
| `audio` | Çıktı videosunun bir ses parçası içerip içermediği. (varsayılan: true) | BOOLEAN | Evet | true<br>false |
| `seed` | Seed, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |
| `watermark` | Sonuca AI tarafından oluşturulmuş bir filigran eklenip eklenmeyeceği. Gelişmiş seçenek. (varsayılan: false) | BOOLEAN | Evet | true<br>false |

### Referans Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `reference_images` | Büyütülebilir yuva: en fazla 50 referans görsel bağlayın. Referanslar, girdi sırasına göre image1 ile image50 arasında numaralandırılır. | IMAGE | Hayır | 0 ile 50 görsel arası |
| `reference_videos` | Büyütülebilir yuva: en fazla 10 referans video bağlayın. Referanslar, girdi sırasına göre video1 ile video10 arasında numaralandırılır. | VIDEO | Hayır | 0 ile 10 video arası |
| `reference_audios` | Büyütülebilir yuva: en fazla 10 referans ses klibi bağlayın. Referanslar, girdi sırasına göre audio1 ile audio10 arasında numaralandırılır. | AUDIO | Hayır | 0 ile 10 ses klibi arası |

**Kısıtlamalar:**

- Bir istem veya en az bir referans girdisi sağlayın; aksi takdirde düğüm bir hata verir.
- İstemdeki referans etiketleri bağlı girdilerle eşleşmelidir. Örneğin, `@Image1` bağlı ilk referans görseldir ve `@Video2` bağlı ikinci referans videodur; etiketler girdi sırasına göre her tür için ayrı ayrı numaralandırılır ve bağlı girdi sayısının ötesine işaret eden bir etiket reddedilir.
- Her referans görsel tam olarak bir görsel içermelidir, bir toplu iş olmamalıdır, en az 240×240 piksel olmalıdır ve her iki yönde de 8:1'den daha aşırı olmamalıdır.
- Her referans video 2 ile 45 saniye arasında uzunlukta, 24 ile 60 fps arasında, her kenarı 240 ile 4096 piksel arasında olmalı ve her iki yönde de en fazla 8:1 olmalıdır. Düğüm, yüklemeden önce videoyu H.264 MP4 biçimine yeniden kodlar ve bu kodlanmış kopya 100 MB'ın altında kalmalıdır; bu nedenle 100 MB'ın altındaki bir kaynak dosya yine de reddedilebilir. Tüm referans videoların toplam süresi 45 saniyeyi aşmamalıdır.
- Her referans ses klibi 2 ile 45 saniye arasında uzunlukta olmalıdır ve tüm referans ses kliplerinin toplam süresi 45 saniyeyi aşmamalıdır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
| --- | --- | --- |
| `video` | Oluşturulan video. `audio` etkinleştirildiğinde bir ses parçası içerir. | VIDEO |
| `last_frame` | Oluşturulan videonun son karesi; takip eden bir çekimin ilk karesi olarak kullanılabilir. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanReferenceToVideoApi/tr.md)

---
**Source fingerprint (SHA-256):** `47151e8953bfa91edf454a7eb74e41eae6f9341c92366a0d4a18e59a953eae5b`
