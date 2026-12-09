# Görsel/Maske Yeniden Boyutlandır

Resize Image/Mask düğümü, bir girdi görüntüsünün veya maskesinin boyutlarını değiştirmek için birden çok yöntem sunar. Bir çarpanla ölçekleyebilir, belirli boyutlar ayarlayabilir, başka bir girdinin boyutuyla eşleştirebilir veya piksel sayısına göre ayarlayabilir; kalite için çeşitli enterpolasyon yöntemleri kullanır.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `input` | Boyutlandırılacak görüntü veya maske. | IMAGE veya MASK | Evet | N/A |
| `resize_type` | Yeni boyutu belirlemek için kullanılan yöntem. Gerekli parametreler, seçilen türe göre değişir. | COMBO | Evet | `SCALE_BY`<br>`SCALE_DIMENSIONS`<br>`SCALE_LONGER_DIMENSION`<br>`SCALE_SHORTER_DIMENSION`<br>`SCALE_WIDTH`<br>`SCALE_HEIGHT`<br>`SCALE_TOTAL_PIXELS`<br>`MATCH_SIZE`<br>`SCALE_TO_MULTIPLE`<br>`STRETCH_TO_MULTIPLE` |
| `multiplier` | Ölçekleme çarpanı. `resize_type` değeri `SCALE_BY` olduğunda gereklidir (varsayılan: 1.00). | FLOAT | Hayır | 0.01 ile 8.0 arası |
| `width` | Hedef genişlik (piksel cinsinden). `resize_type` değeri `SCALE_DIMENSIONS` veya `SCALE_WIDTH` olduğunda gereklidir (varsayılan: 512). | INT | Hayır | 0 ile 8192 arası |
| `height` | Hedef yükseklik (piksel cinsinden). `resize_type` değeri `SCALE_DIMENSIONS` veya `SCALE_HEIGHT` olduğunda gereklidir (varsayılan: 512). | INT | Hayır | 0 ile 8192 arası |
| `crop` | Boyutlar en boy oranıyla eşleşmediğinde uygulanacak kırpma yöntemi. Yalnızca `resize_type` değeri `SCALE_DIMENSIONS` veya `MATCH_SIZE` olduğunda kullanılabilir (varsayılan: "center"). | COMBO | Hayır | `"disabled"`<br>`"center"` |
| `longer_size` | Görüntünün uzun kenarı için hedef boyut. `resize_type` değeri `SCALE_LONGER_DIMENSION` olduğunda gereklidir (varsayılan: 512). | INT | Hayır | 0 ile 8192 arası |
| `shorter_size` | Görüntünün kısa kenarı için hedef boyut. `resize_type` değeri `SCALE_SHORTER_DIMENSION` olduğunda gereklidir (varsayılan: 512). | INT | Hayır | 0 ile 8192 arası |
| `megapixels` | Hedef toplam megapiksel sayısı. `resize_type` değeri `SCALE_TOTAL_PIXELS` olduğunda gereklidir (varsayılan: 1.0). | FLOAT | Hayır | 0.01 ile 16.0 arası |
| `match` | Boyutlarına uyacak şekilde girdinin yeniden boyutlandırılacağı görüntü veya maske. `resize_type` değeri `MATCH_SIZE` olduğunda gereklidir. | IMAGE veya MASK | Hayır | N/A |
| `multiple` | Genişlik ve yüksekliğin tam bölünebilir hale getirildiği sayı; latent hizalama için kullanışlıdır (örn. 8 veya 64). `resize_type` değeri `SCALE_TO_MULTIPLE` veya `STRETCH_TO_MULTIPLE` olduğunda gereklidir (varsayılan: 8). `SCALE_TO_MULTIPLE`, hedef boyutu kaplayacak şekilde ölçeklendirir ve en boy oranını koruyarak hedefe geri merkez kırpması yapar; `STRETCH_TO_MULTIPLE`, kırpma yapmadan en yakın daha küçük kata yeniden boyutlandırır. | INT | Hayır | 1 ile 8192 arası |
| `scale_method` | Ölçekleme için kullanılan enterpolasyon algoritması (varsayılan: "area"). | COMBO | Evet | `"nearest-exact"`<br>`"bilinear"`<br>`"area"`<br>`"bicubic"`<br>`"lanczos"` |

**Not:** `crop` parametresi yalnızca `resize_type` değeri `SCALE_DIMENSIONS` veya `MATCH_SIZE` olarak ayarlandığında kullanılabilir ve anlamlıdır. `SCALE_WIDTH` veya `SCALE_HEIGHT` kullanıldığında, diğer boyut özgün en boy oranını korumak için otomatik olarak ölçeklenir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
| --- | --- | --- |
| `resized` | Girdinin veri türüyle eşleşen, yeniden boyutlandırılmış görüntü veya maske. | IMAGE veya MASK |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ResizeImageMaskNode/tr.md)

---
**Source fingerprint (SHA-256):** `0f6b000be5f521addefd0eb2b0bbb2852c3b11627ebd8a8279ebc3d31b2017c8`
