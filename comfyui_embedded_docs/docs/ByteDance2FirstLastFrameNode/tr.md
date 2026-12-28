# ByteDance Seedance 2.6 İlk-Son-Kareden Videoya

Bu düğüm, ByteDance Seedance modellerini kullanarak zorunlu bir ilk kare görüntüsünden ve isteğe bağlı bir son kare görüntüsünden video üretir. Videoyu bir metin istemiyle tanımlarsınız; ilk kare videonun başlangıcını, son kare ise sonunu yönlendirir. Seedance 2.6, Seedance 2.5 ve Seedance 2.0 ailesini (Seedance 2.0, Seedance 2.0 Fast ve Seedance 2.0 Mini) destekler. `Seedance 2.5 Draft` modelini seçmek bunun yerine hızlı bir 480p önizleme oluşturur; 1080p veya 4k finali render etmek için ortaya çıkan `draft_task_id` değerini ByteDance Seedance 2.5 Draft to Final Video düğümüne bağlayın.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model` | En yeni model için Seedance 2.6, 720p'den 4k'ya kadar 30 saniyeye kadar videolar; daha düşük maliyetli 480p'den 1080p'ye kadar 30 saniyeye kadar videolar için Seedance 2.6 Flash; 480p'den 4k'ya kadar 30 saniyeye kadar videolar için Seedance 2.5; `draft_task_id` çıktısı ByteDance Seedance 2.5 Draft to Final Video düğümünde 1080p veya 4k finali render eden hızlı 480p önizleme için Seedance 2.5 Draft; 480p ve 720p videolar için 30 saniyeye kadar Seedance 2.5 Flash; maksimum kalite ve 4k için Seedance 2.0; hız optimizasyonu için Fast; en hızlı, en düşük maliyetli üretim için Mini. Bir model seçildiğinde aşağıda modele özgü girdiler görünür. | DYNAMIC_COMBO | Evet | `"Seedance 2.6"`<br>`"Seedance 2.6 Flash"`<br>`"Seedance 2.5"`<br>`"Seedance 2.5 Draft"`<br>`"Seedance 2.5 Flash"`<br>`"Seedance 2.0"`<br>`"Seedance 2.0 Fast"`<br>`"Seedance 2.0 Mini"` |
| `first_frame` | Video için ilk kare görüntüsü. | IMAGE | Hayır | - |
| `last_frame` | Video için son kare görüntüsü. | IMAGE | Hayır | - |
| `first_frame_asset_id` | İlk kare olarak kullanılacak Seedance asset_id değeri. `first_frame` görüntü girdisiyle karşılıklı olarak dışlayıcıdır. Varsayılan boş dizedir. | STRING | Hayır | - |
| `last_frame_asset_id` | Son kare olarak kullanılacak Seedance asset_id değeri. `last_frame` görüntü girdisiyle karşılıklı olarak dışlayıcıdır. Varsayılan boş dizedir. | STRING | Hayır | - |
| `seed` | `seed`, düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar `seed` değerinden bağımsız olarak deterministik değildir. Varsayılan 0'dır. | INT | Evet | 0 ile 2147483647 arası |
| `watermark` | Videoya filigran eklenip eklenmeyeceği. Varsayılan False. | BOOLEAN | Evet | False<br>True |

### Seedance 2.6 Girdileri

Bu girdiler `Seedance 2.6` seçildiğinde görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video üretimi için metin istemi. Üretilen diyaloğu yönlendirmek için konuşulan satırları çift tırnak içine alın. | STRING | Evet | - |
| `resolution` | Çıktı videosunun çözünürlüğü. 4k'da render etmek için tam olarak küçük harfli `"4k"` değerini kullanın. Varsayılan 720p'dir. | COMBO | Evet | `"720p"`<br>`"1080p"`<br>`"4k"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi (4-30). Varsayılan 5'tir. | INT | Evet | 4 ile 30 arası |
| `generate_audio` | Çıktı videosu için ses üretimini etkinleştirir. Varsayılan True. | BOOLEAN | Evet | False<br>True |
| `output_format` | Çıktı videosunun kapsayıcı formatı. Varsayılan mp4'tür. | COMBO | Evet | `"mp4"` |

### Seedance 2.6 Flash Girdileri

Bu girdiler `Seedance 2.6 Flash` seçildiğinde görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video üretimi için metin istemi. Üretilen diyaloğu yönlendirmek için konuşulan satırları çift tırnak içine alın. | STRING | Evet | - |
| `resolution` | Çıktı videosunun çözünürlüğü. (varsayılan: `"720p"`) | COMBO | Evet | `"480p"`<br>`"720p"`<br>`"1080p"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi (4-30). Varsayılan 5'tir. | INT | Evet | 4 ile 30 arası |
| `generate_audio` | Çıktı videosu için ses üretimini etkinleştirir. Varsayılan True. | BOOLEAN | Evet | False<br>True |
| `output_format` | Çıktı videosunun kapsayıcı formatı. Varsayılan mp4'tür. | COMBO | Evet | `"mp4"` |

### Seedance 2.5 Girdileri

Bu girdiler `Seedance 2.5` seçildiğinde görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video üretimi için metin istemi. Üretilen diyaloğu yönlendirmek için konuşulan satırları çift tırnak içine alın. | STRING | Evet | - |
| `resolution` | Çıktı videosunun çözünürlüğü. Varsayılan 720p'dir. 4k'da render etmek için tam olarak küçük harfli `"4k"` değerini kullanın. Seedance 2.5 Draft modeli yalnızca 480p oluşturur; 4k elde etmek için taslağın finalini ByteDance Seedance 2.5 Draft to Final Video düğümüyle render edin ve bu düğümün `resolution` değerini `"4k"` olarak ayarlayın (varsayılanı `"1080p"`dir). Draft'ı yeniden çalıştırırsanız önce seed denetimini sabit olarak ayarlayın (veya incelediğiniz taslağın `draft_task_id` değerini o düğüme yapıştırın); aksi halde yeniden çalıştırma yeni bir taslak oluşturur ve final, incelediğinizle eşleşmez. | COMBO | Evet | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"4k"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi (4-30). Varsayılan 5'tir. | INT | Evet | 4 ile 30 arası |
| `generate_audio` | Çıktı videosu için ses üretimini etkinleştirir. Varsayılan True. | BOOLEAN | Evet | False<br>True |
| `output_format` | Çıktı videosunun kapsayıcı formatı. Varsayılan mp4'tür. | COMBO | Evet | `"mp4"` |

### Seedance 2.5 Draft Girdileri

Bu girdiler `Seedance 2.5 Draft` seçildiğinde görünür. Parametre kümesi yukarıdaki Seedance 2.5 ile aynıdır; ancak `resolution` yalnızca `"480p"` sunar (varsayılan `"480p"`).

### Seedance 2.5 Flash Girdileri

Bu girdiler `Seedance 2.5 Flash` seçildiğinde görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video üretimi için metin istemi. Üretilen diyaloğu yönlendirmek için konuşulan satırları çift tırnak içine alın. | STRING | Evet | - |
| `resolution` | Çıktı videosunun çözünürlüğü. (varsayılan: `"720p"`) | COMBO | Evet | `"480p"`<br>`"720p"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi (4-30). Varsayılan 5'tir. | INT | Evet | 4 ile 30 arası |
| `generate_audio` | Çıktı videosu için ses üretimini etkinleştirir. Varsayılan True. | BOOLEAN | Evet | False<br>True |
| `output_format` | Çıktı videosunun kapsayıcı formatı. Varsayılan mp4'tür. | COMBO | Evet | `"mp4"` |

### Seedance 2.0 Girdileri

Bu girdiler `Seedance 2.0` seçildiğinde görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video üretimi için metin istemi. | STRING | Evet | - |
| `resolution` | Çıktı videosunun çözünürlüğü. | COMBO | Evet | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"4k"` |
| `ratio` | Çıktı videosunun en-boy oranı. Varsayılan `adaptive` değeridir; bu, girdi karesinin en-boy oranına en yakın desteklenen oranı kullanır. | COMBO | Evet | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi (4-15). Varsayılan 7'dir. | INT | Evet | 4 ile 15 arası |
| `generate_audio` | Çıktı videosu için ses üretimini etkinleştirir. Varsayılan True. | BOOLEAN | Evet | False<br>True |

### Seedance 2.0 Fast ve Seedance 2.0 Mini Girdileri

`Seedance 2.0 Fast` ve `Seedance 2.0 Mini` tarafından paylaşılır.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video üretimi için metin istemi. | STRING | Evet | - |
| `resolution` | Çıktı videosunun çözünürlüğü. | COMBO | Evet | `"480p"`<br>`"720p"` |
| `ratio` | Çıktı videosunun en-boy oranı. Varsayılan `adaptive` değeridir; bu, girdi karesinin en-boy oranına en yakın desteklenen oranı kullanır. | COMBO | Evet | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi (4-15). Varsayılan 7'dir. | INT | Evet | 4 ile 15 arası |
| `generate_audio` | Çıktı videosu için ses üretimini etkinleştirir. Varsayılan True. | BOOLEAN | Evet | False<br>True |

**Parametre Kısıtlamaları**

- İlk kareyi ya `first_frame` görüntüsü ya da `first_frame_asset_id` olarak sağlamalısınız. İkisini birden sağlamak hata verir; hiçbirini sağlamamak da hata verir.
- `last_frame` ve `last_frame_asset_id` girdileri isteğe bağlıdır, ancak aynı kare için ikisini birden sağlayamazsınız.
- Varlık kimlikleri mevcut, etkin Seedance Image varlıklarına başvurmalıdır.
- `prompt` girdisi zorunludur ve boş olamaz.
- Her çalıştırma görev kimliğini `draft_task_id` olarak döndürür, ancak yalnızca bir `Seedance 2.5 Draft` çalıştırmasının kimliği ByteDance Seedance 2.5 Draft to Final Video düğümü tarafından render edilebilir. Diğer herhangi bir modelde çıktı bağlantısız bırakılmalıdır, aksi halde çalıştırma başarısız olur.
- `Seedance 2.6`, `Seedance 2.6 Flash`, `Seedance 2.5` ve `Seedance 2.5 Flash` ile çıktı en-boy oranı her zaman uyarlanabilirdir ve ilk karenin kendi en-boy oranını izler; bu nedenle `ratio` girdisi gösterilmez.
- Seedance 2.0 ailesi modelleri ve yerel kare görüntüleriyle, görüntüler üretimden önce hedef çıktı çözünürlüğüne ve oranına göre ortadan kırpılır ve yeniden boyutlandırılır. `ratio` değeri `adaptive` olduğunda, girdi görüntüsüne en yakın desteklenen oran kullanılır.
- Yerel kare görüntüleri desteklenen en-boy oranı ve boyutlar açısından doğrulanır; aşırı büyük görüntüler küçültülür.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `output` | Oluşturulan video. | VIDEO |
| `draft_task_id` | Çalıştırma tarafından döndürülen görev kimliği. Yalnızca bir `Seedance 2.5 Draft` çalıştırması, ByteDance Seedance 2.5 Draft to Final Video düğümünün render edebileceği bir taslak üretir; diğer herhangi bir modelde çıktı bağlantısız bırakılmalıdır, aksi halde çalıştırma başarısız olur. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDance2FirstLastFrameNode/tr.md)

---
**Source fingerprint (SHA-256):** `90cf628c73db983cab8930e6a57cb0055a16664d9eb64d7655f6484c8fdd51b9`
