# ByteDance Seed Audio 1.5

ByteDance Seed Audio 1.5 ile tek bir istemden konuşma, çok konuşmacılı diyalog ve şarkı sözleri içeren şarkılar; bunların etrafındaki ortam sesleri, ses efektleri ve müzikle birlikte oluşturun. Kliplerden 6'ya kadar ses klonlayın, hazır bir ses kullanın veya bir karakter görselinin sesi seçmesine izin verin. Her çalıştırmada 6 dakikaya kadar ses.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Konuşulacak veya söylenecek tam sözcükleri tırnak içinde yazın; model seslendirilecek sözcükler içermeyen istemleri reddeder, bu nedenle yalnızca ses efektleri veya müzik içeren istemler başarısız olur. Konuşmacı seslerini, duyguyu ve sesleri tırnak işaretlerinin dışında tanımlayın ve ses kliplerine soket sırasına göre `@Audio1`, `@Audio2`, ... olarak başvurun. Belirli bir uzunluk için `[0.0s:5.0s]` gibi zaman damgaları kullanın veya geri kalanı neyin dolduracağını söyleyin; aksi halde model anlamsız sesler üretebilir. 6 dakikaya kadar. | STRING | Evet | 1 ile 6 dakika arası |
| `reference_mode` | Sesin nasıl koşullandırılacağı: `"text only"` istemdeki her şeyi açıklar, `"voice clips"` 6 klibe kadar klonlar, `"preset voice"` yerleşik bir ses kullanır ve `"character image"` modelin bir görsele uyan bir ses seçmesini sağlar. | DYNAMIC_COMBO | Evet | `"text only"`<br>`"voice clips"`<br>`"preset voice"`<br>`"character image"` |
| `speech_rate` | Tamamlanan konuşmayı hızlandırır (pozitif) veya yavaşlatır (negatif). (varsayılan: 0) | INT | Evet | -50 ile 100 arası |
| `pitch_rate` | Yarım ton cinsinden perde kaydırması. (varsayılan: 0) | INT | Evet | -12 ile 12 arası |
| `seed` | `seed`, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar `seed` değerinden bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

### "voice clips" Girdileri

Bu girdiler, `reference_mode` `"voice clips"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `voices` | İstemde soket sırasına göre `@Audio1`, `@Audio2`, ... olarak başvurulan, klonlanacak sesler. Her klipin ilk 30 saniyesi kullanılır. | AUTOGROW | Evet | 1 ile 6 klip arası |

### "preset voice" Girdileri

Bu girdiler, `reference_mode` `"preset voice"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `preset_voice` | İstemi okuyan yerleşik ses. İstem tamamen bu sesle seslendirilir ve `@AudioN` etiketleri referans olarak kullanılmaz. | COMBO | Evet | Yerleşik hazır sesler (varsayılan olarak ilk seçenek seçili) |

### "character image" Girdileri

Bu girdiler, `reference_mode` `"character image"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `image` | Bir karakter görseli; model ona uyan bir ses seçer. | IMAGE | Evet | - |

**Kısıtlamalar:**

* İstem, konuşulacak sözcükleri içermelidir. Yalnızca ses efektleri veya müzik içeren bir istem model tarafından reddedilir.
* `"voice clips"` modunda klipler soket sırasına göre atanır ve istemde `@Audio1`, `@Audio2`, ... olarak başvurulur. Her klipin yalnızca ilk 30 saniyesi kullanılır ve en fazla 6 klip bağlanabilir.
* `"character image"` modunda tam olarak bir görsel bağlayın; bu, ses kliplerinin ve hazır seslerin yerini alır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `AUDIO` | Oluşturulan ses: konuşma, diyalog veya ortam sesleri, efektler ve müzikle birlikte bir şarkı. | AUDIO |
| `subtitles` | Konuşulan içerik için SRT biçiminde altyazılar. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15/tr.md)

---
**Source fingerprint (SHA-256):** `3cbe87fb660a04bb9054daecda03793b8379762c82fa434cdaf8bc286d80aaca`
