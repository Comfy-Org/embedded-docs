# ByteDance Seedance 2.0 İlk-Son-Kareden Videoya

Bu düğüm, ByteDance Seedance modellerini kullanarak zorunlu bir ilk kare görüntüsünden ve isteğe bağlı bir son kare görüntüsünden video oluşturur. Videoyu bir metin istemiyle tarif edersiniz; ilk kare videonun başlangıcını, son kare ise bitişini yönlendirir. Seedance 2.6, Seedance 2.5 ve Seedance 2.0 ailesini (Seedance 2.0, Seedance 2.0 Fast ve Seedance 2.0 Mini) destekler. `Seedance 2.5 Draft` modeli seçildiğinde bunun yerine hızlı bir 480p önizleme oluşturulur; ortaya çıkan `draft_task_id` değerini ByteDance Seedance 2.5 Draft to Final Video düğümüne bağlayarak 1080p veya 4k nihai videoyu oluşturun.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model` | En yeni model için Seedance 2.6, 30 saniyeye kadar 720p'den 4k'ya videolar; 30 saniyeye kadar 480p'den 4k'ya videolar için Seedance 2.5; `draft_task_id` çıktısı ByteDance Seedance 2.5 Draft to Final Video düğümünde 1080p veya 4k nihai videoyu oluşturan hızlı 480p önizleme için Seedance 2.5 Draft; 30 saniyeye kadar 480p ve 720p videolar için Seedance 2.5 Flash; maksimum kalite ve 4k için Seedance 2.0; hız optimizasyonu için Fast; en hızlı ve en düşük maliyetli oluşturma için Mini. Bir model seçildiğinde aşağıda modele özgü girdiler görünür. | DYNAMIC_COMBO | Evet | `"Seedance 2.6"`<br>`"Seedance 2.5"`<br>`"Seedance 2.5 Draft"`<br>`"Seedance 2.5 Flash"`<br>`"Seedance 2.0"`<br>`"Seedance 2.0 Fast"`<br>`"Seedance 2.0 Mini"` |
| `first_frame` | Video için ilk kare görüntüsü. | IMAGE | Hayır | - |
| `last_frame` | Video için son kare görüntüsü. | IMAGE | Hayır | - |
| `first_frame_asset_id` | İlk kare olarak kullanılacak Seedance asset_id değeri. `first_frame` görüntü girdisiyle birbirini dışlar. Varsayılan boş bir dizedir. | STRING | Hayır | - |
| `last_frame_asset_id` | Son kare olarak kullanılacak Seedance asset_id değeri. `last_frame` görüntü girdisiyle birbirini dışlar. Varsayılan boş bir dizedir. | STRING | Hayır | - |
| `seed` | Seed değeri, düğümün yeniden çalışması gerekip gerekmediğini kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. Varsayılan 0'dır. | INT | Evet | 0 ile 2147483647 arası |
| `watermark` | Videoya filigran eklenip eklenmeyeceği. Varsayılan False'tur. | BOOLEAN | Evet | False<br>True |

### Seedance 2.6 Girdileri

Bu girdiler `Seedance 2.6` seçildiğinde görünür.

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video oluşturma için metin istemi. Oluşturulan diyaloğu yönlendirmek için söylenen satırları çift tırnak içine alın. | STRING | Evet | - |
| `resolution` | Çıktı videosunun çözünürlüğü. 4k olarak oluşturmak için tamamen küçük harfli `"4k"` değerini kullanın. Varsayılan 720p'dir. | COMBO | Evet | `"720p"`<br>`"1080p"`<br>`"4k"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi (4-30). Varsayılan 5'tir. | INT | Evet | 4 ile 30 arası |
| `generate_audio` | Çıktı videosu için ses oluşturmayı etkinleştirir. Varsayılan True'dur. | BOOLEAN | Evet | False<br>True |
| `output_format` | Çıktı videosunun kapsayıcı biçimi. Varsayılan mp4'tür. | COMBO | Evet | `"mp4"` |

### Seedance 2.5 Girdileri

Bu girdiler `Seedance 2.5` seçildiğinde görünür.

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video oluşturma için metin istemi. Oluşturulan diyaloğu yönlendirmek için söylenen satırları çift tırnak içine alın. | STRING | Evet | - |
| `resolution` | Çıktı videosunun çözünürlüğü. Varsayılan 720p'dir. 4k olarak oluşturmak için tamamen küçük harfli `"4k"` değerini kullanın. Seedance 2.5 Draft modeli yalnızca 480p oluşturur; 4k elde etmek için taslağın nihai videosunu ByteDance Seedance 2.5 Draft to Final Video düğümüyle oluşturun ve bu düğümün `resolution` değerini `"4k"` olarak ayarlayın (varsayılanı `"1080p"`dir). Draft'ı yeniden çalıştırırsanız, önce seed kontrolünü sabit olarak ayarlayın (veya incelediğiniz taslağın `draft_task_id` değerini o düğüme yapıştırın); aksi halde yeniden çalıştırma yeni bir taslak oluşturur ve nihai video incelediğinizle eşleşmez. | COMBO | Evet | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"4k"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi (4-30). Varsayılan 5'tir. | INT | Evet | 4 ile 30 arası |
| `generate_audio` | Çıktı videosu için ses oluşturmayı etkinleştirir. Varsayılan True'dur. | BOOLEAN | Evet | False<br>True |
| `output_format` | Çıktı videosunun kapsayıcı biçimi. Varsayılan mp4'tür. | COMBO | Evet | `"mp4"` |

### Seedance 2.5 Draft Girdileri

Bu girdiler `Seedance 2.5 Draft` seçildiğinde görünür. Parametre kümesi yukarıdaki Seedance 2.5 ile aynıdır; ancak `resolution` yalnızca `"480p"` değerini sunar (varsayılan `"480p"`).

### Seedance 2.5 Flash Girdileri

Bu girdiler `Seedance 2.5 Flash` seçildiğinde görünür.

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video oluşturma için metin istemi. Oluşturulan diyaloğu yönlendirmek için söylenen satırları çift tırnak içine alın. | STRING | Evet | - |
| `resolution` | Çıktı videosunun çözünürlüğü. (varsayılan: `"720p"`) | COMBO | Evet | `"480p"`<br>`"720p"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi (4-30). Varsayılan 5'tir. | INT | Evet | 4 ile 30 arası |
| `generate_audio` | Çıktı videosu için ses oluşturmayı etkinleştirir. Varsayılan True'dur. | BOOLEAN | Evet | False<br>True |
| `output_format` | Çıktı videosunun kapsayıcı biçimi. Varsayılan mp4'tür. | COMBO | Evet | `"mp4"` |

### Seedance 2.0 Girdileri

Bu girdiler `Seedance 2.0` seçildiğinde görünür.

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video oluşturma için metin istemi. | STRING | Evet | - |
| `resolution` | Çıktı videosunun çözünürlüğü. | COMBO | Evet | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"4k"` |
| `ratio` | Çıktı videosunun en-boy oranı. Varsayılan `adaptive` değeridir; bu, girdi karesinin en-boy oranına en yakın desteklenen oranı kullanır. | COMBO | Evet | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi (4-15). Varsayılan 7'dir. | INT | Evet | 4 ile 15 arası |
| `generate_audio` | Çıktı videosu için ses oluşturmayı etkinleştirir. Varsayılan True'dur. | BOOLEAN | Evet | False<br>True |

### Seedance 2.0 Fast ve Seedance 2.0 Mini Girdileri

`Seedance 2.0 Fast` ve `Seedance 2.0 Mini` tarafından paylaşılır.

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video oluşturma için metin istemi. | STRING | Evet | - |
| `resolution` | Çıktı videosunun çözünürlüğü. | COMBO | Evet | `"480p"`<br>`"720p"` |
| `ratio` | Çıktı videosunun en-boy oranı. Varsayılan `adaptive` değeridir; bu, girdi karesinin en-boy oranına en yakın desteklenen oranı kullanır. | COMBO | Evet | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi (4-15). Varsayılan 7'dir. | INT | Evet | 4 ile 15 arası |
| `generate_audio` | Çıktı videosu için ses oluşturmayı etkinleştirir. Varsayılan True'dur. | BOOLEAN | Evet | False<br>True |

**Parametre Kısıtlamaları**

- İlk kareyi ya `first_frame` görüntüsü olarak ya da `first_frame_asset_id` olarak sağlamalısınız. İkisini birden sağlamak hata verir; ikisini de sağlamamak da hata verir.
- `last_frame` ve `last_frame_asset_id` girdileri isteğe bağlıdır, ancak aynı kare için ikisini birden sağlayamazsınız.
- Varlık kimlikleri mevcut ve etkin Seedance Image varlıklarına başvurmalıdır.
- `prompt` girdisi zorunludur ve boş olamaz.
- Her çalıştırma görev kimliğini `draft_task_id` olarak döndürür; ancak yalnızca bir `Seedance 2.5 Draft` çalıştırmasının kimliği ByteDance Seedance 2.5 Draft to Final Video düğümü tarafından işlenebilir. Başka herhangi bir modelde çıktı bağlantısız bırakılmalıdır; aksi halde çalıştırma başarısız olur.
- `Seedance 2.6`, `Seedance 2.5` ve `Seedance 2.5 Flash` ile çıktı en-boy oranı her zaman uyarlanabilirdir ve ilk karenin kendi en-boy oranını izler; bu nedenle `ratio` girdisi gösterilmez.
- Seedance 2.0 ailesi modelleri ve yerel kare görüntüleriyle, görüntüler oluşturmadan önce hedef çıktı çözünürlüğüne ve oranına göre ortadan kırpılır ve yeniden boyutlandırılır. `ratio` `adaptive` olduğunda, girdi görüntüsüne en yakın desteklenen oran kullanılır.
- Yerel kare görüntüleri desteklenen en-boy oranı ve boyutlar açısından doğrulanır; aşırı büyük görüntüler küçültülür.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `output` | Oluşturulan video. | VIDEO |
| `draft_task_id` | Çalıştırma tarafından döndürülen görev kimliği. Yalnızca bir `Seedance 2.5 Draft` çalıştırması, ByteDance Seedance 2.5 Draft to Final Video düğümünün işleyebileceği bir taslak üretir; başka herhangi bir modelde çıktı bağlantısız bırakılmalıdır; aksi halde çalıştırma başarısız olur. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDance2FirstLastFrameNode/tr.md)

---
**Source fingerprint (SHA-256):** `7cce2ffff83293c8014b2365d66734314112f9d47f0d6da6dea372b11cde0602`
