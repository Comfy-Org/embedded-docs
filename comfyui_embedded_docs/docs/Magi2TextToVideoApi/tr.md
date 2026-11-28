# MAGI-2 Metinden Videoya

MAGI-2 modeliyle bir metin isteminden video oluşturur. Düğüm, istemi ve seçilen ayarları MAGI API'sine gönderir ve `generate_audio` açıkken yerleşik ses içeren 4 ile 30 saniye arasında 1080p bir video döndürür. Seed değiştirilmediğinde bile sonuç çalıştırmalar arasında değişiklik gösterir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Oluşturulacak videonun metin açıklaması. En az bir boşluk olmayan karakter içermelidir. Varsayılan: boş. | STRING | Evet | Çok satırlı metin, 15,000 karaktere kadar |
| `duration` | Çıktı videosunun saniye cinsinden uzunluğu. Varsayılan: 5. | INT | Evet | 4 ile 30 saniye arası (adım: 1) |
| `aspect_ratio` | Çıktı videosunun en-boy oranı. Varsayılan: 16:9. | COMBO | Evet | "16:9"<br>"9:16"<br>"1:1"<br>"4:3"<br>"3:4"<br>"21:9" |
| `resolution` | Çıktı videosunun çözünürlüğü. | COMBO | Evet | "1080p" |
| `generate_audio` | Çıktı videosunun yerleşik bir ses parçası içerip içermediği. Varsayılan: true. | BOOLEAN | Evet | true<br>false |
| `seed` | Oluşturma için kullanılan seed. Seed değiştirildiğinde düğüm yeniden çalıştırılır; MAGI-2 sonuçları aynı seed ile bile değişiklik gösterir. Varsayılan: 42. | INT | Evet | 0 ile 4294967295 arası |

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `video` | Oluşturulan video dosyası. `generate_audio` etkinleştirildiğinde bir ses parçası içerir. | VIDEO |

**Kısıtlamalar:**

- İstem zorunludur; boş veya yalnızca boşluk karakterlerinden oluşan istem reddedilir.
- `duration` yalnızca tam saniye değerlerini kabul eder, 4 ile 30 arasında.

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Magi2TextToVideoApi/tr.md)

---
**Source fingerprint (SHA-256):** `02ac46f508842236ee20904b31cd9fdf665fac9a14eb2bc0a7245170f5f71157`
