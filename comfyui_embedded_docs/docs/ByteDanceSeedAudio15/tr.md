# ByteDance Seed Audio 1.5

ByteDance Seed Audio 1.5 ile tek bir istemden konuşma, çok konuşmacılı diyalog ve şarkı sözleriyle şarkılar oluşturun; bunlarla birlikte ortam sesi, ses efektleri ve müzik de üretin. Kliplerden en fazla 6 ses klonlayın, hazır bir ses kullanın veya bir karakter görüntüsünün sesi seçmesine izin verin. Her çalıştırmada en fazla 6 dakika ses.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Konuşulacak veya söylenecek tam sözcükleri tırnak içinde yazın; model, konuşulan sözcükler içermeyen istemleri reddeder, bu nedenle yalnızca ses efektleri veya müzik içeren istemler başarısız olur. Sesleri, duyguyu ve ses efektlerini tırnak işaretlerinin dışında açıklayın ve ses kliplerine yuva sırasına göre `@Audio1`, `@Audio2`, ... olarak başvurun. Belirli bir uzunluk için `[0.0s:5.0s]` gibi zaman damgaları kullanın veya geri kalanı neyin dolduracağını söyleyin; aksi takdirde model anlamsız sesler üretebilir. En fazla 6 dakika. | STRING | Evet | En fazla 6 dakika ses |
| `reference_mode` | Sesin nasıl koşullandırıldığı: `"text only"` istemdeki her şeyi açıklar, `"voice clips"` en fazla 6 klibi klonlar, `"preset voice"` yerleşik bir ses kullanır ve `"character image"` modelin bir görüntüye uyan bir ses seçmesini sağlar. | DYNAMIC_COMBO | Evet | `"text only"`<br>`"voice clips"`<br>`"preset voice"`<br>`"character image"` |
| `speech_rate` | Tamamlanmış konuşmayı hızlandırır (pozitif) veya yavaşlatır (negatif). (varsayılan: 0) | INT | Evet | -50 ile 100 arası |
| `pitch_rate` | Yarım ton cinsinden perde kaydırma. (varsayılan: 0) | INT | Evet | -12 ile 12 arası |
| `seed` | Seed, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar seed'den bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

### "voice clips" Girdileri

Bu girdiler, `reference_mode` `"voice clips"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `voices` | Klonlanacak sesler; istemde yuva sırasına göre `@Audio1`, `@Audio2`, ... olarak başvurulur. Her klipin ilk 30 saniyesi kullanılır. | AUTOGROW | Evet | 1 ile 6 klip arası |

### "preset voice" Girdileri

Bu girdiler, `reference_mode` `"preset voice"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `preset_voice` | İstemdeki tırnak içindeki satırları okuyan yerleşik ses. Bu modda `@AudioN` etiketleri referans olarak kullanılmaz. | COMBO | Evet | Yerleşik hazır sesler (varsayılan olarak ilk seçenek seçili) |

### "character image" Girdileri

Bu girdiler, `reference_mode` `"character image"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `image` | Bir karakter görüntüsü; model buna uyan bir ses seçer. | IMAGE | Evet | - |

**Kısıtlar:**

* İstem, konuşulacak sözcükleri içermelidir. Yalnızca ses efektleri veya müzik içeren bir istem model tarafından reddedilir.
* `"voice clips"` modunda klipler yuva sırasına göre atanır ve istemde `@Audio1`, `@Audio2`, ... olarak başvurulur. Her klipin yalnızca ilk 30 saniyesi kullanılır ve en fazla 6 klip bağlanabilir.
* `"character image"` modunda tam olarak bir görüntü bağlayın; bu, ses kliplerinin ve hazır seslerin yerini alır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `AUDIO` | Oluşturulan ses: konuşma, diyalog veya ortam sesi, efektler ve müziğiyle birlikte bir şarkı. | AUDIO |
| `subtitles` | Konuşulan içerik için SRT biçiminde altyazılar. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15/tr.md)

---
**Source fingerprint (SHA-256):** `3cbe87fb660a04bb9054daecda03793b8379762c82fa434cdaf8bc286d80aaca`
