# Bria Upscale Exact

Bria Upscale Exact ile bir görüntüyü 4x'e kadar büyütün; bu, yeni doku uydurmak yerine özgün ayrıntıyı korur. 16.777.216 piksele (4096x4096) kadar girdi kabul edilir ve sonuç 70 megapiksele ulaşabilir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `image` | Büyütülecek görüntü. Her çalıştırmada tam olarak bir görüntü; toplu iş reddedilir. | IMAGE | Evet | Tek görüntü |
| `upscale_factor` | Görüntü genişliği ve yüksekliğinin her birinin çarpıldığı faktör. Çıktı 70 megapiksel ile sınırlıdır. (varsayılan: 2.0) | FLOAT | Evet | 1.0 ile 4.0 arası (adım: 0.1) |
| `seed` | Seed, modelin eklediği ince ayrıntıları kontrol eder; aynı seed, görüntü ve ayarlar aynı sonucu verir. (varsayılan: 42) | INT | Evet | 1 ile 4294967295 arası |
| `auto_downscale` | Çıktı 70 megapikseli aşacaksa faktörü düşürür ve 16,8 megapikselden büyük görüntüleri önce küçültür. (varsayılan: False) | BOOLEAN | Evet | True<br>False |
| `moderation` | Moderasyon ayarları. `"true"` olarak ayarlandığında `visual_input_moderation` ve `visual_output_moderation` görünür; her ikisi de varsayılan olarak kapalıdır. | DYNAMIC_COMBO | Evet | `"false"`<br>`"true"` |

`moderation` `"true"` olarak ayarlandığında iki alt seçenek görünür:

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `visual_input_moderation` | Yüklenen görüntü için Bria moderasyonunu etkinleştirir; engellenen görüntüler işleme sırasında reddedilir. (varsayılan: False) | BOOLEAN | Evet | True<br>False |
| `visual_output_moderation` | Büyütülmüş görüntüyü döndürülmeden önce moderasyona tabi tutar. (varsayılan: False) | BOOLEAN | Evet | True<br>False |

**Kısıtlamalar:**

* Görüntü girdisi tam olarak bir görüntü içermelidir. Toplu iş değil, tek bir görüntü bağlayın.
* Görüntünün kısa kenarı en az 256 piksel olmalı ve en-boy oranı en fazla 15,9:1 olabilir. Aşırı uzun görüntüleri önce kırpın; aksi halde düğüm hata vererek durur.
* 16.777.216 pikselden (4096x4096) büyük görüntüler, `auto_downscale` etkin değilse hata verir; etkinse görüntü büyütülmeden önce küçültülür.
* 70 megapikselden büyük bir sonuç, `auto_downscale` etkin değilse hata verir; etkinse faktör otomatik olarak düşürülür.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `IMAGE` | Büyütülmüş görüntü. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/BriaUpscaleExact/tr.md)

---
**Source fingerprint (SHA-256):** `742dea806e8fd2ac108a17f4e9c75498b26eff92c4982de7b4b7ecbb4e6253a8`
