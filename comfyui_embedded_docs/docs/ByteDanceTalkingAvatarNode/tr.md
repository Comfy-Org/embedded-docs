# ByteDance Talking Avatar

Bir portreyi, bağladığınız sesi konuşan veya söyleyen kişinin dudak senkronlu videosuna dönüştürün. Düğüm, portrenin çerçevelemesini korur ve ağız, ifade ve baş hareketini sesten yönlendirir; bu nedenle tek bir fotoğraf yeterlidir. Prompt'u performansı yönlendirmek veya görselde birden fazla kişi göründüğünde hangi kişinin konuştuğunu belirtmek için kullanın.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `model` | Kullanılacak model. Bir model seçildiğinde ilgili girdiler aşağıda görünür. | DYNAMIC_COMBO | Evet | `"OmniHuman 2.0"` |
| `image` | Canlandırılacak kişinin veya karakterin portresi. Her kenar en az 300 px olmalı, en-boy oranı 1:2.5 ile 2.5:1 arasında olmalıdır. | IMAGE | Evet | - |
| `audio` | Videoyu yönlendiren konuşma veya şarkı söyleme, 4 ile 300 saniye arası. Video, tam saniyeye yukarı yuvarlanmış ses uzunluğuyla aynıdır. | AUDIO | Evet | 4 ile 300 saniye arası |
| `prompt` | Hareket, duygu ve kamera için isteğe bağlı yönlendirme. Görselde birden fazla kişi varsa kimin konuştuğunu belirtin, örn. "Yalnızca sağdaki kadın konuşuyor." İki sesli bir diyalog otomatik olarak iki kişi arasında paylaştırılır. (varsayılan: boş dize) | STRING | Hayır | Herhangi bir metin |
| `seed` | Seed, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
| --- | --- | --- |
| `VIDEO` | Portre ve sesten oluşturulan dudak senkronlu video. | VIDEO |

**Notlar:**

- Görsel en az 300 x 300 piksel olmalı ve en-boy oranı 1:2.5 ile 2.5:1 arasında olmalı; ses 4 ile 300 saniye arasında olmalıdır; aksi takdirde düğüm hata vererek durur.
- Çıktı, portrenin en-boy oranını korur; video uzunluğu bir süre ayarına değil sese göre belirlenir.
- Prompt isteğe bağlıdır. O olmadan performans yalnızca sesi takip eder; portrede birden fazla kişi göründüğünde konuşanı belirten bir prompt yardımcı olur.

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceTalkingAvatarNode/tr.md)

---
**Source fingerprint (SHA-256):** `dc73ad49b9f0dceb7f95d9f448ec338d3884435eea70f94498724737e7d30a4a`
