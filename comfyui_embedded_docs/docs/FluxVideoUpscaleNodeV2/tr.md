# Flux Video Yükseltme V2

Flux Video Upscale V2, bir videoyu FLUX Video Upscaler V2 kullanarak sabit 1080p, 2K veya 4K kare boyutuna ya da 1 ila 5 kat büyütür. Yaratıcı mod ince ayrıntıları geri getirir ve üretir; bu, üretilmiş görüntüler için uygundur. Hassas mod ise kaynağı değiştirmeden keskinleştirir; bu da yüzler, ürünler ve gerçek görüntüler için uygundur. Klip yüklenir, BFL işi yoklanır ve tamamlanan video, kaynak kare hızında en fazla 30 fps olacak şekilde geri döner (60 fps, 30 fps olur).

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `video` | En fazla 60 saniyelik, en boy oranı 1:4 ile 4:1 arasında olan kaynak klip; 61 saniyeye kadar olan klipler 60 saniyeye kesilir. Çıktı, kaynak kare hızını en fazla 30 fps olacak şekilde korur (60 fps, 30 fps olur) ve kare başına yaklaşık 14,4 megapiksel ile sınırlanır. | VIDEO | Evet | En fazla 60 saniye süre; 1:4 ile 4:1 arasında en boy oranı |
| `target_resolution` | Çıktı boyutu. `"1080p"`, `"2K"` ve `"4K"` sonucu dikey klipler için döndürülmüş olarak 1920x1080, 2560x1440 veya 3840x2160 piksel içine sığdırır; `"by factor"` bunun yerine `upscale_factor` kullanır. Hedefi maksimum faktörde (yaratıcı modda 5x, hassas modda 3x) dolduramayacak kadar küçük bir kaynak daha küçük çıkar. | DYNAMIC_COMBO | Evet | `"2K"`<br>`"4K"`<br>`"1080p"`<br>`"by factor"` |
| `mod` | `"creative"` ince ayrıntıları geri getirir ve üretir; üretilmiş görüntüler, dokular ve manzaralar için en iyisidir. `"precise"` kaynağı değiştirmeden keskinleştirir; yüzler, ürünler ve gerçek görüntüler içindir. (varsayılan: `"creative"`) | COMBO | Evet | `"creative"`<br>`"precise"` |
| `istem` | Klibi tam cümlelerle tanımlayan ve geliştirilmiş ayrıntıyı yönlendiren isteğe bağlı açıklama; yaratıcı mod üç sözcük veya daha kısa ifadeleri yok sayar. Nötr bir büyütme için boş bırakın. (varsayılan: boş) | STRING | Evet | Çok satırlı metin |
| `auto_downscale` | Çok büyük kaynakları reddetmek yerine küçültür: alan olarak 2560x1440 pikselin üzerinde veya hedef çözünürlüğün üzerinde. En boy oranı korunur. (varsayılan: true) | BOOLEAN | Evet | true<br>false |
| `safety_tolerance` | Moderasyon toleransı, 0 en katıdır. (varsayılan: 2, gelişmiş parametre) | INT | Evet | 0 ile 4 arası |
| `tohum` | Tohum, düğümün yeniden çalışıp çalışmayacağını kontrol eder; FLUX kendi tohumunu seçer, bu nedenle bu değerden bağımsız olarak gerçek sonuçlar deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 4294967295 arası |

### `by factor` Girdileri

Bu girdiler `target_resolution` `"by factor"` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `upscale_factor` | Çıktı boyutunun kaynağa göre oranı: yaratıcı modda en fazla 5x ve hassas modda 3x; 1x, klibi büyütmeden iyileştirir. Kare başına yaklaşık 14,4 megapiksel sınırı faktörü kısıtlar: 720p bir kaynak yaklaşık 3,9x'e ulaşır. (varsayılan: 2.0) | FLOAT | Evet | 1.0 ile 5.0 arası (adım: 0.1) |

Bir hedef boyut, mod sınırına (yaratıcı modda 5x, hassas modda 3x) kısıtlanmış bir büyütme faktörü olarak uygulanır; bu nedenle o faktörde kutuyu dolduramayacak kadar küçük bir kaynak daha küçük çıkar ve hedeften büyük bir kaynak önce küçültülür. `auto_downscale` kapalıyken düğüm, küçültme yapmak yerine bir hatayla durur. Çıktı, kaynak kare hızını en fazla 30 fps olacak şekilde korur (60 fps, 30 fps olur) ve kare başına yaklaşık 14,4 megapiksel ile sınırlanır; bu nedenle çok büyük kaynaklar istenen faktörden daha az büyütülebilir. Çıktının her bir kenarı en az 130 piksel uzunluğunda olmalıdır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `video` | Büyütülmüş video klibi. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/FluxVideoUpscaleNodeV2/tr.md)

---
**Source fingerprint (SHA-256):** `da388adcfa1bac33bde892d633b79bc920679c929f8ae8c4789d7241a9b34ab1`
