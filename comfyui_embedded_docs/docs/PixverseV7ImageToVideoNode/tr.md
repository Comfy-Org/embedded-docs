# PixVerse V7 Image to Video

PixVerse V7 ile bir görseli isteğe bağlı olarak yerel sesle birlikte en fazla 60 saniyelik bir videoya dönüştürür. Çıktı, giriş görselinin en boy oranını korur. Kalite, süre ve ses ayarlarını seçin; düğüm PixVerse'in bitirmesini bekler ve tamamlanan videoyu döndürür.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `image` | Canlandırılacak görsel. En boy oranı çıktıda korunur. | IMAGE | Evet | - |
| `model` | Model ve oluşturma ayarları. | DYNAMIC_COMBO | Evet | `"PixVerse V7"` |

### PixVerse V7 Girdileri

Bu girdiler `model` değeri `"PixVerse V7"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Görsele eklenecek hareketi açıklayan isteğe bağlı istem. Varsayılan: boş dize. | STRING | Evet | 0 ile 20000 karakter arası |
| `quality` | Çıktı çözünürlüğü. Tam kare boyutu en boy oranına bağlıdır; ör. 480p, 16:9'da 854x480 ve 1:1'de 640x640'tır. Varsayılan: `"720p"`. | COMBO | Evet | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"2k"` |
| `duration_seconds` | Oluşturulan videonun saniye cinsinden uzunluğu. Varsayılan: 5. | INT | Evet | 3 ile 60 arası |
| `generate_audio` | Videoyla birlikte yerel bir ses parçası oluşturur. Varsayılan: True. | BOOLEAN | Evet | True<br>False |
| `seed` | Tohum, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar tohumdan bağımsız olarak deterministik değildir. Varsayılan: 42. | INT | Evet | 0 ile 2147483647 arası |

**Kısıtlamalar ve davranış:**

* Giriş görselinin en boy oranı 1:4 ile 4:1 arasında olmalıdır.
* `prompt` 20000 karakterle sınırlıdır ve boş bırakılabilir.
* Düğüm, PixVerse videoyu oluşturmayı bitirene kadar bekler ve ardından videoyu indirir. PixVerse zaten maksimum eşzamanlı oluşturma sayısında çalışıyorsa, sağlayıcı hesabının kredisi bittiyse veya içerik denetimi isteği reddederse istek bir hatayla başarısız olur.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `VIDEO` | Oluşturulan video. `generate_audio` etkinleştirildiğinde yerel bir ses parçası içerir. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/PixverseV7ImageToVideoNode/tr.md)

---
**Source fingerprint (SHA-256):** `52ee7152bf644af717a892a6264740ec4737b8ae06f31b8832b6f63cdb1a166f`
