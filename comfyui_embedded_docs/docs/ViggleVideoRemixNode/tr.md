# Viggle Video Remix

Viggle Video Remix düğümü, Viggle API'sini kullanarak bir videodaki ana kişiyi bir görselden gelen karakterle değiştirir ve videonun hareketini korur. Maliyet, çıktı süresiyle ölçeklenir.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `görüntü` | Videodaki ana kişiyi değiştiren karakter. Tek görsel. | IMAGE | Evet | Yok |
| `video` | Hareket kaynağı. Yalnızca ana (ön, merkez) kişi değiştirilir; diğerleri kalır. 0.5-90 sn, en fazla 100 MB. | VIDEO | Evet | 0.5 ile 90 saniye arası |
| `model` | V4 karakterin oranlarını ve ayrıntılarını korur; V3 karakteri insan oranlarına doğru inceltir (varsayılan: `"V4"`). | COMBO | Evet | `"V3"`<br>`"V4"` |
| `arka plan` | original videonun sahnesini korur; solid karakterin arkasına düz bir renk boyar. | DYNAMIC_COMBO | Evet | `"original"`<br>`"solid"` |
| `tohum` | Tohum, düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar tohumdan bağımsız olarak deterministik değildir (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası |

### Düz Renk Girdileri

`background` değeri `"solid"` olarak ayarlandığında gösterilir.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `color` | Karakterin arkasına boyanan düz arka plan rengi (varsayılan: `"#00b140"`). | COLOR | Evet | Yok |

**Not:** Görsel girdisi tam olarak bir görsel içermelidir; toplu işlem reddedilir. Video yüklenmeden önce MP4 (H.264) biçimine dönüştürülür, tek sayılı boyutlar çift sayıya kırpılır ve 100 MB üzerindeki videolar reddedilir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `VIDEO` | Yeniden düzenlenmiş video. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ViggleVideoRemixNode/tr.md)

---
**Source fingerprint (SHA-256):** `bf9b471baf486aca8ce5197470bd36af44eb0f8086b3ee98760fa99655d248b4`
