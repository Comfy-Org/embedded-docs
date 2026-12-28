# Viggle Video Remix (Saydam)

Viggle Video Remix (Transparent) düğümü, Viggle kullanarak bir videodaki ana kişiyi bir görüntüdeki karakterle değiştirir ve kareleri ve karakterin maskesini döndürür. Saydam bir video yazmak için Join Image with Alpha ve Save WEBM kullanın: vp9 kodeğini seçin (av1 alfa kanalını yok sayar) ve fps değerini 25 yapın (varsayılan 24'tür). Maliyet, çıktı süresiyle ölçeklenir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `görüntü` | Videodaki ana kişiyi değiştirecek karakter. Tek görüntü. | IMAGE | Evet | Yok |
| `video` | Hareket kaynağı. Yalnızca ana (ön, merkez) kişi değiştirilir; diğerleri kalır. 0.5-60 sn, en fazla 100 MB. | VIDEO | Evet | 0.5 ile 60 saniye arası |
| `model` | V4, karakterin oranlarını ve ayrıntılarını korur; V3, karakteri insan oranlarına doğru inceltir (varsayılan: `"V4"`). | COMBO | Evet | `"V3"`<br>`"V4"` |
| `tohum` | Seed, düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası |

**Not:** Görüntü girdisi tam olarak bir görüntü içermelidir; toplu işlem reddedilir. Video yüklenmeden önce MP4 (H.264) biçimine dönüştürülür, tek sayılı boyutlar çift sayıya kırpılır ve 100 MB'den büyük videolar reddedilir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `görüntüler` | 25 fps'de kareler. Save WEBM düğümünde fps değerini 25 yapın; varsayılan olarak 24'tür. | IMAGE |
| `maske` | Arka planın olduğu yerde 1. Saydam bir video için Join Image with Alpha ve Save WEBM (yalnızca vp9 kodeği) kullanın; Image Composite Masked öncesinde Invert Mask ekleyin. | MASK |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ViggleVideoRemixTransparentNode/tr.md)

---
**Source fingerprint (SHA-256):** `cb2985704f258f2f755abc152d230da166720a155ea2d8e85704b5da55190b05`
