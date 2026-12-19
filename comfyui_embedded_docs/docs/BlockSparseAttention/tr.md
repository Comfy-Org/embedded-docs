# Model Seyrek Dikkat

**Block Sparse Attention** düğümü, bir modeli, dikkat katmanları girdinin tamamına tek seferde odaklanmak yerine yalnızca en ilgili kısımlarına odaklanacak şekilde değiştirir; bu da uzun diziler için gereken hesaplama işini azaltır. Tasarruf dizi uzunluğuyla büyür, çünkü kısa diziler normal (yoğun) dikkatte genellikle daha hızlıdır.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model` | Yamalanacak model. | MODEL | Evet | Yok |
| `selection` | Tam token düzeyinde dikkat için anahtar bloklarını seçmede kullanılan yöntem (`method` olarak görüntülenir). <br>`spark-attn`: Spark-Attn (arXiv:2611.24256) eğitim gerektirmez; her dikkat başlığının token'larını yeniden gruplar, böylece her blok benzer anahtarlar tutar; anahtar bloklarının sabit bir yüzdesini tam olarak korur ve geri kalanını sorgu satırı başına özetler.<br>`sol-attn`: Sparsifying Online Attention, her dikkat başlığı ve sorgu bloğu için eğitim gerektirmeyen uyarlanabilir bir eşik kullanır.<br>`sla`: Sparse-Linear Attention, en yüksek puanlı anahtar bloklarının sabit bir yüzdesini korur; yalnızca bu desen için eğitilmiş model ağırlıklarıyla kullanın.<br>`vsa`: Video Sparse Attention (FastVideo) 3B video döşemesi ve öğrenilmiş kaba bir dikkat dalı kullanır; FastH3 gibi VSA ile eğitilmiş model ağırlıkları gerektirir. | DYNAMIC_COMBO | Evet | `"spark-attn"`<br>`"sol-attn"`<br>`"sla"`<br>`"vsa"` |
| `start_percent` | Seyrek dikkatin başladığı yüzde noktası. Bu noktadan önce dikkat yoğun kalır. Varsayılan: 0.0. | FLOAT | Hayır | en az: 0.0, en çok: 1.0, adım: 0.01 |
| `end_percent` | Seyrek dikkatin sona erdiği yüzde noktası. Bu noktadan sonra dikkat yoğun moda döner. Varsayılan: 1.0. | FLOAT | Hayır | en az: 0.0, en çok: 1.0, adım: 0.01 |
| `dense_blocks` | Her zaman yoğun çalışan Transformer blokları, ör. '0, 1, 47-49'. Varsayılan: "" (boş). Gelişmiş girdi. | STRING | Hayır | Varsayılan: "" |
| `min_tokens` | Bundan kısa diziler yoğun kalır. Varsayılan: 12288. Gelişmiş girdi. | INT | Hayır | en az: 0, en çok: 1048576, adım: 512 |
| `extra_tokens` | Her sorgu bloğunun seçili bloklarının ötesinde dikkat ettiği ek en yüksek puanlı token'lar. Daha fazla dikkat süresi için yoğuna daha yakın; 256 önerilir, 0 devre dışı bırakır. sol-attn ve sla tarafından kullanılır; spark-attn ve vsa tarafından yok sayılır. Varsayılan: 256. Gelişmiş girdi. | INT | Hayır | en az: 0, en çok: 256, adım: 64 |
| `sink_conditioning` | Yalnızca MiniMax-H3. `exact_kv`: her sorgu, paketlenmiş metin/ses/referans satırlarına tam olarak dikkat eder (yaklaşık %3 maliyet). `exact_kv_and_rows`: ek olarak hedef ses sorgu satırlarını yoğun çalıştırır (oluşturulan sesi bozulmadan korur); spark-attn ile her koşullandırma satırını. `text_and_audio`: yalnızca metin ve ses için `exact_kv_and_rows` gibi davranır; böylece referans görüntüler/videolar ve kılavuz kareleri hedef video ile birlikte seyrekleşir (büyük referanslarda daha hızlı). `off` bu davranışı devre dışı bırakır. Varsayılan: "exact_kv_and_rows". Gelişmiş girdi. | COMBO | Hayır | `"exact_kv"`<br>`"exact_kv_and_rows"`<br>`"text_and_audio"`<br>`"off"` |
| `verbose` | Her dikkat biçiminin seyrek dikkat kullanıp kullanmadığını veya neden yoğun kaldığını günlüğe kaydeder. Varsayılan: False. Gelişmiş girdi. | BOOLEAN | Hayır | Varsayılan: False |

### spark-attn Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `keep_percent` | Her sorgu bloğunun tam olarak koruduğu anahtar bloklarının yüzdesi; diğer her blok, her sorgu satırına ağırlıklı tek bir özet anahtar olarak ulaşır. Daha yüksek değer yoğuna daha yakındır. Varsayılan: 20.0. | FLOAT | Hayır | en az: 0.5, en çok: 95.0, adım: 0.5 |

### sol-attn Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `tau` | Puan dağılımı sigmalarında eşik. Daha yüksek değer daha seyrektir: 1.0, anahtar bloklarının yaklaşık %16'sını tam tutar; 1.5 yaklaşık %7'sini; 2.0 yaklaşık %2.7'sini. Varsayılan: 1.3. | FLOAT | Hayır | en az: 0.0, en çok: 4.0, adım: 0.05 |

### sla Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `keep_percent` | Her sorgu bloğunun tam olarak koruduğu anahtar bloklarının yüzdesi (sink'ler ve köşegen bunun üzerine eklenir). Seçim, SLA tarzı LoRA'ların karşı damıtıldığı seçimdir; böyle bir LoRA olmadan daha yüksek değer yoğuna daha yakındır. Varsayılan: 10.0. | FLOAT | Hayır | en az: 0.5, en çok: 95.0, adım: 0.5 |

### vsa Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `keep_percent` | Her sorgu döşemesinin koruduğu video döşemelerinin yüzdesi; FastH3-VSA gibi VSA ile eğitilmiş kontrol noktaları 10 kullanır. Mevcut olduğunda kaba dal için modelin `to_gate_compress` katmanlarını kullanır. Varsayılan: 10.0. | FLOAT | Hayır | en az: 0.5, en çok: 95.0, adım: 0.5 |

**Not:** Arayüzde yalnızca o anda seçili yönteme ait parametreler gösterilir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `model` | Blok seyrek dikkat uygulanmış model. | MODEL |

## Kısıtlar ve Sınırlamalar

- `min_tokens` değerinden kısa diziler, `dense_blocks` içinde listelenen bloklar, `start_percent` ile `end_percent` aralığının dışındaki örnekleme adımları ve Kesintisiz Döşeme etkin olan çalıştırmalar, Model Attention Backend düğümü tarafından seçilen yoğun model dikkat arka ucuna geri döner.
- `spark-attn` veya `vsa` yöntemi seçildiğinde `extra_tokens` yok sayılır: spark-attn bu token'ları seçilmemiş blokların satır başına özetiyle değiştirir ve VSA ağırlıkları kendi seyrek desenlerine göre eğitilmiştir. VSA için bir ileti günlüğe kaydedilir.
- `vsa` yöntemi bir MiniMax-H3 veya PAN2 modeli gerektirir; başka herhangi bir model hata verir. Modelde `to_gate_compress` katmanları yoksa ince aşama kaba dal olmadan çalışır ve bir uyarı günlüğe kaydedilir.
- Blok indekslerini bildirmeyen modellerde `dense_blocks` yok sayılır; `verbose` etkinleştirildiğinde bu durum günlüğe not edilir.
- `sink_conditioning` yalnızca geçerli dizi uzunluğuyla eşleşen bir düzen bildiren MiniMax-H3 modelleri için geçerlidir.

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/BlockSparseAttention/tr.md)

---
**Source fingerprint (SHA-256):** `d105853ea084935d0086a0976b7c49b19d9b92243fcb24e39c9a89cb187f1bcf`
