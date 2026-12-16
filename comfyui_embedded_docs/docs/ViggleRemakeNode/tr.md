# Viggle Remake

Viggle Remake kullanarak bir videodaki kişileri görsellerdeki karakterlerle değiştirir; videonun hareketini, kamerasını, zamanlamasını ve sesini korur. Maliyet, yönlendirici videonun süresiyle ölçeklenir. Üç mod, modelin düzenlemeden önce ne kadar planlama yapacağını kontrol eder.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `video` | Yönlendirici video, en fazla 100 MB: normal ve planner için 5-16 sn, agent için 5-60 sn. Çıktı 24 fps'tir. | VIDEO | Evet | 5 ile 16 saniye arası (planner, normal)<br>5 ile 60 saniye arası (agent) |
| `kip` | planner, düzenlemeyi önce planlar, yaklaşık 736p. normal en ucuzudur: 480p, tek karakter ve sahneyi yeniden stilize edebilir. agent, bir yapay zeka ajanının tüm düzenlemeyi yürütmesine izin verir, yaklaşık 736p ve 60 sn'ye kadar videolar alır. | DYNAMIC_COMBO | Evet | `"planner"`<br>`"normal"`<br>`"agent"` |

### planner Girdileri

Bu girdiler `mode` değeri `"planner"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `characters` | En fazla 10 karakter, her biri bir görsel, bağlantı sırasına göre numaralandırılır. | AUTOGROW | Evet | 1 ile 10 görsel arası |
| `targets` | Sırayla her karakter için bir satır: hangi kişiyi değiştireceği, ör. 'kırmızılı dansçı'. Ana kişiyi karakter 1 ile değiştirmek için boş bırakın; diğer karakterler bu durumda kullanılmaz. Varsayılan: boş dize. | STRING | Evet | - |
| `seed` | Seed, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. Varsayılan: 42. | INT | Evet | 0 ile 2147483647 arası |

### normal Girdileri

Bu girdiler `mode` değeri `"normal"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `character` | Videodaki ana kişiyi değiştirir. | IMAGE | Evet | - |
| `seed` | Seed, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. Varsayılan: 42. | INT | Evet | 0 ile 2147483647 arası |

### agent Girdileri

Bu girdiler `mode` değeri `"agent"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `characters` | En fazla 10 karakter, her biri bir görsel, bağlantı sırasına göre numaralandırılır. | AUTOGROW | Evet | 1 ile 10 görsel arası |
| `instruction` | Düzenlemeyi sade sözcüklerle açıklayın, ör. 'beyazlı dansçıyı ilk karakterle değiştir'. Varsayılan: boş dize. | STRING | Evet | - |
| `seed` | Seed, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. Varsayılan: 42. | INT | Evet | 0 ile 2147483647 arası |

**Kısıtlamalar ve davranış:**

* Her karakter girdisi tam olarak bir görsel alır; toplu girdi hata verir. Her girdi için bir görsel seçin.
* Yönlendirici video en fazla 100 MB olmalı ve `planner` ile `normal` modlarında 5 ile 16 saniye arasında, `agent` modunda ise 5 ile 60 saniye arasında olmalıdır.
* `planner` modunda `targets`, bağlanan her karakter için bir satır gerektirir; karakter sayısından daha fazla satır hata verir. Boş `targets` ile karakter 1 ana kişiyi değiştirir.
* Çıktı 24 fps'tir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `VIDEO` | Düzenlenmiş video: kişilerin bağladığınız karakterlerle değiştirildiği yönlendirici video. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ViggleRemakeNode/tr.md)

---
**Source fingerprint (SHA-256):** `109b4d91000580f8b13211fd61b91e7b71ccd5483f085e92204dda4aace80c61`
