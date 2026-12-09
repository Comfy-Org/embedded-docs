# Ideogram 4.6 Magic Prompt

Ideogram 4.6 Magic Prompt düğümü, kısa bir istemi Ideogram 4.6'nın okuduğu yapılandırılmış JSON açıklamasına genişletir ve magic prompt LoRA'sına eğitildiği biçimde istem gönderir. Bunun yerine bir düzenleme talimatı açıklaması yazmak için referans görüntüleri bağlayın; ilk görüntü düzenlenen görüntüdür. Açıklama, LoRA olmadan çalışan bir metin kodlayıcı için tek satırlık JSON dizesi olarak döndürülür.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `clip` | magic prompt LoRA uygulanmış Qwen3-VL-8B. Açıklamayı LoRA olmadan metin kodlayıcıyla kodlayın. | CLIP | Evet | N/A |
| `prompt` | Genişletilecek kısa istem veya referans görüntüleri bağlandığında düzenleme isteği. Çok satırlı girdiyi ve dinamik istemleri destekler. | STRING | Evet | Herhangi bir metin |
| `width` | Çıktı genişliği. Yalnızca en-boy oranı kullanılır ve yalnızca referans görüntüsü bağlı değilken. Genişlik ve yükseklik olmadan açıklama geçişi çerçevelemeyi kendisi seçer. | INT | Hayır | 16 ile 16384 arası (adım: 16) |
| `height` | Çıktı yüksekliği. Yalnızca en-boy oranı kullanılır ve yalnızca referans görüntüsü bağlı değilken. | INT | Hayır | 16 ile 16384 arası (adım: 16) |
| `seed` | Açıklamayı örneklemek için kullanılan tohum (varsayılan: 0). | INT | Evet | 0 ile 18446744073709551615 arası |
| `max_length` | Açıklama geçişi başına üretilen maksimum token sayısı (varsayılan: 2048). Gelişmiş girdi. | INT | Evet | 1 ile 32768 arası |
| `temperature` | Örnekleme sıcaklığı; 0 açgözlü kod çözmeyi kullanır (varsayılan: 0.7). Varsayılanlar LoRA'nın örnekleme ayarlarıdır. Gelişmiş girdi. | FLOAT | Evet | 0.0 ile 2.0 arası (adım: 0.01) |
| `top_k` | Top-k örnekleme kesme değeri (varsayılan: 20). Gelişmiş girdi. | INT | Evet | 0 ile 1000 arası |
| `top_p` | Top-p örnekleme kesme değeri (varsayılan: 0.8). Gelişmiş girdi. | FLOAT | Evet | 0.0 ile 1.0 arası (adım: 0.01) |
| `images` | Büyütülebilir referans görüntüleri; ilki düzenlenen görüntüdür ve sıralama ReferenceLatent zinciriyle eşleşir. | AUTOGROW | Hayır | 0 ile 50 görsel arası |

**Not:** `width` ve `height` değerlerinin en-boy oranı en düşük terimlere indirgenir ve LoRA'nın eğitildiği aralık olan 1:6 ile 6:1 aralığına sınırlandırılır. Referans görüntüleri olmadan düğüm modelden iki kez istekte bulunur: önce istenen en-boy oranında yapılandırılmış bir özet, ardından JSON açıklaması için; bu nedenle `max_length` her geçiş için geçerlidir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `caption` | Yapılandırılmış JSON açıklaması tek satırlık dize olarak. Referans görüntüleri olmadan `high_level_description` ve `compositional_deconstruction` içerir; referans görüntüleriyle birlikte değişiklik ve aynı kalanlar listeleriyle `instruction_caption` taşır. | STRING |

## Kısıtlamalar ve Sınırlamalar

- Model geçerli JSON döndürmediğinde düğüm hata verir. Başka bir tohum seçin veya `max_length` değerini artırın.
- Referans görüntüleri varken modelin bildirdiği hedef tuval oranı okunmaz: çıktı boyutu latentten gelir.
- Sınırlayıcı kutular ve diğer koordinat alanları açıklamadan çıkarılır ve nesne üzerindeki metin kendi öğesi olarak kalır.

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46MagicPrompt/tr.md)

---
**Source fingerprint (SHA-256):** `ff4445dcd86da8dad46ea7fb52a5bfa1b4303048203aaec5b20792a603dd38c5`
