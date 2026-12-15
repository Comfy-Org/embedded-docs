# Kling 4.5 Text to Video

Kling 4.5 modeli ile metin isteminden sesli bir video oluşturur. 480p'de sonuç bir taslaktır: aynı videoyu 1080p'de render etmek için düğümün `draft_id` çıktısını Kling 4.5 Draft to Final düğümüne bağlayın.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model` | Model seçici. `"kling-4.5-preview"` 3 ile 45 saniye arasında 480p taslakları veya 1080p nihai sonuçları render eder. Bir model seçildiğinde girdileri aşağıda görünür. | DYNAMIC_COMBO | Evet | `"kling-4.5-preview"` |

### kling-4.5-preview Girdileri

Bu girdiler, `model` değeri `"kling-4.5-preview"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Oluşturulacak videonun metin açıklaması. En az bir karakter içermelidir. | STRING | Evet | Çok satırlı metin |
| `resolution` | Çıktı videosunun çözünürlüğü. 480p sonuç bir taslaktır: Kling 4.5 Draft to Final bunu 1080p'de aynı videoya dönüştürür. Varsayılan: `"480p"`. | COMBO | Evet | `"480p"`<br>`"1080p"` |
| `aspect_ratio` | Çıktı videosunun en-boy oranı. Varsayılan: `"16:9"`. | COMBO | Evet | `"16:9"`<br>`"9:16"`<br>`"1:1"`<br>`"21:9"`<br>`"4:3"`<br>`"3:4"` |
| `duration` | Oluşturulan videonun saniye cinsinden uzunluğu. Varsayılan: 5. | INT | Evet | 3 ile 45 arası |
| `seed` | Seed, düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. Varsayılan: 42. | INT | Evet | 0 ile 2147483647 arası |

**Kısıtlamalar ve davranış:**

* Yalnızca 480p sonuçlar taslaktır. `resolution` `"1080p"` olarak ayarlandığında, `draft_id` çıktısının bağlantısını kesin; bağlı bir `draft_id` hata verir.
* `draft_id` çıktısı görevi tanımlar; böylece bir 480p sonuç daha sonra Kling 4.5 Draft to Final tarafından 1080p'de render edilebilir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `video` | Görev tamamlandığında sağlayıcıdan indirilen oluşturulmuş video. | VIDEO |
| `draft_id` | 480p sonucun Kling kimliği. 1080p nihai sonucu render etmek için bunu Kling 4.5 Draft to Final düğümüne bağlayın. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45TextToVideoNode/tr.md)

---
**Source fingerprint (SHA-256):** `564dac82fd84aba9fc4716c8d0eb0e1256e5cd7947e644ee12e18c18731045f6`
