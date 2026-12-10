# ByteDance Seed TTS 3.0

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `metin` | Seslendirilecek metin, en fazla 10.000 karakter. `[excited]`, `[whispering]`, `[laughs]` veya `[sighs]` gibi köşeli parantez içindeki yönlendirme etiketleri, bulundukları yerden itibaren seslendirmeyi değiştirir ve asla yüksek sesle okunmaz. (varsayılan: "[happy] Welcome to ComfyUI! [laughs] Let's make something amazing together today.") | STRING | Evet | En fazla 10.000 karakter |
| `ses` | Metni okuyan ses. Her ses, her dili konuşabilir. (varsayılan: "Ryan (Male, English, American)") | COMBO | Evet | 538 yerleşik ses |
| `dil` | Konuşmanın aksanını veya lehçesini ayarlar; metni çevirmez. "auto", dili metinden algılar. (varsayılan: "auto") | COMBO | Evet | "auto"<br>119 dil ve lehçe |
| `hız` | Konuşma hızı çarpanı. (varsayılan: 1.0) | FLOAT | Evet | 0.5 ile 2.0 arası (adım: 0.05) |
| `ses seviyesi` | Çıktı ses düzeyi çarpanı. (varsayılan: 1.0) | FLOAT | Evet | 0.5 ile 2.0 arası (adım: 0.05) |
| `perde` | Yarım ton cinsinden perde kayması. (varsayılan: 0) | INT | Evet | -12 ile 12 arası |
| `markdown_filter` | # ve ** gibi Markdown sözdizimini kaldırarak bunların sesli okunmasını önler. (varsayılan: true) | BOOLEAN | Evet | True<br>False |
| `seed` | Seed, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

**Not:** Metin, etiketler dışında seslendirilecek bir içerik barındırmalıdır. Yalnızca etiketlerden oluşan metin hata verir ve 10.000 karakterden uzun metinler istek gönderilmeden önce reddedilir. Konuşma, 24 kHz MP3 ses olarak döndürülür. Altyazılar, cümle başına bir altyazı kaydı içeren SRT biçimini kullanır; hizmetin altyazı sağlamadığı dillerde ve hizmet uzun bir metnin yalnızca bir kısmı için zamanlamalar döndürdüğünde boş olurlar. Hizmet metnin sonundan önce durursa düğüm, metni daha kısa parçalara bölmenizi isteyen bir hata verir. Görüntülenen fiyat, `text` içindeki karakter sayısına göre hesaplanır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `audio` | Oluşturulan konuşma. | AUDIO |
| `subtitles` | Cümle başına bir altyazı kaydı içeren SRT altyazıları veya altyazı mevcut olmadığında boş bir dize. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedTTS3/tr.md)

---
**Source fingerprint (SHA-256):** `3b06d701ffcf0f93ef329773c57713a7e5827e687fa88861549314e492db8ecf`
