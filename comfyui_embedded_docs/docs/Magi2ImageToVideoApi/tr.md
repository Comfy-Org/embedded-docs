# MAGI-2 Görüntüden Videoya

MAGI-2 modeliyle bir ilk kareyi canlandırır veya bir ilk kareden son kareye hareket oluşturur. Düğüm kareleri yükler, istemi ve ayarları MAGI API'sine gönderir ve `generate_audio` açıkken yerel ses içeren 4 ila 30 saniyelik 1080p bir video döndürür. `seed` değişmese bile sonuç çalıştırmalar arasında değişir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `first_frame` | Videonun ilk karesi olarak kullanılan görüntü. | IMAGE | Evet | - |
| `prompt` | Videonun hareketinin ve içeriğinin metin açıklaması. En az bir boşluk olmayan karakter içermelidir. Varsayılan: boş. | STRING | Evet | Çok satırlı metin, en fazla 15.000 karakter |
| `duration` | Çıktı videosunun saniye cinsinden uzunluğu. Varsayılan: 5. | INT | Evet | 4 ile 30 saniye arası (adım 1) |
| `aspect_ratio` | Çıktı videosunun en-boy oranı. "auto" ile ilk kareye en yakın oran kullanılır ve MAGI-2 kareleri bu orana esnetir. Varsayılan: auto. | COMBO | Evet | "auto"<br>"16:9"<br>"9:16"<br>"1:1"<br>"4:3"<br>"3:4"<br>"21:9" |
| `resolution` | Çıktı videosunun çözünürlüğü. | COMBO | Evet | "1080p" |
| `generate_audio` | Çıktı videosunun yerel ses parçası içerip içermediği. Varsayılan: true. | BOOLEAN | Evet | true<br>false |
| `seed` | Üretim için kullanılan tohum. `seed` değiştirildiğinde düğüm yeniden çalıştırılır; MAGI-2 sonuçları aynı `seed` ile bile değişir. Varsayılan: 42. | INT | Evet | 0 ile 4294967295 arası |
| `last_frame` | Videonun son karesi olarak kullanılan görüntü. Yalnızca ilk kareden üretmek için bağlantısız bırakın. | IMAGE | Hayır | - |

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `video` | Oluşturulan video dosyası. `generate_audio` etkinleştirildiğinde bir ses parçası içerir. | VIDEO |

**Kısıtlamalar:**

- İstem zorunludur; boş veya yalnızca boşluk içeren bir istem reddedilir.
- `duration` yalnızca tam saniye değerlerini kabul eder, 4 ile 30 arası.
- `aspect_ratio` "auto" olarak ayarlandığında, kareler ilk kareye en yakın orana esnetilir.

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Magi2ImageToVideoApi/tr.md)

---
**Source fingerprint (SHA-256):** `249b7ddca0219f1ecb2fcab23d54926b0c2ba1b1e6b315b2c3043b3de8d23da6`
