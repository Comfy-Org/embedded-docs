# Google Gemini Text to Dialog

Google Gemini Text to Dialog, iki kişilik bir senaryoyu Google'ın Gemini 3.8 TTS modelleriyle tek bir diyalog parçasına dönüştürür. Her `text` satırı bir turdur ve `Name: text` biçiminde yazılır; konuşmacı adları aşağıda ayarlanır. Adın ardından parantez içinde belirtilen stil, o konuşmacının stilini yalnızca bir satır için geçersiz kılar. İki konuşmacının her biri, sesleri ana aksana göre listeleyen bir dil grubundan seçilen kendi sesini alır. Düğüm, tüm konuşmayı içeren tek bir ses dosyası döndürür.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|---------|--------|
| `model` | Gemini metinden konuşmaya modeli. Flash-Lite daha hızlı ve daha ucuzdur, ancak uzun Çince veya Japonca metinlerin sonunu atlayabilir ve uzun sayı listelerini yanlış okuyabilir. (varsayılan: `"gemini-3.8-flash-tts"`) | COMBO | Evet | `"gemini-3.8-flash-tts"`<br>`"gemini-3.8-flash-lite-tts"` |
| `text` | Senaryo; her tur için bir satır olacak şekilde `Name: text` biçiminde ve aşağıdaki iki konuşmacı adı kullanılarak yazılır. `Mara (whispering): text` örneğinde olduğu gibi adın ardından parantez içinde belirtilen stil yalnızca o satıra uygulanır; ad içermeyen bir satır önceki turu sürdürür. (varsayılan: Speaker 1 ve Speaker 2 içeren iki satırlık örnek) | STRING | Evet | 1 ile 5000 karakter arası |
| `speaker_1_name` | `text` içinde ilk konuşmacıyı belirten ad. Boş olmamalı ve `:`, `(` veya `)` içermemelidir. (varsayılan: `"Speaker 1"`) | STRING | Evet | 1 ile 5000 karakter uzunluğunda, `:`, `(` veya `)` içermeyen herhangi bir metin |
| `speaker_1_language` | İlk konuşmacının seslerini ana aksana göre gruplar; bir grup seçildiğinde bir `voice` seçicisi görünür. (varsayılan: `"English (US)"`) | DYNAMIC_COMBO | Evet | 53 aksan grubu, örn. `"English (US)"`, `"Chinese (Mandarin)"`, `"Spanish (Spain)"` |
| `speaker_1_style` | Satır kendi stilini belirtmediği sürece ilk konuşmacının her satırına uygulanan stil. Sesin doğal sunumu için boş bırakın. (varsayılan: boş) | STRING | Hayır | Herhangi bir metin |
| `speaker_2_name` | `text` içinde ikinci konuşmacıyı belirten ad. `speaker_1_name` değerinden farklı olmalı, boş olmamalı ve `:`, `(` veya `)` içermemelidir. (varsayılan: `"Speaker 2"`) | STRING | Evet | 1 ile 5000 karakter uzunluğunda, `:`, `(` veya `)` içermeyen herhangi bir metin |
| `speaker_2_language` | İkinci konuşmacının seslerini ana aksana göre gruplar; bir grup seçildiğinde bir `voice` seçicisi görünür. (varsayılan: `"English (US)"`) | DYNAMIC_COMBO | Evet | 53 aksan grubu, örn. `"English (US)"`, `"Chinese (Mandarin)"`, `"Spanish (Spain)"` |
| `speaker_2_style` | Satır kendi stilini belirtmediği sürece ikinci konuşmacının her satırına uygulanan stil. Sesin doğal sunumu için boş bırakın. (varsayılan: boş) | STRING | Hayır | Herhangi bir metin |
| `seed` | Tohum, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar tohumdan bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

### Ses Girdileri

Her konuşmacının dil grubu bir seçici açar:

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|---------|--------|
| `voice` | O konuşmacı için kullanılan ses; cinsiyeti ve tek sözcüklü bir tonuyla listelenir, örneğin `Charon (male, informative)`. Herhangi bir ses diğer dilleri okuyabilir, bu nedenle grup yalnızca sesin kaydedildiği aksanı belirler. (varsayılan: konuşmacı 1 için `"Kore (female, firm)"`, konuşmacı 2 için `"Charon (male, informative)"`) | COMBO | Evet | Seçilen gruptaki her ses |

**Not:** Boş olmayan her satır, iki konuşmacı adından biriyle başlamalı veya önceki turu sürdürmek için hiç ad içermemelidir; adsız başlayan bir senaryo reddedilir. Metin, bir addan sonra en az bir satır içermelidir; 5.000 karakterden uzun metin reddedilir ve iki ad büyük/küçük harf duyarsız olarak farklı olmalıdır.

**Not:** `Mara (dry): text` gibi satır başına tanımlanan bir stil, yalnızca o satır için o konuşmacının `style` girdisine üstün gelir; parantez içinde stil belirtilmeyen satırlar konuşmacının `style` değerini kullanır. Ses ve stil tura değil konuşmacıya aittir, bu nedenle her iki konuşmacı da tüm senaryo boyunca sesini korur.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-----------|----------|-----------|
| `audio` | Oluşturulan diyalog, tek bir ses dosyası olarak. | AUDIO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiTextToDialog/tr.md)

---
**Source fingerprint (SHA-256):** `172df277fd1b994cc1d5c20a0250b772136622d6c82967cc7ce0467b0c59a0fa`
