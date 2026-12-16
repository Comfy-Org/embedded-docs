# PixVerse V7 Reference to Video

PixVerse V7 ile referans görseller, videolar ve sesten en fazla 60 saniyelik bir video oluşturur. Referansları istemde adlandırın; örneğin, '@Image1, @Video1 gibi dans eder ve @Audio1'in ritmine uyar'. En az bir referans bağlayın; düğüm PixVerse'in bitirmesini bekler ve tamamlanan videoyu döndürür.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model` | Model ve oluşturma ayarları. | DYNAMIC_COMBO | Evet | `"PixVerse V7"` |

### PixVerse V7 Girdileri

Bu girdiler, `model` `"PixVerse V7"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `images` | İstemde @Image1, @Image2, ... olarak adlandırılan karakterler, ürünler, sahneler veya stil için referans görseller. | AUTOGROW | Hayır | 0 ile 30 görsel arası |
| `videos` | Hareket, kamera hareketi veya düzenlenecek içerik için referans videolar; istemde @Video1, @Video2, ... olarak adlandırılır. Her biri en az 3 saniye, toplamda en fazla 30 saniye. Bunların uzunluğu çıktıya ek olarak faturalandırılır. | AUTOGROW | Hayır | 0 ile 5 video arası |
| `audios` | Sesler, müzik veya ritim için referans ses dosyaları; istemde @Audio1, @Audio2, ... olarak adlandırılır. Her biri en az 3 saniye, toplamda en fazla 30 saniye. | AUTOGROW | Hayır | 0 ile 5 ses dosyası arası |
| `prompt` | Referansların nasıl kullanılacağını açıklayan istem; referanslar @Image1, @Video1, @Audio1 olarak adlandırılır. Yalnızca ses bağlıysa isteğe bağlıdır. Varsayılan: boş dize. | STRING | Evet | 0 ile 20000 karakter arası |
| `aspect_ratio` | Çıktı en boy oranı. `auto`, bir referans görsel veya video gerektirir. | COMBO | Evet | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"2:3"`<br>`"3:2"`<br>`"21:9"`<br>`"auto"` |
| `quality` | Çıktı çözünürlüğü. Tam kare boyutu en boy oranına bağlıdır; ör. 480p, 16:9'da 854x480 ve 1:1'de 640x640'tır. Varsayılan: `"720p"`. | COMBO | Evet | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"2k"` |
| `duration_seconds` | Oluşturulan videonun saniye cinsinden uzunluğu. Varsayılan: 5. | INT | Evet | 3 ile 60 arası |
| `generate_audio` | Videoyla birlikte yerel bir ses parçası oluşturur. Varsayılan: True. | BOOLEAN | Evet | True<br>False |
| `seed` | Tohum, düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar tohumdan bağımsız olarak deterministik değildir. Varsayılan: 42. | INT | Evet | 0 ile 2147483647 arası |

**Kısıtlar ve davranış:**

* En az bir referans görsel, video veya ses bağlayın.
* `aspect_ratio` `"auto"` bir referans görsel veya videonun bağlı olmasını gerektirir; yalnızca ses varsa sabit bir en boy oranı seçin.
* Yalnızca ses bağlıysa istem zorunlu değildir; aksi halde zorunludur ve istem 20000 karakterle sınırlıdır.
* Her referans video ve her referans ses klibi en az 3 saniye uzunluğunda olmalıdır; bağlı videoların toplamı en fazla 30 saniye olabilir (aynı sınır ses klipleri için de geçerlidir).
* Referans videolar MP4 (H.264) biçimine dönüştürülür; 50 MB'tan büyük bir video hata verir ve uzun kenarı 3836 pikselin üzerinde olan videolar küçültülür.
* Referanslar @Image1, @Video1, @Audio1 vb. şeklinde adlandırılır; bağlı olmayan bir referansın adı belirtilirse hata oluşur.
* Düğüm, PixVerse'in videoyu oluşturmayı bitirmesini bekler ve ardından videoyu indirir. PixVerse zaten eşzamanlı oluşturma sayısının üst sınırında çalışıyorsa, sağlayıcı hesabının kredisi bittiyse veya içerik denetimi istemi reddederse istek bir hatayla başarısız olur.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `VIDEO` | Oluşturulan video. `generate_audio` etkinleştirildiğinde yerel bir ses parçası içerir. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/PixverseV7ReferenceToVideoNode/tr.md)

---
**Source fingerprint (SHA-256):** `a8475c8824059703f8abb4d1b957118b3d4464ced47f74f72254a8cc601e1f25`
