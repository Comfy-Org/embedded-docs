# ByteDance Seed Audio 1.5 Video to Audio

ByteDance Seed Audio 1.5 ile bir videoyu seslendirin: konuşma görüntüyle senkronize, uyumlu ortam sesi, ses efektleri ve müzikle birlikte. Kliplerden 6 adede kadar ses klonlayın veya ön ayarlı bir ses kullanın. Düğüm, yeni ses parçasıyla birlikte videoyu, ses parçasını tek başına ve altyazıları döndürür.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `video` | Seslendirilecek video, 4 saniye ile 6 dakika arası. 1920x1080'den büyük videolar küçültülür ve çıktı videosu bu boyutu korur. | VIDEO | Evet | 4 saniye ile 6 dakika arası |
| `prompt` | Söylenecek tam kelimeleri tırnak içinde yazın; model, konuşma kelimeleri içermeyen istemleri reddeder. Ses tonlarını, duyguyu ve sesleri tırnak dışında tanımlayın ve ses kliplerine soket sırasına göre `@Audio1`, `@Audio2`, ... olarak başvurun. Birinin konuştuğu bir videoda, o kişinin söylediklerini yazın; o kişi kendi sesini korur. Ses, videoyla aynı uzunluktadır. | STRING | Evet | 1 ile 6 dakika arası |
| `reference_mode` | Sesin nasıl koşullandırıldığı: `"text only"` her şeyi istemde tanımlar, `"voice clips"` 6 adede kadar klibi klonlar ve `"preset voice"` yerleşik bir ses kullanır. | DYNAMIC_COMBO | Evet | `"text only"`<br>`"voice clips"`<br>`"preset voice"` |
| `pitch_rate` | Semiton cinsinden perde kayması. (varsayılan: 0) | INT | Evet | -12 ile 12 arası |
| `seed` | Tohum, düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar tohumdan bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

### "voice clips" Girdileri

Bu girdiler `reference_mode` değeri `"voice clips"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `voices` | Klonlanacak sesler, istemde soket sırasına göre `@Audio1`, `@Audio2`, ... olarak başvurulur. Her klipin ilk 30 saniyesi kullanılır. | AUTOGROW | Evet | 1 ile 6 klip arası |

### "preset voice" Girdileri

Bu girdiler `reference_mode` değeri `"preset voice"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `preset_voice` | İstemi okuyan yerleşik ses. `@AudioN` etiketleri bu modda referans olarak kullanılmaz. | COMBO | Evet | Yerleşik ön ayarlı sesler (varsayılan olarak ilk seçenek seçili) |

**Kısıtlamalar:**

* Video 4 saniye ile 6 dakika arasında olmalıdır. 1920x1080'den büyük videolar yüklemeden önce küçültülür ve döndürülen video bu daha küçük boyutu korur.
* İstem, söylenecek kelimeleri içermelidir, aksi takdirde model konuşma bulunamadığını bildirir.
* `"voice clips"` modunda, 6 adede kadar klip bağlanabilir ve her klipin yalnızca ilk 30 saniyesi kullanılır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `VIDEO` | Oluşturulan ses parçasıyla birlikte giriş videosu. | VIDEO |
| `AUDIO` | Tek başına oluşturulan ses parçası: konuşma, ortam sesi, efektler ve müzik. | AUDIO |
| `subtitles` | Oluşturulan konuşma için altyazılar, SRT formatında. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15VideoToAudio/tr.md)

---
**Source fingerprint (SHA-256):** `fa9fb32e9530172e9fc3521b2f32e895b1aa56ff958fcff83275038797bdeb31`
