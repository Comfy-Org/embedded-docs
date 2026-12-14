# Kling 4.5 Draft to Final

Bir Kling 4.5 480p taslağını aynı çekimler, hareket ve sesle aynı videonun 1080p sürümü olarak oluşturur. 480p Kling 4.5 Metinden Videoya veya Görüntüden Videoya çalıştırmasının `draft_id` çıktısını ya da yapıştırılmış bir taslak kimliği sağlayın. Her çalıştırma, taslağın süresi için 1080p tarifesiyle yeniden faturalandırılır.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model` | Model seçici. `"kling-4.5-preview"`, taslakları 1080p olarak sonlandırır. Bir model seçmek, ilgili girdilerini aşağıda gösterir. | DYNAMIC_COMBO | Evet | `"kling-4.5-preview"` |

### kling-4.5-preview Girdileri

Bu girdiler, `model` değeri `"kling-4.5-preview"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `draft_id` | 480p'de bir Kling 4.5 Metinden Videoya veya Görüntüden Videoya çalıştırmasının `draft_id` çıktısı ya da yapıştırılmış bir taslak kimliği. O düğümün seed denetimini sabit olarak ayarlayın; aksi halde sonraki çalıştırma, incelediğiniz taslağı yeniden kullanmak yerine yeni bir taslak oluşturur. Bir taslak 14 gün içinde sonlandırılabilir. Varsayılan: boş dize. | STRING | Evet | - |
| `resolution` | Oluşturulan nihai videonun çözünürlüğü. Kling 4.5 Draft to Final yalnızca 1080p oluşturur. | COMBO | Evet | `"1080p"` |

**Kısıtlamalar ve davranış:**

* `draft_id` boş olmayan bir dize olmalıdır.
* Bir taslak, oluşturulduktan sonra 14 gün içinde sonlandırılabilir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `video` | Görev tamamlandığında sağlayıcıdan indirilen oluşturulmuş video. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45DraftToFinalNode/tr.md)

---
**Source fingerprint (SHA-256):** `3b717e33919589b86b6da0ce1d31e932a4bca1b87c6b5c161ad786dcbac594e2`
