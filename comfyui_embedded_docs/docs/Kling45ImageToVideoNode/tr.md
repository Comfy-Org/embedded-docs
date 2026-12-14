# Kling 4.5 Image to Video

Kling 4.5 modelini kullanarak, bir ilk kareyle başlayan, bir son kareyle biten veya her ikisini de içeren, 3 ile 45 saniye uzunluğunda sesli bir video oluşturur. Video, ilk karenin en-boy oranını alır; yalnızca son kare varsa son karenin en-boy oranını alır. 480p'de sonuç bir taslaktır: aynı videoyu 1080p'de oluşturmak için düğümün `draft_id` çıktısını Kling 4.5 Draft to Final düğümüne bağlayın.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model` | Model seçici. `"kling-4.5-preview"`, 3 ile 45 saniye uzunluğunda 480p taslaklar veya 1080p nihai sonuçlar oluşturur. Bir model seçmek, girdilerini aşağıda görünür hale getirir. | DYNAMIC_COMBO | Evet | `"kling-4.5-preview"` |

### kling-4.5-preview Girdileri

Bu girdiler, `model` `"kling-4.5-preview"` olarak ayarlandığında görünür. Kare girdilerinden en az biri bağlanmalıdır.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `first_frame` | Videonun başladığı isteğe bağlı kare. | IMAGE | Hayır | - |
| `last_frame` | Videonun bittiği isteğe bağlı kare. | IMAGE | Hayır | - |
| `prompt` | Hareketin isteğe bağlı açıklaması. Yalnızca `last_frame` bağlandığında gereklidir. Bağlı karelerden sırasıyla `@Image1` ve `@Image2` olarak bahsedin; tek başına bağlanan bir `last_frame` `@Image1` olur. Varsayılan: boş dize. | STRING | Evet | Çok satırlı metin |
| `resolution` | Çıktı videosunun çözünürlüğü. 480p sonuç bir taslaktır: Kling 4.5 Draft to Final bunu 1080p'de aynı videoya dönüştürür. Varsayılan: `"480p"`. | COMBO | Evet | `"480p"`<br>`"1080p"` |
| `duration` | Oluşturulan videonun saniye cinsinden uzunluğu. Varsayılan: 5. | INT | Evet | 3 ile 45 arası |
| `seed` | Seed, düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. Varsayılan: 42. | INT | Evet | 0 ile 2147483647 arası |

**Kısıtlamalar ve davranış:**

* `first_frame`, `last_frame` veya her ikisini bağlayın; en az bir kare gereklidir.
* Yalnızca `last_frame` bağlandığında bir istem sağlanmalıdır.
* Her kare en az 300x300 piksel olmalı ve en-boy oranı 2:5 ile 5:2 arasında olmalıdır.
* `@ImageN` ifadesinden bahseden bir istem, N'den daha az kare bağlandığında hata verir.
* Yalnızca 480p sonuçlar taslaktır. `resolution` `"1080p"` olarak ayarlandığında `draft_id` çıktısının bağlantısını kesin; bağlı bir `draft_id` hata verir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `video` | Görev tamamlandığında sağlayıcıdan indirilen oluşturulmuş video. | VIDEO |
| `draft_id` | 480p sonucun Kling kimliği. 1080p nihai sonucu oluşturmak için bunu Kling 4.5 Draft to Final düğümüne bağlayın. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45ImageToVideoNode/tr.md)

---
**Source fingerprint (SHA-256):** `dfa325f64d7385864852f2d9d415befb884c3cd70d5bc069ce089ce4bdd43f58`
