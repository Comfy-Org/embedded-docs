# Kling 4.5 Draft to Final

Bir Kling 4.5 480p taslağını aynı çekimler, hareket ve sesle 1080p'de aynı video olarak işler. 480p Kling 4.5 Metinden Videoya veya Görüntüden Videoya çalıştırmasının `draft_id` çıktısını ya da yapıştırılmış bir taslak kimliği sağlayın. Her çalıştırma, taslağın süresi için 1080p ücretiyle yeniden faturalandırılır.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model` | Model seçici. `"kling-4.5-preview"` taslakları 1080p'de sonlandırır. Bir model seçildiğinde girdileri aşağıda görünür. | DYNAMIC_COMBO | Evet | `"kling-4.5-preview"` |

### kling-4.5-preview Girdileri

Bu girdiler, `model` `"kling-4.5-preview"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `draft_id` | 480p'de bir Kling 4.5 Metinden Videoya veya Görüntüden Videoya çalıştırmasının `draft_id` çıktısı ya da yapıştırılmış bir taslak kimliği. Taslağı oluşturmadan önce söz konusu Metinden Videoya veya Görüntüden Videoya düğümünün seed kontrolünü sabit olarak ayarlayın; kontrolü sonradan değiştirmek incelenen seed'i geri yüklemez, bu nedenle sonraki çalıştırma incelediğiniz taslağı yeniden kullanmak yerine yeni bir taslak oluşturur. Yalnızca bu hesabın son 14 gün içinde oluşturduğu bir taslak sonlandırılabilir. Varsayılan: boş dize. | STRING | Evet | - |
| `resolution` | İşlenen nihai videonun çözünürlüğü. Kling 4.5 Draft to Final yalnızca 1080p işler. | COMBO | Evet | `"1080p"` |

**Kısıtlamalar ve davranış:**

* `draft_id` boş olmayan bir dize olmalıdır.
* Yalnızca mevcut hesap tarafından son 14 gün içinde oluşturulan bir taslak sonlandırılabilir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `video` | Görev tamamlandığında sağlayıcıdan indirilen oluşturulmuş video. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45DraftToFinalNode/tr.md)

---
**Source fingerprint (SHA-256):** `3b717e33919589b86b6da0ce1d31e932a4bca1b87c6b5c161ad786dcbac594e2`
