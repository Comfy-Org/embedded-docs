# Bria Upscale Exact

Bria Upscale Exact ile bir görüntüyü 4 kata kadar yükseltin; bu araç yeni doku uydurmak yerine orijinal detayı korur. 16,8 megapiksele kadar girdi kabul edilir ve sonuç 70 megapiksele ulaşabilir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|---------|--------|
| `image` | Yükseltilecek görüntü. Her çalıştırmada tam olarak bir görüntü; toplu iş (batch) reddedilir. | IMAGE | Evet | Tek görüntü |
| `upscale_factor` | Görüntü genişliğini ve yüksekliğini çarpmak için faktör. Çıktı 70 megapiksel ile sınırlıdır. (varsayılan: 2.0) | FLOAT | Evet | 1.0 ile 4.0 arası (adım: 0.1) |
| `seed` | Seed, modelin eklediği ince detayları kontrol eder; aynı seed ve görüntü aynı sonucu verir. (varsayılan: 42) | INT | Evet | 1 ile 4294967295 arası |
| `auto_downscale` | Çıktı 70 megapikseli aşacaksa faktörü düşürür ve 16,8 megapikselin üzerindeki görüntüleri önce küçültür. (varsayılan: False) | BOOLEAN | Evet | True<br>False |
| `moderation` | Moderasyon ayarları. `"true"` olarak ayarlandığında, her ikisi de varsayılan olarak kapalı olan `visual_input_moderation` ve `visual_output_moderation` seçeneklerini gösterir. | DYNAMIC_COMBO | Evet | `"false"`<br>`"true"` |

`moderation` `"true"` olarak ayarlandığında, iki alt seçenek görünür:

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|---------|--------|
| `visual_input_moderation` | Yüklenen görüntüyü Bria'ya gönderilmeden önce denetler. (varsayılan: False) | BOOLEAN | Evet | True<br>False |
| `visual_output_moderation` | Yükseltilmiş görüntüyü döndürülmeden önce denetler. (varsayılan: False) | BOOLEAN | Evet | True<br>False |

**Kısıtlamalar:**

* Görüntü girdisi tam olarak bir görüntü içermelidir. Tek bir görüntü bağlayın, toplu iş (batch) değil.
* Görüntünün kısa kenarı en az 256 piksel olmalı ve en-boy oranı en fazla 15.9:1 olabilir. Aşırı uzun görüntüleri önce kırpın, aksi takdirde düğüm bir hatayla durur.
* 16,8 megapikselden (4096x4096) büyük görüntüler, `auto_downscale` etkinleştirilmedikçe hata verir; etkinleştirildiğinde görüntü yükseltmeden önce küçültülür.
* 70 megapikselden büyük bir sonuç, `auto_downscale` etkinleştirilmedikçe hata verir; etkinleştirildiğinde faktör otomatik olarak düşürülür.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-----------|----------|-----------|
| `IMAGE` | Yükseltilmiş görüntü. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/BriaUpscaleExact/tr.md)

---
**Source fingerprint (SHA-256):** `742dea806e8fd2ac108a17f4e9c75498b26eff92c4982de7b4b7ecbb4e6253a8`
