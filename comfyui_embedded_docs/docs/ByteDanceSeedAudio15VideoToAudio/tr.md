# ByteDance Seed Audio 1.5 Video to Audio

ByteDance Seed Audio 1.5 ile bir videoyu seslendirin: görüntüyle senkronize konuşma, uyumlu ortam sesi, ses efektleri ve müzik. Kliplerden 6'ya kadar ses klonlayın veya hazır bir ses kullanın. Düğüm, yeni ses parçasıyla birlikte videoyu, yalnızca ses parçasını ve altyazıları döndürür.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `video` | Seslendirilecek video, 4 saniye ile 6 dakika arası. 1920x1080'den büyük videolar küçültülür ve çıktı videosu bu boyutu korur. | VIDEO | Evet | 4 saniye ile 6 dakika arası |
| `prompt` | Konuşulacak tam sözcükleri tırnak içinde yazın; model, konuşulacak sözcükler içermeyen istemleri reddeder. Konuşmacı seslerini, duyguyu ve sesleri tırnak işaretlerinin dışında açıklayın ve ses kliplerine soket sırasına göre `@Audio1`, `@Audio2`, ... olarak başvurun. Birinin konuştuğu videoda, o kişinin söylediklerini yazın; o kişi kendi sesini korur. Ses, videoyla aynı uzunluktadır. | STRING | Evet | - |
| `reference_mode` | Sesin nasıl koşullandırıldığı: `"text only"` istemdeki her şeyi açıklar, `"voice clips"` 6'ya kadar klibi klonlar ve `"preset voice"` yerleşik bir ses kullanır. | DYNAMIC_COMBO | Evet | `"text only"`<br>`"voice clips"`<br>`"preset voice"` |
| `pitch_rate` | Yarım ton cinsinden perde kaydırması. (varsayılan: 0) | INT | Evet | -12 ile 12 arası |
| `seed` | Seed, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

### "voice clips" Girdileri

Bu girdiler, `reference_mode` değeri `"voice clips"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `voices` | Klonlanacak seslere istemde soket sırasına göre `@Audio1`, `@Audio2`, ... olarak başvurulur. Her klibin ilk 30 saniyesi kullanılır. | AUTOGROW | Evet | 1 ile 6 klip arası |

### "preset voice" Girdileri

Bu girdiler, `reference_mode` değeri `"preset voice"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `preset_voice` | İstemi okuyan yerleşik ses. `@AudioN` etiketleri bu modda referans olarak kullanılmaz. | COMBO | Evet | Yerleşik hazır sesler (ilk seçenek varsayılan olarak seçilidir) |

**Kısıtlamalar:**

* Video 4 saniye ile 6 dakika arasında olmalıdır. 1920x1080'den büyük videolar yüklemeden önce küçültülür ve döndürülen video bu daha küçük boyutu korur.
* İstem, konuşulacak sözcükleri içermelidir; aksi takdirde model konuşma bulunamadığını bildirir.
* `"voice clips"` modunda 6'ya kadar klip bağlanabilir ve her klibin yalnızca ilk 30 saniyesi kullanılır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `VIDEO` | Oluşturulan ses parçasıyla birlikte giriş videosu. | VIDEO |
| `AUDIO` | Yalnızca oluşturulan ses parçası: konuşma, ortam sesi, efektler ve müzik. | AUDIO |
| `subtitles` | Oluşturulan konuşma için SRT biçiminde altyazılar. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15VideoToAudio/tr.md)

---
**Source fingerprint (SHA-256):** `fa9fb32e9530172e9fc3521b2f32e895b1aa56ff958fcff83275038797bdeb31`
