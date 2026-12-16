# LTX Video AlphaGen

Girdi videosuyla kare kare eşleşen gri tonlamalı bir alfa matı (beyaz ön plan) çıkarır. İsteğe bağlı maskeler hangi öznenin matlanacağını seçer. Matı maskeye dönüştürmek için Get Video Components ve Image To Mask düğümlerine besleyin. Ses korunmaz.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `video` | Matlanacak video. Her iki yönde de en fazla 3840x2160, kısa kenarı en az 480 piksel olmalıdır. 1080p'de en fazla 3072 kare, 1440p'de 2800 kare ve 4K'da 720 kare. | VIDEO | Evet | - |
| `tohum` | Düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar tohum değerinden bağımsız olarak deterministik değildir. Varsayılan: 42. | INT | Hayır | 0 ile 4294967295 arası |
| `mask_count` | Gönderilecek özne maskesi sayısı. 0 olduğunda LTX ana özneyi matlar. 0. karede bir maskeyle başlayın; klibe yayılan daha fazla maske, hızlı hareket eden bir öznenin izlenmesini sağlar. Varsayılan: `"0"`. | DYNAMIC_COMBO | Hayır | `"0"`<br>`"1"`<br>`"2"`<br>`"3"`<br>`"4"`<br>`"5"` |

### Maske Girdileri

Bu girdiler, seçilen sayı için her maske başına bir kez görünür ve `mask_1` / `frame_1` ile `mask_N` / `frame_N` arasında adlandırılır.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `mask_N` | Bir video karesi üzerine çizilmiş kaba bir maske: tutulacak öznenin üzerinde beyaz, geri kalanında siyah. Saf beyaz ve siyah kullanın; gri alanlar matın içine sızar. | MASK | Evet | - |
| `frame_N` | Bu maskenin çizildiği video karesi; Get Image from Batch düğümünün `batch_index` girdisindeki gibi 0'dan başlayarak sayılır. (varsayılan: 0) | INT | Evet | 0 ile 3071 arası |

**Not:** İki maske aynı kareyi kullanamaz ve her kare videoda mevcut olmalıdır. En-boy oranı videodan yaklaşık %1'den fazla farklı olan bir maske, yüklenmeden önce video boyutuna yeniden ölçeklenir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
| --- | --- | --- |
| `matte` | Video olarak alfa matı; her girdi karesi için bir kare içerir ve ses içermez. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/LtxApiVideoAlphaGen/tr.md)

---
**Source fingerprint (SHA-256):** `7d1fadd036a6e68aa2555d9f9f69591836879172bbb12b59759b230fea4ba62e`
