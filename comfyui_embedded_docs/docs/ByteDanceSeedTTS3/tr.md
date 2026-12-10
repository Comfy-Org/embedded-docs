# ByteDance Seed TTS 3.0

ByteDance Seed TTS 3.0 düğümü, ByteDance Seed TTS 3.0 hizmetiyle metni konuşmaya dönüştürür. 119 dil ve lehçe konuşabilen 538 ses sunar ve oluşturulan konuşmayı SRT altyazılarıyla birlikte döndürür. Köşeli parantez içinde yazılan [laughs] veya [whispering] gibi yönlendirme etiketleri, kendilerinden sonra gelen sözcüklerin nasıl sunulacağını değiştirir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `metin` | Konuşulacak metin, 10.000 karaktere kadar. Köşeli parantez içindeki `[excited]`, `[whispering]`, `[laughs]` veya `[sighs]` gibi yönlendirme etiketleri, göründükleri yerden itibaren sunumu değiştirir ve hiçbir zaman sesli okunmaz. (varsayılan: "[happy] Welcome to ComfyUI! [laughs] Let's make something amazing together today.") | STRING | Evet | 10.000 karaktere kadar |
| `ses` | Metni okuyan ses. Her ses her dili konuşabilir. (varsayılan: "Ryan (Male, English, American)") | COMBO | Evet | 538 yerleşik ses |
| `dil` | Konuşmanın aksanını veya lehçesini ayarlar; metni çevirmez. "auto", dili metinden algılar. (varsayılan: "auto") | COMBO | Evet | "auto"<br>119 dil ve lehçe |
| `hız` | Konuşma hızı çarpanı. (varsayılan: 1.0) | FLOAT | Evet | 0.5 ile 2.0 arası (adım: 0.05) |
| `ses seviyesi` | Çıktı ses düzeyi çarpanı. (varsayılan: 1.0) | FLOAT | Evet | 0.5 ile 2.0 arası (adım: 0.05) |
| `perde` | Yarım ton cinsinden perde kayması. (varsayılan: 0) | INT | Evet | -12 ile 12 arası |
| `markdown_filter` | Sesli okunmaması için # ve ** gibi Markdown sözdizimini kaldırır. (varsayılan: true) | BOOLEAN | Evet | True<br>False |
| `seed` | Seed, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

**Not:** Metin, etiketler dışında konuşulacak bir şey içermelidir. Yalnızca etiketlerden oluşan metin hatayla başarısız olur ve 10.000 karakterden uzun metin, istek gönderilmeden önce reddedilir. Konuşma 24 kHz MP3 ses olarak döndürülür. Altyazılar, cümle başına bir altyazı girişi içeren SRT kullanır; hizmetin altyazı sağlamadığı dillerde boş olurlar ve döndürülen zamanlamalar sesin bitiminden beş saniyeden fazla önce biterse altyazılar atılır; aralık daha kısaysa yalnızca zamanlaması olan kısmı kapsayan bir SRT kalır. Hizmet metnin sonundan önce durursa düğüm, metni daha kısa parçalara ayırmanızı isteyen bir hata verir. Görüntülenen fiyat, `text` içindeki karakter sayısına göre hesaplanır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `audio` | Oluşturulan konuşma. | AUDIO |
| `subtitles` | Cümle başına bir altyazı girişi içeren SRT altyazıları veya altyazı mevcut olmadığında boş bir dize. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedTTS3/tr.md)

---
**Source fingerprint (SHA-256):** `3b06d701ffcf0f93ef329773c57713a7e5827e687fa88861549314e492db8ecf`
