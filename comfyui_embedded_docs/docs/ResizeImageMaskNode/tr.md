# Görsel/Maske Yeniden Boyutlandır

Resize Image/Mask düğümü, bir giriş görüntüsünün veya maskesinin boyutlarını değiştirmek için birden çok yöntem sunar. Bir çarpanla ölçekleyebilir, belirli boyutlar ayarlayabilir, başka bir girişin boyutuyla eşleştirebilir veya piksel sayısına göre ayarlayabilir; kalite için çeşitli enterpolasyon yöntemleri kullanır.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `input` | Yeniden boyutlandırılacak görüntü veya maske. | IMAGE veya MASK | Evet | Yok |
| `resize_type` | Yeni boyutu belirlemek için kullanılan yöntem. Gerekli parametreler, seçilen türe göre değişir. | COMBO | Evet | `SCALE_BY`<br>`SCALE_DIMENSIONS`<br>`SCALE_LONGER_DIMENSION`<br>`SCALE_SHORTER_DIMENSION`<br>`SCALE_WIDTH`<br>`SCALE_HEIGHT`<br>`SCALE_TOTAL_PIXELS`<br>`MATCH_SIZE`<br>`SCALE_TO_MULTIPLE`<br>`STRETCH_TO_MULTIPLE` |
| `multiplier` | Ölçekleme faktörü. `resize_type` `SCALE_BY` olduğunda gereklidir (varsayılan: 1.00). | FLOAT | Hayır | 0.01 ile 8.0 arası |
| `width` | Hedef genişlik (piksel cinsinden). `resize_type` `SCALE_DIMENSIONS` veya `SCALE_WIDTH` olduğunda gereklidir (varsayılan: 512). | INT | Hayır | 0 ile 16384 arası |
| `height` | Hedef yükseklik (piksel cinsinden). `resize_type` `SCALE_DIMENSIONS` veya `SCALE_HEIGHT` olduğunda gereklidir (varsayılan: 512). | INT | Hayır | 0 ile 16384 arası |
| `crop` | Boyutlar en-boy oranıyla eşleşmediğinde uygulanacak kırpma yöntemi. Yalnızca `resize_type` `SCALE_DIMENSIONS` veya `MATCH_SIZE` olduğunda kullanılabilir (varsayılan: "center"). | COMBO | Hayır | `"disabled"`<br>`"center"` |
| `longer_size` | Görüntünün uzun kenarı için hedef boyut. `resize_type` `SCALE_LONGER_DIMENSION` olduğunda gereklidir (varsayılan: 512). | INT | Hayır | 0 ile 16384 arası |
| `shorter_size` | Görüntünün kısa kenarı için hedef boyut. `resize_type` `SCALE_SHORTER_DIMENSION` olduğunda gereklidir (varsayılan: 512). | INT | Hayır | 0 ile 16384 arası |
| `megapixels` | Hedef toplam megapiksel sayısı. `resize_type` `SCALE_TOTAL_PIXELS` olduğunda gereklidir (varsayılan: 1.0). | FLOAT | Hayır | 0.01 ile 16.0 arası |
| `match` | Girişin boyutlarının eşleşeceği şekilde yeniden boyutlandırılacağı görüntü veya maske. `resize_type` `MATCH_SIZE` olduğunda gereklidir. | IMAGE veya MASK | Hayır | Yok |
| `multiple` | Genişlik ve yüksekliğin bölünebilir hale getirildiği sayı; latent hizalama için kullanışlıdır (ör. 8 veya 64). `resize_type` `SCALE_TO_MULTIPLE` veya `STRETCH_TO_MULTIPLE` olduğunda gereklidir (varsayılan: 8). `SCALE_TO_MULTIPLE`, en büyük kata aşağı yuvarlanmış boyuta yeniden boyutlandırır; bu boyut asla girişten büyük değildir ve buna göre merkezden kırpar; bir boyut `multiple` değerinden küçükse girişi değiştirmeden döndürür. `STRETCH_TO_MULTIPLE`, her boyutu kırpma yapmadan en yakın kata indirir, ancak asla `multiple` değerinin altına inmez. `multiple` değerinden küçük bir boyut `multiple` değerine yükseltilir. | INT | Hayır | 1 ile 16384 arası |
| `scale_method` | Ölçekleme için kullanılan enterpolasyon algoritması (varsayılan: "area"). | COMBO | Evet | `"nearest-exact"`<br>`"bilinear"`<br>`"area"`<br>`"bicubic"`<br>`"lanczos"`<br>`"ravu"` |

**Not:** `crop` parametresi yalnızca `resize_type` `SCALE_DIMENSIONS` veya `MATCH_SIZE` olarak ayarlandığında kullanılabilir ve geçerlidir. `SCALE_WIDTH` veya `SCALE_HEIGHT` kullanıldığında, diğer boyut orijinal en-boy oranını koruyacak şekilde otomatik olarak ölçeklenir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
| --- | --- | --- |
| `resized` | Yeniden boyutlandırılmış görüntü veya maske; girişin veri türüyle eşleşir. | IMAGE veya MASK |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ResizeImageMaskNode/tr.md)

---
**Source fingerprint (SHA-256):** `6155e5d5d98a2c7b14099bb42f4234f8da1a0fe714a10c16096546fbf6ad0a8c`
