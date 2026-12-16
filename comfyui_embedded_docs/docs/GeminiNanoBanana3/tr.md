# Gemini Nano Banana 3

Bu düğüm, Comfy API aracılığıyla Google'ın Gemini Nano Banana 3 modeliyle görüntü oluşturur veya düzenler. Yeni bir görüntü oluşturmak için bir metin istemi gönderin veya düzenlemek için en fazla 14 referans görüntü ve isteğe bağlı bir maske bağlayın. `resolution` girdisi, her biri kendi en boy oranına sahip bir ön ayar çıktı boyutu (1K, 2K, 4K veya 8K) ya da özel bir piksel boyutu seçer.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `görüntüler` | Düzenlenecek isteğe bağlı referans görüntüler, en fazla 14. Genişletilebilir yuva: `image_1` ile `image_14` arasını bağlayın. | IMAGE | Hayır | 0 ile 14 görsel arası |
| `mask` | Gölgeler dahil olmak üzere görüntü 1'de değişmesi gerekenleri beyazla boyayın ve yalnızca bu değişikliği açıklayın. %50'nin üzerindeki gri beyaz sayılır; bu nedenle yumuşak kenarların etkisi olmaz ve düzenleme kenarın biraz ötesine karışabilir. Çıktı, görüntü 1'in boyutunu korur; gerekirse 512 x 512 ile 2048 x 2048 aralığına yeniden boyutlandırılır; `resolution` yok sayılır. | MASK | Hayır | - |
| `istem` | Oluşturulacak görüntüyü veya uygulanacak düzenlemeleri açıklayan metin istemi. Boş olmamalıdır. (varsayılan: boş) | STRING | Evet | Yok |
| `çözünürlük` | Çıktı boyutu ön ayarı. `1K`, `2K`, `4K` ve `8K` her biri bir `aspect_ratio` girdisi sunar; `custom` ise `width` ve `height` girdilerini sunar. (varsayılan: 1K) | DYNAMIC_COMBO | Evet | `"1K"`<br>`"2K"`<br>`"4K"`<br>`"8K"`<br>`"custom"` |
| `arka plan` | Arka plan işleme. `transparent` alfa kanallı görüntüler döndürür; `auto` modelin karar vermesini sağlar. (varsayılan: auto) | COMBO | Evet | `"auto"`<br>`"opaque"`<br>`"transparent"` |
| `düşünme_düzeyi` | Modelin yanıtlamadan önce kullandığı düşünme düzeyi. (varsayılan: MEDIUM) | COMBO | Evet | `"MINIMAL"`<br>`"MEDIUM"`<br>`"HIGH"` |
| `tohum` | Model `seed` değerini yok sayar. Aynı girdilerle düğümü yeniden çalıştırmak için değiştirin. (varsayılan: 42) | INT | Evet | 0 ile 18446744073709551615 arası |
| `yanıt_modaliteleri` | Yanıt biçimini belirler. `IMAGE` yalnızca görüntüleri döndürür; `IMAGE+TEXT` görüntüleri ve bir metin yanıtı döndürür. Gelişmiş parametre. | COMBO | Evet | `"IMAGE"`<br>`"IMAGE+TEXT"` |
| `sistem_istemi` | Modelin davranışını belirleyen temel talimatlar. Her zaman bir görüntü üreten yerleşik bir isteme varsayılan olarak ayarlanır. Maskeyle gönderilmez: Google'ın maske düzenlemeleri sistem istemini kabul etmez. Gelişmiş parametre. | STRING | Hayır | Yok |
| `input_detail` | Modelin her girdi görüntüsünden ne kadar ayrıntı okuduğu. Sonuçları nadiren değiştirir; daha yüksek düzeyler biraz daha maliyetlidir. `auto`, Google'ın varsayılanını (`high`) kullanır. Maskeyle, görüntü 1 her zaman varsayılanı kullanır. (varsayılan: `"auto"`) | COMBO | Hayır | `"auto"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"ultra_high"` |

### Ön Ayarlı Çözünürlük Girdileri (1K, 2K, 4K, 8K)

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `aspect_ratio` | Çıktı en boy oranı. `auto`, modelin seçmesini sağlar; 2K ve üzerinde girdi görüntüleri olduğunda, bu oran listede yer alıyorsa ilk görüntünün oranını kullanır; aksi takdirde çıktı girdinin şeklini izler. (varsayılan: auto) | COMBO | Evet | `"auto"`<br>`"1:1"`<br>`"2:3"`<br>`"3:2"`<br>`"3:4"`<br>`"4:3"`<br>`"4:5"`<br>`"5:4"`<br>`"9:16"`<br>`"16:9"`<br>`"21:9"`<br>`"1:4"`<br>`"4:1"`<br>`"1:8"`<br>`"8:1"` |

### Özel Çözünürlük Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `width` | Piksel cinsinden çıktı genişliği. (varsayılan: 1536) | INT | Evet | 512 ile 5632 arası (adım 32) |
| `height` | Piksel cinsinden çıktı yüksekliği. (varsayılan: 1024) | INT | Evet | 512 ile 5632 arası (adım 32) |

**Not:** `custom` çözünürlükte, genişlik × yükseklik 2048 × 2048 pikseli aşmamalıdır ve en boy oranı 8:1'i aşmamalıdır. Bu sınırlardan herhangi birini aşan boyutlar hata verir.

**Not:** `images` girdisine en fazla 14 referans görüntüsü bağlanabilir; bu sınırın aşılması hata verir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `görüntüler` | Oluşturulan veya düzenlenen görüntü ya da görüntüler. Aynı boyuttaki görüntüler tek bir toplu iş olarak çıkar; boyutlar farklı olduğunda her görüntü ayrı ayrı çıkar ve sonraki düğümler her görüntü için bir kez çalışır. | IMAGE |
| `metin` | Model tarafından döndürülen metin. Örneğin `response_modalities` `IMAGE` olarak ayarlandığında olduğu gibi, metin döndürülmediğinde boştur. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiNanoBanana3/tr.md)

---
**Source fingerprint (SHA-256):** `3600c4450625dc3daae922ad6431267389772269441e08307e62b374fc4cfe0c`
