# ACE Music Flash Generate ABC

Bir açıklama ve şarkı sözlerinden ABC notasyonunda bir şarkı notası ile düzenlemeyi açıklayan bir YAML planı oluşturur. Nota ve plan düzenlenebilir metin olarak döndürülür; böylece herhangi bir şey oluşturulmadan önce bunları okuyabilir, düzeltebilir veya yeniden yazabilirsiniz ve her ikisi de ACE Music Flash Generate Music düğümüne bağlanabilir. Kendi planınızı sağlamadığınız sürece ACE Music v1 Flash dil modeli her ikisini de yazar; kendi planınızı sağlarsanız yalnızca nota oluşturulur.

## Girdiler

Bir `plan_mode` seçmek, planın burada model tarafından mı yazılacağını yoksa sağladığınız metinden mi alınacağını belirler.

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|----------|--------|
| `plan_mode` | YAML planının nasıl üretileceği: `generate` dil modelinden plan yazmasını ister, `use supplied plan` ise sizin yazdığınız veya bağladığınız planı alır. | DYNAMIC_COMBO | Hayır | `"generate"`<br>`"use supplied plan"` |
| `clip` | Açıklamayı ve şarkı sözlerini tokenize eden ve üretilen notayı ve planı çözen ACE Music Flash CLIP modeli. | CLIP | Evet | N/A |
| `caption` | Yazılacak müziğin açıklaması; örneğin tür, ruh hali, enstrümanlar ve tempo. Çok satırlı girişi ve dinamik istemleri destekler. | STRING | Evet | Herhangi bir metin |
| `lyrics` | Müziğe uyarlanacak şarkı sözleri. Çok satırlı girişi ve dinamik istemleri destekler. | STRING | Evet | Herhangi bir metin |
| `duration` | Plana yazılan saniye cinsinden süre (varsayılan: 30). Oluşturulan şarkı, ACE Music Flash Generate Music düğümünün `duration` girdisini izler; bu nedenle bu değerden daha erken bitebilir. | FLOAT | Evet | 0.08 ile 600 arası (adım: 0.04) |
| `seed` | Üretimi kontrol eden rastgele tohum (varsayılan: 0). | INT | Evet | 0 ile 18446744073709551615 arası |
| `max_abc_tokens` | Oluşturulan ABC notasındaki maksimum token sayısı (varsayılan: 8192). Gelişmiş ayar. | INT | Evet | 1 ile 8192 arası |
| `abc_temperature` | Nota aşaması için örnekleme sıcaklığı. Daha düşük değerler daha öngörülebilir bir nota verir (varsayılan: 0.7). İsteğe bağlı gelişmiş ayar. | FLOAT | Hayır | 0.05 ile 2.0 arası (adım: 0.05) |
| `abc_top_k` | Nota aşaması tarafından tutulan en yüksek olasılıklı token sayısı (varsayılan: 30). İsteğe bağlı gelişmiş ayar. | INT | Hayır | 1 ile 1000 arası |
| `abc_top_p` | Nota aşaması için çekirdek örnekleme olasılığı (varsayılan: 0.9). İsteğe bağlı gelişmiş ayar. | FLOAT | Hayır | 0.01 ile 1.0 arası (adım: 0.01) |
| `abc_repetition_penalty` | Nota aşaması tarafından uygulanan tekrar cezası (varsayılan: 1.005). İsteğe bağlı gelişmiş ayar. | FLOAT | Hayır | 1.0 ile 2.0 arası (adım: 0.005) |
| `abc_penalty_window` | Nota aşamasında tekrar açısından kontrol edilen son token sayısı (varsayılan: 100). Sıfır cezayı devre dışı bırakır. İsteğe bağlı gelişmiş ayar. | INT | Hayır | 0 ile 100 arası |
| `loop_depth` | Üretilen her token için dil modelinin paylaşılan katmanlarından geçiş sayısı (varsayılan: 2). İsteğe bağlı gelişmiş ayar. | INT | Hayır | 1 ile 20 arası |

### Plan Üretme Girdileri

Bu girdiler `plan_mode` değeri `generate` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|----------|--------|
| `plan_temperature` | Plan aşaması için örnekleme sıcaklığı (varsayılan: 1.0). | FLOAT | Hayır | 0.05 ile 2.0 arası (adım: 0.05) |
| `plan_top_k` | Plan aşaması tarafından tutulan en yüksek olasılıklı token sayısı (varsayılan: 30). | INT | Hayır | 1 ile 1000 arası |
| `plan_top_p` | Plan aşaması için çekirdek örnekleme olasılığı (varsayılan: 0.9). | FLOAT | Hayır | 0.01 ile 1.0 arası (adım: 0.01) |
| `plan_repetition_penalty` | Plan aşaması tarafından uygulanan tekrar cezası (varsayılan: 1.0). | FLOAT | Hayır | 1.0 ile 2.0 arası (adım: 0.005) |
| `plan_penalty_window` | Plan aşamasında tekrar açısından kontrol edilen son token sayısı (varsayılan: 0). Sıfır cezayı devre dışı bırakır. | INT | Hayır | 0 ile 100 arası |

### Sağlanan Planı Kullanma Girdileri

Bu girdiler `plan_mode` değeri `use supplied plan` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|----------|--------|
| `plan` | Kullanılacak YAML planı. Belge sonu işaretçisi (`...`) olmadan blok tarzı YAML olarak yazın; çünkü `duration:` satırı eklendiğinde tek satırlık akış eşlemesi veya sondaki `...` başarısız olur. Alternatif olarak ayrı bir ACE Music Flash Generate ABC düğümünün `plan` çıktısını bağlayın; çünkü bu düğümün kendi çıktısını bağlamak bir bağımlılık döngüsü oluşturur. Boş bırakırsanız model bunun yerine bir plan yazar. `duration` girdisi plandaki tüm `duration:` satırlarının yerini alır (varsayılan: boş). | STRING | Hayır | Çok satırlı metin |

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-----------|----------|-----------|
| `abc` | ABC notasyonunda oluşturulan nota. Düzenleyin veya ACE Music Flash Generate Music düğümünün `abc` girdisine bağlayın. | STRING |
| `plan` | Şarkı için kullanılan plan; `duration:` satırı bu düğümün `duration` değerine ayarlanmıştır. `generate` modunda veya sağlanan plan boş olduğunda dil modeli planı yazar; aksi takdirde sağladığınız plan kullanılır. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/AceMusicFlashGenerateABC/tr.md)

---
**Source fingerprint (SHA-256):** `e52c05757240d38b2947657c345bb151a6a2b29c421aca04d5150792c7ad64ea`
