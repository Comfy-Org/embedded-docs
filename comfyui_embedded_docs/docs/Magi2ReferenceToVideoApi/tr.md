# MAGI-2 Referanstan Videoya

MAGI-2 modeliyle bir metin isteminden ve referans görseller, videolar veya sesten video üretir. Referans medya; karakterleri, mekanları, kamera hareketlerini veya sesleri tutarlı tutar ve istemde @Image1, @Video1 ve @Audio1 olarak belirtilir. Düğüm, referansları yükler, isteği MAGI API'sine gönderir ve `generate_audio` açıkken yerleşik sesli, 4 ile 30 saniye arasında 1080p bir video döndürür. En az bir referans girişi bağlanmalıdır.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Videonun metin açıklaması. Bağlanan referanslara @Image1, @Video1 ve @Audio1 olarak, her tür kendi içinde giriş sırasına göre numaralandırılarak başvurun; bir toplu işteki her görsel sayılır. En az bir boşluk olmayan karakter içermelidir. Varsayılan: boş. | STRING | Evet | Çok satırlı metin, en fazla 15.000 karakter |
| `reference_images` | Büyütülebilir yuva: en fazla 10 referans görsel bağlayın. Her yuva bir görsel tutar ve bir toplu işteki her görsel sınıra dahil edilir. | IMAGE | Hayır | 0 ile 10 görsel arası |
| `reference_videos` | Büyütülebilir yuva: en fazla 5 referans video bağlayın. 30 sn'den uzun klipler ilk 30 sn'lerine kısaltılır ve her referans türü toplamda 30 sn'ye kısaltılır; her video en az 2 sn uzunluğunda olmalıdır. | VIDEO | Hayır | 0 ile 5 video arası |
| `reference_audios` | Büyütülebilir yuva: en fazla 5 referans ses klibi bağlayın. 30 sn'den uzun klipler ilk 30 sn'lerine kısaltılır ve her referans türü toplamda 30 sn'ye kısaltılır; 2 sn'den kısa sesler sessizlikle doldurulur. | AUDIO | Hayır | 0 ile 5 ses klibi arası |
| `duration` | Çıktı videosunun saniye cinsinden uzunluğu. Varsayılan: 5. | INT | Evet | 4 ile 30 saniye arası (adım: 1) |
| `aspect_ratio` | Çıktı videosunun en-boy oranı. Varsayılan: 16:9. | COMBO | Evet | "16:9"<br>"9:16"<br>"1:1"<br>"4:3"<br>"3:4"<br>"21:9" |
| `resolution` | Çıktı videosunun çözünürlüğü. | COMBO | Evet | "1080p" |
| `generate_audio` | Çıktı videosunun yerleşik bir ses parçası içerip içermediği. Varsayılan: true. | BOOLEAN | Evet | true<br>false |
| `seed` | Üretim için kullanılan tohum. Tohumu değiştirmek düğümü yeniden çalıştırır; MAGI-2 sonuçları aynı tohumla bile değişiklik gösterir. Varsayılan: 42. | INT | Evet | 0 ile 4294967295 arası |

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `video` | Oluşturulan video dosyası. `generate_audio` etkinleştirildiğinde bir ses parçası içerir. | VIDEO |

**Kısıtlamalar:**

- En az bir referans görsel, video veya ses girişi bağlayın; üç referans yuvasının tümü boş olduğunda düğüm başarısız olur.
- İstem zorunludur; boş veya yalnızca boşluklardan oluşan bir istem reddedilir.
- Toplamda en fazla 10 referans görsel; her toplu işteki her görsel sayılır.
- Her referans video en az 2 sn uzunluğunda olmalıdır. 30 sn'den uzun klipler ilk 30 sn'lerine kısaltılır ve her referans türünün toplam süresi 30 sn ile sınırlandırılır. Referanslar kısaltıldığında klip başından alınır.
- 2 sn'den kısa referans sesler sessizlikle doldurulur. 200 MB'tan büyük referans videolar, yüklemeden önce en-boy oranı korunarak 1920×1080 piksel bütçesine (2.073.600 piksel) küçültülür.

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Magi2ReferenceToVideoApi/tr.md)

---
**Source fingerprint (SHA-256):** `b9bb733691c459cca647b8ffdbe089481a2be5f4ff33610ad4327f61fea98d7f`
