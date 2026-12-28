# Anthropic Claude

Anthropic'in Claude modellerinden metin yanıtları oluşturun. Bir metin prompt'u ve isteğe bağlı olarak çok modlu bağlam için bir veya daha fazla görsel sağlayın; düğüm, modelin oluşturduğu metin yanıtını döndürür.

## Girdiler

Girdiler ortak ayarlar, bir model seçildiğinde görünen modele özgü ayarlar ve isteğe bağlı referans görselleri olarak gruplanır.

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model` | Yanıtı oluşturmak için kullanılan Claude modeli. Bir model seçmek, aşağıda modele özgü ayarları görünür kılar. | DYNAMIC_COMBO | Evet | `"Opus 5.6"`<br>`"Opus 5.5"`<br>`"Opus 5"`<br>`"Opus 4.8"`<br>`"Fable 5.2"`<br>`"Fable 5.1"`<br>`"Fable 5"`<br>`"Sonnet 5.6"`<br>`"Sonnet 5.5"`<br>`"Sonnet 5"`<br>`"Opus 4.7"`<br>`"Opus 4.6"`<br>`"Sonnet 4.6"`<br>`"Haiku 4.5"` |
| `istem` | Modele metin girdisi. (varsayılan: boş dize) | STRING | Evet | Yok |
| `tohum` | Seed, düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. (varsayılan: 0) | INT | Evet | 0 ile 2147483647 arası |
| `sistem_istemi` | Modelin davranışını belirleyen temel talimatlar. (varsayılan: boş dize) | STRING | Hayır | Yok |

### Opus 5.6, Opus 5.5, Opus 5, Fable 5.2, Fable 5.1, Fable 5 ve Sonnet 5.6 Girdileri

Bu yedi model aynı ayarları paylaşır. Bir sıcaklık ayarı sunmazlar ve akıl yürütme her zaman etkindir.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `max_tokens` | Oluşturulacak maksimum token sayısı (etkin olduğunda akıl yürütme token'larını içerir). (varsayılan: 32768) | INT | Evet | 1024 ile 64000 arası (Opus 5.6, Opus 5.5, Sonnet 5.6)<br>8192 ile 64000 arası (Fable 5.2)<br>4096 ile 64000 arası (Opus 5, Fable 5.1, Fable 5) |
| `reasoning_effort` | Genişletilmiş düşünme çabası. Bu model için akıl yürütme her zaman etkindir. (varsayılan: "high") | COMBO | Evet | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"`<br>`"max"` |

### Opus 4.8, Sonnet 5.5 ve Sonnet 5 Girdileri

Bu üç model aynı ayarları paylaşır. Bir sıcaklık ayarı sunmazlar.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `max_tokens` | Oluşturulacak maksimum token sayısı (etkin olduğunda akıl yürütme token'larını içerir). (varsayılan: 32768) | INT | Evet | 1024 ile 64000 arası (Sonnet 5.5)<br>4096 ile 64000 arası (Opus 4.8, Sonnet 5) |
| `reasoning_effort` | Genişletilmiş düşünme çabası. `"off"` akıl yürütmeyi devre dışı bırakır. (varsayılan: "off") | COMBO | Evet | `"off"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"`<br>`"max"` |

### Opus 4.7, Opus 4.6 ve Sonnet 4.6 Girdileri

Bu üç model aynı ayarları paylaşır.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `max_tokens` | Oluşturulacak maksimum token sayısı (etkin olduğunda akıl yürütme token'larını içerir). (varsayılan: 32768) | INT | Evet | 4096 ile 64000 arası |
| `temperature` | Rastgeleliği kontrol eder. 0.0 deterministiktir, 1.0 en rastgele değerdir. Opus 4.7 ve `reasoning_effort` ayarlandığında herhangi bir model için yok sayılır. (varsayılan: 1.0) | FLOAT | Evet | 0.0 ile 1.0 arası (adım: 0.01) |
| `reasoning_effort` | Genişletilmiş düşünme çabası. `"off"` akıl yürütmeyi devre dışı bırakır. (varsayılan: "off") | COMBO | Evet | `"off"`<br>`"low"`<br>`"medium"`<br>`"high"` |

`reasoning_effort`, üç modelin tümünde `"off"`, `"low"`, `"medium"` ve `"high"` değerlerini sunar. Opus 4.7, Opus 4.6 ve Sonnet 4.6 ek olarak `"max"` değerini kabul eder; Opus 4.7 ayrıca `"xhigh"` değerini de kabul eder.

### Haiku 4.5 Girdileri

Bu model bir `reasoning_effort` ayarı sunmaz.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `max_tokens` | Oluşturulacak maksimum token sayısı (etkin olduğunda akıl yürütme token'larını içerir). (varsayılan: 32768) | INT | Evet | 4096 ile 64000 arası |
| `temperature` | Rastgeleliği kontrol eder. 0.0 deterministiktir, 1.0 en rastgele değerdir. Opus 4.7 ve `reasoning_effort` ayarlandığında herhangi bir model için yok sayılır. (varsayılan: 1.0) | FLOAT | Evet | 0.0 ile 1.0 arası (adım: 0.01) |

### Referans Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `görseller` | Model için bağlam olarak kullanılacak isteğe bağlı görsel(ler). En fazla 20 görsel. Büyütülebilir yuva: 1 ile 20 öğe bağlayın (`image_1` ... `image_20`). | IMAGE | Hayır | 0 ile 20 görsel arası |

### Parametre Kısıtlamaları

- **Görsel sınırı:** İstek başına en fazla 20 görsel sağlanabilir. 20'den fazla görsel bağlamak bir hata oluşturur.
- **Prompt gerekli:** Prompt en az bir boşluk olmayan karakter içermelidir. Boş bir prompt doğrulama hatası oluşturur.
- **Prompt uzunluğu:** Prompt 500.000 karakterle, `system_prompt` ise 100.000 karakterle sınırlıdır; Haiku 4.5'te sınırlar 100.000 ve 20.000'dir.
- **Sıcaklık işleme:** Düşünme etkin olduğunda Anthropic API, temperature değerinin ayarlanmamış olmasını gerektirir (varsayılan olarak 1.0'dır). Opus 5.6, Opus 5.5, Opus 5, Opus 4.8, Fable 5.2, Fable 5.1, Fable 5, Sonnet 5.6, Sonnet 5.5 ve Sonnet 5 bir sıcaklık ayarı sunmaz. Opus 4.7 `temperature` değerini yok sayar ve `reasoning_effort` değeri `"off"` dışında bir şeye ayarlanmış herhangi bir model de bunu yok sayar.
- **Akıl yürütme/düşünme davranışı:** `reasoning_effort` ayarı, düşünmenin etkin olup olmadığını kontrol eder. Opus 5.6, Opus 5.5, Opus 5, Fable 5.2, Fable 5.1, Fable 5 ve Sonnet 5.6'da akıl yürütme her zaman etkindir. Haiku 4.5 akıl yürütmeyi desteklemez. Düşünme etkin olduğunda düğüm uyarlanabilir düşünme kullanır; böylece Anthropic istenen çaba için akıl yürütme bütçesini seçer. Sonnet 5.5'te `reasoning_effort` değeri `"off"` olduğunda istek, devre dışı düşünme yerine `between_tools` düşünmesini kullanır; bu nedenle yanıt yine de akıl yürütme içermez.
- **Maksimum token minimumu:** `max_tokens`, Opus 5.6, Opus 5.5, Sonnet 5.6 ve Sonnet 5.5'te 1024'ten, Fable 5.2'de 8192'den ve diğer tüm modellerde 4096'dan itibaren değerleri kabul eder.
- **Güvenlik reddi:** Claude güvenlik nedenleriyle isteği yanıtlamayı reddederse, düğüm prompt'u yeniden ifade etmenizi veya farklı bir model denemenizi isteyen bir hata oluşturur.
- **Çıktı metni:** Düşünme ve akıl yürütme blokları çıktıya dahil edilmez; yalnızca oluşturulan metin döndürülür.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `output` | Claude modelinden oluşturulan metin yanıtı. Düşünme/akıl yürütme blokları dahil edilmez. Metin oluşturulmazsa "Empty response from Claude model." döndürür. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ClaudeNode/tr.md)

---
**Source fingerprint (SHA-256):** `935ff27baacfd0c12f25d6f44d50c106feeb6b2c3c84977d560f645360aea624`
