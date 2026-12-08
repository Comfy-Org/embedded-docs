# ByteDance Seed Audio 1.5 Video Translation

ByteDance Seed Audio 1.5 ile bir videodaki konuşmayı, konuşmacıların seslerini, arka plan müziğini ve ses efektlerini koruyarak başka bir dile çevirin. Düğüm; dublajlı videoyu, yeni ses parçasını ve hedef ile özgün dillerdeki altyazıları döndürür.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `video` | Dublaj yapılacak video, 4 saniye ile 6 dakika arasında ve duyulabilir konuşma içeriyor olmalıdır. 1920x1080'den büyük videolar küçültülür ve çıktı videosu bu boyutu korur. | VIDEO | Evet | 4 saniye ile 6 dakika arası |
| `target_language` | Konuşmanın dublajlanacağı dil. (varsayılan: `"English"`) | COMBO | Evet | 30 dil |
| `translation` | Çevirinin nasıl üretileceği: makine çevirisi için `"auto"`, sabit çevirileri zorunlu kılmak için `"glossary"` veya satırları kendiniz sağlamak için `"custom subtitles"`. | DYNAMIC_COMBO | Evet | `"auto"`<br>`"glossary"`<br>`"custom subtitles"` |
| `dialogue_enhancement` | Dublajlı sesi arka plan müziğinin üzerine çıkarır. (varsayılan: `"off"`) | COMBO | Evet | `"off"`<br>`"low"`<br>`"medium"`<br>`"high"` |
| `seed` | Tohum, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar tohumdan bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

### "glossary" Girdileri

Bu girdiler, `translation` değeri `"glossary"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `glossary` | Her satırda `source = target` biçiminde olan sabit çeviriler, en fazla 20 satır. (varsayılan: `ComfyUI = ComfyUI`) | STRING | Evet | 20 satıra kadar |

### "custom subtitles" Girdileri

Bu girdiler, `translation` değeri `"custom subtitles"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `subtitles` | Makine çevirisi yerine kelimesi kelimesine seslendirilen, hedef dildeki SRT altyazıları. Her altyazı bölümü en fazla 15 saniye uzunluğunda olabilir. | STRING | Evet | SRT altyazıları, 15 saniyeye kadar altyazı bölümleri |

**Kısıtlamalar:**

* Video 4 saniye ile 6 dakika arasında uzunlukta olmalı, duyulabilir konuşma içermeli ve pratikte 1920x1080 veya daha küçük olmalıdır: daha büyük videolar yüklemeden önce küçültülür ve sonuç bu daha küçük boyutu korur.
* Her sözlük satırı `source = target` biçiminde olmalıdır; kaynağı veya hedefi olmayan satırlar hata verir ve 20'den fazla satır reddedilir.
* Özel altyazılar boş olmayan SRT metni olmalıdır ve her altyazı bölümü en fazla 15 saniye uzunluğunda olabilir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `VIDEO` | Konuşmacıların sesleri çevrilmiş ve dudaklar senkronize tutulmuş şekilde dublajlı video. | VIDEO |
| `AUDIO` | Arka plan müziği ve efektler dahil olmak üzere tek başına yeni ses parçası. | AUDIO |
| `subtitles` | Dublajın hedef dildeki altyazıları. | STRING |
| `source_subtitles` | Özgün konuşmanın altyazıları. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15VideoTranslation/tr.md)

---
**Source fingerprint (SHA-256):** `81084363fcb31e3509d5071a409901df974cc07ea21457b827dc6fd1c32b9322`
