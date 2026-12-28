# Meta Muse Video Uzatma

Meta Muse Video Extend, Meta'nın Muse Video modelini kullanarak bir metin istemiyle yönlendirilen mevcut bir videoyu devam ettirir.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|----------|--------|
| `model` | Kullanılacak model. | DYNAMIC_COMBO | Evet | `"muse-video-2.0"` |

Listeden bir model seçmek, o modelin desteklediği ayarları gösterir. Kullanılabilir tek model `muse-video-2.0` olup ayarları aşağıda listelenmiştir.

### muse-video-2.0 Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|----------|--------|
| `video` | Uzatılacak video. Girdi videosunun saniyesi başına faturalandırılır. | VIDEO | Evet | 4 ile 30 saniye arası |
| `prompt` | Videonun nasıl devam edeceğini açıklar (en az 1 karakter). | STRING | Evet | Çok satırlı metin (en az 1 karakter) |
| `ratio` | Çıktı videosunun en boy oranı. | COMBO | Evet | `"16:9"`<br>`"9:16"`<br>`"4:3"`<br>`"3:4"`<br>`"1:1"`<br>`"21:9"` |
| `duration` | Eklenen videonun saniye cinsinden uzunluğu (varsayılan: 10). | INT | Evet | 4 ile 30 arası |
| `seed` | Düğümün yeniden çalışıp çalışmayacağını belirlemek için tohum değeri; API'de tohum yoktur, bu nedenle gerçek sonuçlar bu değerden bağımsız olarak deterministik değildir (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası |

**Not:** Girdi videosu 24 fps olmalı, en az 4 saniye uzunluğunda olmalı, MP4 olarak kodlandığında en fazla 50 MB olmalı ve şu boyutlardan biri olmalıdır: 1280x720, 720x1280, 960x720, 720x960, 720x720 veya 1680x720. İstem en az bir karakter içermelidir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-----------|----------|-----------|
| `VIDEO` | Sesli uzatılmış video. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MetaMuseVideoExtendApi/tr.md)

---
**Source fingerprint (SHA-256):** `8a770cf07270fb8e00b48470ff2f516434603cf9fafd0b3cfc57071cf89c05ef`
