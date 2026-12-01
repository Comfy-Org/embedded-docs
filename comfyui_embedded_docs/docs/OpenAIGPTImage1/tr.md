# OpenAI GPT Görüntü 2

OpenAI'nin GPT Image uç noktası aracılığıyla eşzamanlı olarak görüntüler üretir. Bir metin isteminden yeni görüntüler oluşturabilir veya bir giriş görüntüsü ve isteğe bağlı maske sağlandığında mevcut görüntüleri düzenleyebilir. Düğüm, `gpt-image-2` modelini destekler ve kullanımdan kaldırılmış olarak işaretlenmiştir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `istem` | GPT Image için metin istemi (varsayılan: "") | STRING | Evet | - |
| `tohum` | Üretim için rastgele tohum; arka uçta henüz uygulanmadı (varsayılan: 0) | INT | Hayır | 0 - 2147483647 |
| `kalite` | Görüntü kalitesi; maliyeti ve üretim süresini etkiler (varsayılan: "low") | COMBO | Hayır | "low"<br>"medium"<br>"high" |
| `arka_plan` | Görüntüyü arka planlı veya arka plansız döndürür (varsayılan: "auto") | COMBO | Hayır | "auto"<br>"opaque" |
| `boyut` | Görüntü boyutu. Özel genişlik ve yüksekliği kullanmak için "Custom" seçin (varsayılan: "auto") | COMBO | Hayır | "auto"<br>"1024x1024"<br>"1024x1536"<br>"1536x1024"<br>"2048x2048"<br>"2048x1152"<br>"1152x2048"<br>"3840x2160"<br>"2160x3840"<br>"Custom" |
| `n` | Kaç görüntü üretileceği (varsayılan: 1) | INT | Hayır | 1 - 8 |
| `görüntü` | Görüntü düzenleme için isteğe bağlı referans görüntüsü | IMAGE | Hayır | - |
| `maske` | Inpainting için isteğe bağlı maske (beyaz alanlar değiştirilecek) | MASK | Hayır | - |
| `model` | Kullanılacak GPT Image modeli (varsayılan: "gpt-image-2") | COMBO | Hayır | "gpt-image-2" |
| `özel_genişlik` | Yalnızca `size` "Custom" olduğunda kullanılır. 16'nın katı olmalıdır (varsayılan: 1024) | INT | Hayır | 1024 - 3840, adım 16 |
| `özel_yükseklik` | Yalnızca `size` "Custom" olduğunda kullanılır. 16'nın katı olmalıdır (varsayılan: 1024) | INT | Hayır | 1024 - 3840, adım 16 |

**Parametre Kısıtlamaları:**

- `image` sağlandığında, düğüm görüntü düzenleme uç noktasını kullanır.
- `mask` yalnızca `image` sağlandığında kullanılabilir.
- `mask` kullanılırken yalnızca tek görüntü desteklenir (toplu iş boyutu 1 olmalıdır).
- `mask` ve `image` aynı boyutta olmalıdır.
- Özel genişlik ve yükseklik 16'nın katı olmalıdır.
- Özel bir çözünürlüğün en uzun kenarı 3840 veya daha az olmalıdır.
- Özel çözünürlük en-boy oranı 3:1'i aşmamalıdır.
- Özel çözünürlüğün toplam piksel sayısı 655.360 ile 8.294.400 arasında olmalıdır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `IMAGE` | Üretilen veya düzenlenen görüntü(ler). Birden çok görüntü toplu iş olarak döndürülür; döndürülen görüntülerin boyutları farklıysa ilk görüntüyle eşleşecek şekilde yeniden boyutlandırılır. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/OpenAIGPTImage1/tr.md)

---
**Source fingerprint (SHA-256):** `9acf7ef2536b4f21ab15c52046e106ac08412ce67c775ae2926cda8708fe4746`
