# Google Gemini Text to Speech

Google Gemini Metinden Sese, yazılı metni Google'ın Gemini 3.8 TTS modelleriyle sesli hale getirir. Metin kelimesi kelimesine, 5.000 karaktere kadar seslendirilir ve `<laugh>`, `<sigh>` veya `<short pause>` gibi satır içi etiketler ses olarak icra edilir. Seslendirme `style` ile ayrıca ayarlanır ve ses, sesleri yerel aksana göre listeleyen bir dil grubundan seçilir. Düğüm tek bir ses dosyası döndürür.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model` | Gemini metinden sese modeli. Flash-Lite daha hızlı ve daha ucuzdur, ancak uzun Çince veya Japonca metinlerin sonunu atlayabilir ve uzun sayı listelerini yanlış okuyabilir. (varsayılan: `"gemini-3.8-flash-tts"`) | COMBO | Evet | `"gemini-3.8-flash-tts"`<br>`"gemini-3.8-flash-lite-tts"` |
| `text` | Seslendirilecek metin, kelimesi kelimesine okunur. `<laugh>`, `<sigh>` veya `<short pause>` gibi etiketler ses olarak icra edilir, ancak "neşeyle" gibi bir yönlendirme yüksek sesle okunur, bu nedenle yönlendirmeleri bunun yerine `style` içine koyun. (varsayılan: "Welcome to ComfyUI. Today we will build a simple workflow together, one node at a time.") | STRING | Evet | 1 ile 5000 karakter arası |
| `language` | Sesleri yerel aksana göre gruplar. Bir grup seçmek, o dilde kaydedilmiş seslerle bir `voice` seçici gösterir. (varsayılan: `"English (US)"`) | DYNAMIC_COMBO | Evet | `"English (US)"`<br>`"Amharic"`<br>`"Arabic (Egypt)"`<br>`"Arabic (Modern Standard)"`<br>`"Bengali"`<br>`"Chinese (Cantonese)"`<br>`"Chinese (Mandarin)"`<br>`"Czech"`<br>`"Dutch"`<br>`"English (Australia)"`<br>`"English (Canada)"`<br>`"English (India)"`<br>`"English (Ireland)"`<br>`"English (Kenya)"`<br>`"English (New Zealand)"`<br>`"English (Philippines)"`<br>`"English (South Africa)"`<br>`"English (UK)"`<br>`"Filipino"`<br>`"French (Canada)"`<br>`"French (France)"`<br>`"German (Germany)"`<br>`"German (Switzerland)"`<br>`"Greek"`<br>`"Gujarati"`<br>`"Hindi"`<br>`"Indonesian"`<br>`"Italian"`<br>`"Japanese"`<br>`"Javanese"`<br>`"Kannada"`<br>`"Korean"`<br>`"Malay"`<br>`"Malayalam"`<br>`"Marathi"`<br>`"Nepali"`<br>`"Persian"`<br>`"Polish"`<br>`"Portuguese (Brazil)"`<br>`"Portuguese (Portugal)"`<br>`"Punjabi"`<br>`"Romanian"`<br>`"Russian"`<br>`"Spanish (Latin America)"`<br>`"Spanish (Spain)"`<br>`"Swahili"`<br>`"Tamil"`<br>`"Telugu"`<br>`"Thai"`<br>`"Turkish"`<br>`"Ukrainian"`<br>`"Urdu"`<br>`"Vietnamese"` |
| `style` | Satırın nasıl seslendirileceği, örneğin "sıcak ve sakin" veya "fısıldayarak". Sesin doğal seslendirmesi için boş bırakın. (varsayılan: boş) | STRING | Hayır | Herhangi bir metin |
| `seed` | Seed, düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar seed'den bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

### Ses Girdileri

Yukarıda bir dil grubu seçmek bir seçici açar:

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `voice` | Satır için kullanılan ses, cinsiyeti ve tek kelimelik tonuyla listelenir, örneğin `Kore (female, firm)`. Herhangi bir ses diğer dilleri okuyabilir, bu nedenle Çince konuşan bir English (US) sesi aksanını korur. (English (US) için varsayılan: `"Kore (female, firm)"`) | COMBO | Evet | Seçili gruptaki her ses |

**Not:** Her dil grubu kendi seslerini listeler, Amharca için 2'den English (US) için 300'ün üzerine kadar; seçici seçtiğiniz grubu gösterir ve tam set 2.150 sestir. `text` girdisi boş olmamalıdır ve 5.000 karakterden uzun metinler reddedilir.

**Not:** `text` içindeki etiketler ses olarak icra edilir, ancak diğer her şey seslendirilir, yönlendirme gibi görünen kelimeler dahil. Stil kelimeleri `style` içinde yer alır, bu da modele seslendirme talimatı olarak iletilir ve gönderilmeden önce çıkarılır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `audio` | Oluşturulan konuşma bir ses dosyası olarak. | AUDIO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiTextToSpeech/tr.md)

---
**Source fingerprint (SHA-256):** `dd7c6ec2bfa27622843165e13a7ad9dbdabdc26e7dec554fc3b69c93852dc6a5`
