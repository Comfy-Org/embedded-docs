# Gemini Nano Banana 3

Bu düğüm, Comfy API aracılığıyla Google'ın Gemini Nano Banana 3 modeliyle görüntüler oluşturur veya düzenler. Yeni bir görüntü oluşturmak için bir metin istemi gönderin veya düzenlemek için en fazla 14 referans görüntüsü bağlayın. `resolution` girdisi, her biri kendi en-boy oranına sahip ön ayarlı bir çıktı boyutu (1K, 2K, 4K veya 8K) ya da özel bir piksel boyutu seçer.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `images` | Düzenlemek için isteğe bağlı referans görüntüleri, en fazla 14. Büyütülebilir yuva: `image_1` ile `image_14` arasını bağlayın. | IMAGE | Hayır | 0 ile 14 görsel arası |
| `prompt` | Oluşturulacak görüntüyü veya uygulanacak düzenlemeleri açıklayan metin istemi. Boş olmamalıdır. (varsayılan: boş) | STRING | Evet | N/A |
| `resolution` | Çıktı boyutu ön ayarı. `1K`, `2K`, `4K` ve `8K` her biri bir `aspect_ratio` girdisi sunar; `custom` ise `width` ve `height` sunar. (varsayılan: 1K) | DYNAMIC_COMBO | Evet | `"1K"`<br>`"2K"`<br>`"4K"`<br>`"8K"`<br>`"custom"` |
| `background` | Arka plan işleme. `transparent` alfa kanallı görüntüler döndürür; `auto` modelin karar vermesine izin verir. (varsayılan: auto) | COMBO | Evet | `"auto"`<br>`"opaque"`<br>`"transparent"` |
| `thinking_level` | Modelin yanıtlamadan önce kullandığı düşünme düzeyi. (varsayılan: MEDIUM) | COMBO | Evet | `"MINIMAL"`<br>`"MEDIUM"`<br>`"HIGH"` |
| `seed` | Model `seed` değerini yok sayar. Aynı girdilerle düğümü yeniden çalıştırmak için değiştirin. (varsayılan: 42) | INT | Evet | 0 ile 18446744073709551615 arası |
| `response_modalities` | Yanıt biçimini belirler. `IMAGE` yalnızca görüntüleri döndürür; `IMAGE+TEXT` görüntüleri ve bir metin yanıtı döndürür. Gelişmiş parametre. | COMBO | Evet | `"IMAGE"`<br>`"IMAGE+TEXT"` |
| `system_prompt` | Modelin davranışını yönlendiren temel talimatlar. Varsayılan olarak her zaman bir görüntü üreten yerleşik bir istem kullanılır. Gelişmiş parametre. | STRING | Hayır | N/A |

### Ön Ayarlı Çözünürlük Girdileri (1K, 2K, 4K, 8K)

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `aspect_ratio` | Çıktı en-boy oranı. `auto`, modelin seçmesine izin verir; 2K ve üzeri çözünürlüklerde girdi görüntüleri varsa, bu oran listede olduğunda ilk görüntünün oranını kullanır, aksi takdirde çıktı girdinin şeklini izler. (varsayılan: auto) | COMBO | Evet | `"auto"`<br>`"1:1"`<br>`"2:3"`<br>`"3:2"`<br>`"3:4"`<br>`"4:3"`<br>`"4:5"`<br>`"5:4"`<br>`"9:16"`<br>`"16:9"`<br>`"21:9"`<br>`"1:4"`<br>`"4:1"`<br>`"1:8"`<br>`"8:1"` |

### Özel Çözünürlük Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `width` | Piksel cinsinden çıktı genişliği. (varsayılan: 1536) | INT | Evet | 512 ile 5632 arası (adım 32) |
| `height` | Piksel cinsinden çıktı yüksekliği. (varsayılan: 1024) | INT | Evet | 512 ile 5632 arası (adım 32) |

**Not:** `custom` çözünürlüğünde, genişlik × yükseklik 2048 × 2048 pikseli aşmamalıdır ve en-boy oranı 8:1'i aşmamalıdır. Bu sınırlardan herhangi birini aşan boyutlar hata verir.

**Not:** `images` girdisine en fazla 14 referans görüntüsü bağlanabilir; bu sınırın aşılması hata verir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `images` | Oluşturulan veya düzenlenen görüntü ya da görüntüler. Aynı boyuttaki görüntüler tek bir toplu iş olarak çıkar; boyutlar farklı olduğunda, her görüntü ayrı ayrı çıkar ve sonraki düğümler her görüntü için bir kez çalışır. | IMAGE |
| `text` | Model tarafından döndürülen metin. Metin döndürülmediğinde boştur, örneğin `response_modalities` `IMAGE` olarak ayarlandığında. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiNanoBanana3/tr.md)

---
**Source fingerprint (SHA-256):** `4d2036730548cc9c0cdd6d57a3db491c3efabb4884e2db0af33bc72cb3ab36c4`
