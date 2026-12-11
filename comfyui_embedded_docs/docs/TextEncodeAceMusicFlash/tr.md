# ACE Music Flash Generate Music

Bir açıklama ve şarkı sözlerini ACE Music v1 Flash modeli için ses koşullandırmasına dönüştürür; metinden müzik token'ları oluşturur ve bu token'ların kaç saniyelik sesi kapsadığını bildirir. Koşullandırma ve döndürülen uzunluk örnekleme yolunu besler: boş latentin oluşturulan müzikle eşleşmesi için `seconds` çıktısını Empty ACE Music Flash Latent Audio düğümüne bağlayın.

## Girdiler

Bir `plan_mode` seçimi, düzenleme planının burada model tarafından mı yazılacağını yoksa sizin sağladığınız metinden mi alınacağını belirler.

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `plan_mode` | YAML planının nasıl üretileceği: `generate` dil modelinden plan yazmasını ister, `use supplied plan` sizin yazdığınız veya bağladığınız planı alır. | DYNAMIC_COMBO | Hayır | `"generate"`<br>`"use supplied plan"` |
| `clip` | Açıklamayı, şarkı sözlerini ve partisyonu tokenize eden ve oluşturulan müzik token'larını kodlayan ACE Music Flash CLIP modeli. | CLIP | Evet | Yok |
| `caption` | Oluşturulacak müziğin açıklaması; örneğin tür, ruh hali, enstrümanlar ve tempo. Çok satırlı girdi ve dinamik istemleri destekler. | STRING | Evet | Herhangi bir metin |
| `lyrics` | Söylenecek şarkı sözleri. Çok satırlı girdi ve dinamik istemleri destekler. | STRING | Evet | Herhangi bir metin |
| `duration` | Saniye cinsinden maksimum süre. Şarkı daha erken bitebilir (varsayılan: 30). | FLOAT | Evet | 0.08 ile 600 arası (adım: 0.04) |
| `seed` | Üretimi kontrol eden rastgele tohum (varsayılan: 0). | INT | Evet | 0 ile 18446744073709551615 arası |
| `use_abc` | ABC girdisi boşsa burada bir partisyon oluşturun (varsayılan: False). Gelişmiş ayar. | BOOLEAN | Evet | True<br>False |
| `abc` | Generate ABC düğümünü bağlayın, bir partisyon yapıştırın veya partisyonsuz müzik için boş bırakın (varsayılan: boş). | STRING | Hayır | Çok satırlı metin |
| `music_temperature` | Müzik aşaması için örnekleme sıcaklığı. Daha düşük değerler daha öngörülebilir müzik verir (varsayılan: 1.0). İsteğe bağlı gelişmiş ayar. | FLOAT | Hayır | 0.05 ile 2.0 arası (adım: 0.05) |
| `music_top_k` | Müzik aşamasında tutulan en yüksek olasılıklı token sayısı (varsayılan: 100). İsteğe bağlı gelişmiş ayar. | INT | Hayır | 1 ile 1000 arası |
| `music_top_p` | Müzik aşaması için çekirdek örnekleme olasılığı (varsayılan: 0.95). İsteğe bağlı gelişmiş ayar. | FLOAT | Hayır | 0.01 ile 1.0 arası (adım: 0.01) |
| `music_repetition_penalty` | Müzik aşamasında uygulanan tekrar cezası (varsayılan: 1.2). İsteğe bağlı gelişmiş ayar. | FLOAT | Hayır | 1.0 ile 2.0 arası (adım: 0.005) |
| `music_penalty_window` | Müzik aşamasında tekrar için kontrol edilen son token sayısı (varsayılan: 50). Sıfır cezayı devre dışı bırakır. İsteğe bağlı gelişmiş ayar. | INT | Hayır | 0 ile 100 arası |
| `abc_temperature` | Partisyon aşaması için örnekleme sıcaklığı; burada bir partisyon oluşturulduğunda kullanılır (varsayılan: 0.7). İsteğe bağlı gelişmiş ayar. | FLOAT | Hayır | 0.05 ile 2.0 arası (adım: 0.05) |
| `abc_top_k` | Partisyon aşamasında tutulan en yüksek olasılıklı token sayısı (varsayılan: 30). İsteğe bağlı gelişmiş ayar. | INT | Hayır | 1 ile 1000 arası |
| `abc_top_p` | Partisyon aşaması için çekirdek örnekleme olasılığı (varsayılan: 0.9). İsteğe bağlı gelişmiş ayar. | FLOAT | Hayır | 0.01 ile 1.0 arası (adım: 0.01) |
| `abc_repetition_penalty` | Partisyon aşamasında uygulanan tekrar cezası (varsayılan: 1.005). İsteğe bağlı gelişmiş ayar. | FLOAT | Hayır | 1.0 ile 2.0 arası (adım: 0.005) |
| `abc_penalty_window` | Partisyon aşamasında tekrar için kontrol edilen son token sayısı (varsayılan: 100). Sıfır cezayı devre dışı bırakır. İsteğe bağlı gelişmiş ayar. | INT | Hayır | 0 ile 100 arası |
| `loop_depth` | Her oluşturulan token için dil modelinin paylaşılan katmanlarından geçiş sayısı (varsayılan: 2). İsteğe bağlı gelişmiş ayar. | INT | Hayır | 1 ile 20 arası |

### Plan Oluşturma Girdileri

Bu girdiler, `plan_mode` değeri `generate` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `plan_temperature` | Plan aşaması için örnekleme sıcaklığı (varsayılan: 1.0). | FLOAT | Hayır | 0.05 ile 2.0 arası (adım: 0.05) |
| `plan_top_k` | Plan aşamasında tutulan en yüksek olasılıklı token sayısı (varsayılan: 30). | INT | Hayır | 1 ile 1000 arası |
| `plan_top_p` | Plan aşaması için çekirdek örnekleme olasılığı (varsayılan: 0.9). | FLOAT | Hayır | 0.01 ile 1.0 arası (adım: 0.01) |
| `plan_repetition_penalty` | Plan aşamasında uygulanan tekrar cezası (varsayılan: 1.0). | FLOAT | Hayır | 1.0 ile 2.0 arası (adım: 0.005) |
| `plan_penalty_window` | Plan aşamasında tekrar için kontrol edilen son token sayısı (varsayılan: 0). Sıfır cezayı devre dışı bırakır. | INT | Hayır | 0 ile 100 arası |

### Sağlanan Planı Kullanma Girdileri

Bu girdiler, `plan_mode` değeri `use supplied plan` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `plan` | Kullanılacak YAML planı. Bir plan yazın, ACE Music Flash Generate ABC düğümünün `plan` çıktısını bağlayın veya boş bırakın (varsayılan: boş). | STRING | Hayır | Çok satırlı metin |

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `CONDITIONING` | Model için oluşturulan müzik token'larını tutan ses koşullandırması. | CONDITIONING |
| `seconds` | Oluşturulan müziğin saniye cinsinden uzunluğu; oluşturulan ses kodu sayısından hesaplanır. | FLOAT |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextEncodeAceMusicFlash/tr.md)

---
**Source fingerprint (SHA-256):** `b72934d8d9dd08caa3164eaf55f7fa5ada32a63153797709b2530b9683d62b47`
