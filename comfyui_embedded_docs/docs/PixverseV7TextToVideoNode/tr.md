# PixVerse V7 Text to Video

PixVerse V7 ile bir metin isteminden isteğe bağlı olarak yerleşik ses de dahil olmak üzere 60 saniyeye kadar video oluşturur. İstem ile birlikte seçtiğiniz en boy oranını, kaliteyi, süreyi ve ses ayarlarını gönderin; düğüm PixVerse'in tamamlamasını bekler ve tamamlanan videoyu döndürür.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model` | Model ve oluşturma ayarları. | DYNAMIC_COMBO | Evet | `"PixVerse V7"` |

### PixVerse V7 Girdileri

Bu girdiler `model` `"PixVerse V7"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video oluşturma istemi. [0s-3s] gibi zaman damgaları eylemleri ve kesmeleri zaman çizelgesine yerleştirir. Varsayılan: boş dize. | STRING | Evet | 1 ile 20000 karakter arası |
| `aspect_ratio` | Çıktı en boy oranı. | COMBO | Evet | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"2:3"`<br>`"3:2"`<br>`"21:9"` |
| `quality` | Çıktı çözünürlüğü. Tam kare boyutu en boy oranına bağlıdır; ör. 480p, 16:9'da 854x480 ve 1:1'de 640x640'tır. Varsayılan: `"720p"`. | COMBO | Evet | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"2k"` |
| `duration_seconds` | Oluşturulan videonun saniye cinsinden uzunluğu. Varsayılan: 5. | INT | Evet | 3 ile 60 arası |
| `generate_audio` | Videoyla birlikte yerleşik bir ses parçası oluşturur. Varsayılan: True. | BOOLEAN | Evet | True<br>False |
| `seed` | Seed, düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. Varsayılan: 42. | INT | Evet | 0 ile 2147483647 arası |

**Kısıtlamalar ve davranış:**

* `prompt`, çevredeki boşluklar kaldırıldıktan sonra boş olmamalıdır ve 20000 karakterle sınırlıdır.
* Düğüm, PixVerse'in videoyu oluşturmasını tamamlamasını bekler ve ardından videoyu indirir. PixVerse zaten maksimum eşzamanlı oluşturma sayısını çalıştırıyorsa, sağlayıcı hesabının kredisi bittiyse veya içerik moderasyonu istemi reddederse istek bir hatayla başarısız olur.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `VIDEO` | Oluşturulan video. `generate_audio` etkinleştirildiğinde yerleşik bir ses parçası içerir. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/PixverseV7TextToVideoNode/tr.md)

---
**Source fingerprint (SHA-256):** `a2296cae9911ac83f454e91bd3f157e13ea7dc605cf247b4ea8cf26242af2e88`
