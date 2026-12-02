# ByteDance Seed Audio 1.5 Video to Audio

ByteDance Seed Audio 1.5 ile bir videoyu seslendirin: konuşma görüntüye senkronize edilir, uyumlu ortam sesi, ses efektleri ve müzikle birlikte. Kliplerden en fazla 6 ses klonlayın veya bir ön ayar sesi kullanın. Düğüm, yeni ses parçasıyla birlikte videoyu, yalnızca ses parçasını ve altyazıları döndürür.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `video` | Seslendirilecek video, 4 saniyeden 6 dakikaya kadar. 1920x1080'den büyük videolar küçültülür ve çıktı videosu bu boyutu korur. | VIDEO | Evet | 4 saniye ile 6 dakika arası |
| `prompt` | Söylenecek tam kelimeleri tırnak içinde yazın; model, söylenecek kelimeler içermeyen istemleri reddeder. Tırnakların dışında sesleri, duyguyu ve sesleri tanımlayın ve ses kliplerine soket sırasına göre `@Audio1`, `@Audio2`, ... olarak başvurun. Birinin konuştuğu bir videoda, o kişinin söylediklerini yazın: `"text only"`, videoda duyulabilir konuşma olduğunda o kişinin sesini korur, `"voice clips"` bağladığınız sesleri klonlar ve `"preset voice"` satırları seçilen sesle okur. Ses, video ile aynı uzunluktadır. | STRING | Evet | - |
| `reference_mode` | Sesin nasıl koşullandırıldığı: `"text only"` istemdeki her şeyi açıklar, `"voice clips"` en fazla 6 klibi klonlar ve `"preset voice"` yerleşik bir ses kullanır. | DYNAMIC_COMBO | Evet | `"text only"`<br>`"voice clips"`<br>`"preset voice"` |
| `pitch_rate` | Yarım ton cinsinden perde kayması. (varsayılan: 0) | INT | Evet | -12 ile 12 arası |
| `seed` | Seed, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar seed'den bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

### "voice clips" Girdileri

Bu girdiler, `reference_mode` değeri `"voice clips"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `voices` | Klonlanacak sesler, istemde soket sırasına göre `@Audio1`, `@Audio2`, ... olarak başvurulur. Her klibin yalnızca ilk kanalı ve ilk 30 saniyesi kullanılır; 2 saniyeden kısa bir klip 2 saniyeye tamamlanır. | AUTOGROW | Evet | 1 ile 6 klip arası |

### "preset voice" Girdileri

Bu girdiler, `reference_mode` değeri `"preset voice"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `preset_voice` | İstemi okuyan yerleşik ses. Bu modda `@AudioN` etiketleri referans olarak kullanılmaz. | COMBO | Evet | Yerleşik ön ayar sesleri (varsayılan olarak ilk seçenek seçilidir) |

**Kısıtlamalar:**

* Video 4 saniye ile 6 dakika arasında olmalıdır. 1920x1080'den büyük videolar yüklemeden önce küçültülür ve döndürülen video bu daha küçük boyutu korur.
* İstem, söylenecek kelimeleri içermelidir; aksi takdirde model konuşma bulunamadığını bildirir.
* `"voice clips"` modunda en fazla 6 klip bağlanabilir ve her klibin yalnızca ilk 30 saniyesi kullanılır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `VIDEO` | Oluşturulan ses parçasıyla birlikte giriş videosu. | VIDEO |
| `AUDIO` | Oluşturulan ses parçasının kendisi: konuşma, ortam sesi, efektler ve müzik. | AUDIO |
| `subtitles` | Oluşturulan konuşma için SRT biçiminde altyazılar. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15VideoToAudio/tr.md)

---
**Source fingerprint (SHA-256):** `fa9fb32e9530172e9fc3521b2f32e895b1aa56ff958fcff83275038797bdeb31`
