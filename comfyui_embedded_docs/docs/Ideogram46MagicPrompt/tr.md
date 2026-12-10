# Ideogram 4.6 Magic Prompt

Ideogram 4.6 Magic Prompt düğümü, kısa bir istemi Ideogram 4.6'nın okuduğu yapılandırılmış JSON başlığına genişletir ve magic prompt LoRA'sını eğitildiği şekilde yönlendirir. Bunun yerine bir düzenleme talimatı başlığı yazmak için referans görüntüleri bağlayın; düzenlenen görüntü ilk görüntüdür. Başlık, LoRA olmadan çalışan bir metin kodlayıcısı için tek satırlık bir JSON dizesi olarak döndürülür.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `clip` | Qwen3-VL-8B'ye magic prompt LoRA'sı uygulanmış. Başlığı, LoRA olmadan metin kodlayıcı ile kodlayın. | CLIP | Evet | N/A |
| `istem` | Genişletilecek kısa istem veya referans görüntüler bağlandığında düzenleme isteği. Çok satırlı girişi ve dinamik istemleri destekler. | STRING | Evet | Herhangi bir metin |
| `genişlik` | Çıktı genişliği. Yalnızca en-boy oranı kullanılır ve yalnızca `genişlik` ile `yükseklik` birlikte ayarlanmışsa ve referans görüntü bağlı değilse. İki değerden biri eksikse başlık geçişi çerçevelemeyi kendisi seçer ve verilen değer yok sayılır. | INT | Hayır | 16 ile 16384 arası (adım: 16) |
| `yükseklik` | Çıktı yüksekliği. Yalnızca en-boy oranı kullanılır ve yalnızca `genişlik` ile `yükseklik` birlikte ayarlanmışsa ve referans görüntü bağlı değilse. | INT | Hayır | 16 ile 16384 arası (adım: 16) |
| `tohum` | Başlığı örneklemek için kullanılan tohum (varsayılan: 0). | INT | Evet | 0 ile 18446744073709551615 arası |
| `max_length` | Başlık geçişi başına oluşturulan maksimum token sayısı (varsayılan: 2048). Gelişmiş girdi. | INT | Evet | 1 ile 32768 arası |
| `sıcaklık` | Örnekleme sıcaklığı; 0 açgözlü kod çözme kullanır (varsayılan: 0.7). Varsayılanlar LoRA'nın örnekleme ayarlarıdır. Gelişmiş girdi. | FLOAT | Evet | 0.0 ile 2.0 arası (adım: 0.01) |
| `top_k` | Top-k örnekleme kesme değeri (varsayılan: 20). Gelişmiş girdi. | INT | Evet | 0 ile 1000 arası |
| `top_p` | Top-p örnekleme kesme değeri (varsayılan: 0.8). Gelişmiş girdi. | FLOAT | Evet | 0.0 ile 1.0 arası (adım: 0.01) |
| `görüntüler` | Büyütülebilir referans görüntü yuvaları, en fazla 50; ilki düzenlenen görüntüdür ve sıra ReferenceLatent zinciriyle eşleşir. Bir yuva bir görüntü grubu barındırabilir ve gruptaki her görüntü ayrı bir referans sayılır. | AUTOGROW | Hayır | 0 ile 50 yuva arası |

**Not:** `genişlik` ve `yükseklik` değerlerinin en-boy oranı en düşük terimlere indirgenir ve LoRA'nın eğitildiği aralık olan 1:6 ile 6:1 arasına sıkıştırılır. Referans görüntü olmadan düğüm modelden iki kez ister: bir kez istenen en-boy oranında yapılandırılmış bir özet için, ardından JSON başlığı için, böylece `max_length` her geçiş için geçerlidir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `caption` | Tek satırlık dize olarak yapılandırılmış JSON başlığı. Referans görüntü yoksa genellikle `high_level_description` ve `compositional_deconstruction` içerir; referans görüntü varsa genellikle değişiklik ve aynı kalma listeleriyle birlikte `instruction_caption` içerir. Döndürülen JSON doğrulanmaz, bu yüzden bu alanlar veya listeler eksik olabilir. | STRING |

## Kısıtlamalar ve Sınırlamalar

- Model geçerli JSON döndürmediğinde düğüm bir hata verir. Başka bir tohum seçin veya `max_length` değerini artırın.
- Referans görüntülerle, modelin bildirdiği hedef tuval oranı okunmaz: çıktı boyutu latentten gelir.
- Nesne üzerindeki metin kendi öğesi olarak kalır. Metinden görüntüye başlığında düğüm üst düzey `aspect_ratio` alanını ve her öğenin `bbox` alanını kaldırır, referans görüntü varken komut listeleri yalnızca `type` ve `desc` girdilerini korur. Modelin döndürdüğü diğer alanlar korunur.

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46MagicPrompt/tr.md)

---
**Source fingerprint (SHA-256):** `ff4445dcd86da8dad46ea7fb52a5bfa1b4303048203aaec5b20792a603dd38c5`
