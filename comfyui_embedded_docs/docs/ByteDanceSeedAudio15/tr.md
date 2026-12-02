# ByteDance Seed Audio 1.5

ByteDance Seed Audio 1.5 ile tek bir istemden konuşma, çok konuşmacılı diyalog ve şarkı sözleriyle şarkılar; bunları çevreleyen ortam sesleri, ses efektleri ve müzikle birlikte üretin. Kliplerden 6 sese kadar klonlayın, hazır bir ses kullanın veya bir karakter görselinin sesi seçmesine izin verin. Her çalıştırmada 6 dakikaya kadar ses.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Konuşulacak veya şarkı olarak söylenecek tam sözcükleri tırnak içinde yazın; model, konuşulan sözcükler içermeyen istemleri reddeder, bu nedenle yalnızca ses efektleri veya müzik içeren istemler başarısız olur. Ses karakterlerini, duyguyu ve sesleri tırnakların dışında açıklayın ve ses kliplerine yuva sırasına göre `@Audio1`, `@Audio2`, ... olarak başvurun. Belirli bir uzunluk için `[0.0s:5.0s]` gibi zaman damgaları kullanın veya geri kalanı neyin dolduracağını belirtin; aksi halde model anlamsız sesler üretebilir. 6 dakikaya kadar. | STRING | Evet | 6 dakikaya kadar ses |
| `reference_mode` | Sesin nasıl koşullandırılacağı: `"text only"` istemdeki her şeyi açıklar, `"voice clips"` 6 klibe kadar klonlar, `"preset voice"` yerleşik bir ses kullanır ve `"character image"` modelin bir görsele uyan bir ses seçmesini sağlar. | DYNAMIC_COMBO | Evet | `"text only"`<br>`"voice clips"`<br>`"preset voice"`<br>`"character image"` |
| `speech_rate` | Tamamlanan konuşmayı hızlandırır (pozitif) veya yavaşlatır (negatif). (varsayılan: 0) | INT | Evet | -50 ile 100 arası |
| `pitch_rate` | Yarım ton cinsinden perde kayması. (varsayılan: 0) | INT | Evet | -12 ile 12 arası |
| `seed` | Seed, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

### "voice clips" Girdileri

Bu girdiler, `reference_mode` değeri `"voice clips"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `voices` | İstemde yuva sırasına göre `@Audio1`, `@Audio2`, ... olarak başvurulan, klonlanacak sesler. Her klibin yalnızca ilk kanalı ve ilk 30 saniyesi kullanılır; 2 saniyeden kısa bir klip 2 saniyeye tamamlanır. | AUTOGROW | Evet | 1 ile 6 klip arası |

### "preset voice" Girdileri

Bu girdiler, `reference_mode` değeri `"preset voice"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `preset_voice` | İstemdeki tırnak içindeki satırları okuyan yerleşik ses. Bu modda `@AudioN` etiketleri referans olarak kullanılmaz. | COMBO | Evet | Yerleşik hazır sesler (varsayılan olarak ilk seçenek seçili) |

### "character image" Girdileri

Bu girdiler, `reference_mode` değeri `"character image"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `image` | Bir karakter görseli; model ona uyan bir ses seçer. | IMAGE | Evet | - |

**Kısıtlamalar:**

* İstem, konuşulacak sözcükleri içermelidir. Yalnızca ses efektleri veya müzik içeren bir istem model tarafından reddedilir.
* `"voice clips"` modunda klipler yuva sırasına göre atanır ve istemde `@Audio1`, `@Audio2`, ... olarak başvurulur. Her klibin yalnızca ilk 30 saniyesi kullanılır ve 6 klibe kadar bağlanabilir.
* `"character image"` modunda tam olarak bir görsel bağlayın; bu, ses kliplerinin ve hazır seslerin yerini alır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `AUDIO` | Üretilen ses: konuşma, diyalog veya ortam sesleri, efektler ve müzikle birlikte bir şarkı. | AUDIO |
| `subtitles` | Konuşulan içeriğin SRT biçimindeki altyazıları. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15/tr.md)

---
**Source fingerprint (SHA-256):** `3cbe87fb660a04bb9054daecda03793b8379762c82fa434cdaf8bc286d80aaca`
