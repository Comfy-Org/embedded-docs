# ByteDance Seedance 2.0 Metinden Videoya

Bu düğüm, ByteDance'in Seedance 2.6, 2.5 veya 2.0 modellerini kullanarak bir metin isteminden video oluşturur. İstemi seçilen modele gönderir, videonun işlenmesinin tamamlanmasını bekler ve ortaya çıkan video dosyasını döndürür. `Seedance 2.5 Draft` modelini seçmek bunun yerine hızlı bir 480p önizleme oluşturur; 1080p veya 4k finali oluşturmak için ortaya çıkan `draft_task_id` değerini ByteDance Seedance 2.5 Draft to Final Video düğümüne bağlayın.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model` | Video oluşturma için kullanılacak Seedance modeli. Seedance 2.6 en yeni modeldir; 30 saniyeye kadar 720p ile 4k arası videoları ve mp4 çıktısını destekler. Seedance 2.5, 30 saniyeye kadar 480p ile 4k arası videoları ve mp4 çıktısını destekler. Seedance 2.5 Draft, hızlı bir 480p önizleme oluşturur; bu önizlemenin `draft_task_id` çıktısı, ByteDance Seedance 2.5 Draft to Final Video düğümünde 1080p veya 4k finali oluşturur. Seedance 2.5 Flash, 30 saniyeye kadar 480p ve 720p videolar içindir. Seedance 2.0 maksimum kalite ve 4k içindir. Seedance 2.0 Fast hız optimizasyonu içindir. Seedance 2.0 Mini en hızlı ve en düşük maliyetli oluşturma içindir. Bir model seçildiğinde istem, çözünürlük, en boy oranı, süre ve ses oluşturma için ek girdiler görünür. | DYNAMIC_COMBO | Evet | `"Seedance 2.6"`<br>`"Seedance 2.5"`<br>`"Seedance 2.5 Draft"`<br>`"Seedance 2.5 Flash"`<br>`"Seedance 2.0"`<br>`"Seedance 2.0 Fast"`<br>`"Seedance 2.0 Mini"` |
| `seed` | Düğümün yeniden çalıştırılıp çalıştırılmayacağını denetler; sonuçlar seed değerinden bağımsız olarak deterministik değildir. (varsayılan: 0) | INT | Hayır | 0 ile 2147483647 arası |
| `watermark` | Videoya filigran eklenip eklenmeyeceği. (varsayılan: False) Bu gelişmiş bir ayardır. | BOOLEAN | Hayır | True / False |

### Seedance 2.6 Girdileri

Bu girdiler `Seedance 2.6` seçildiğinde görünür.

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video oluşturma için metin istemi. Oluşturulan diyaloğu yönlendirmek için konuşma satırlarını çift tırnak içine alın. | STRING | Evet | — |
| `resolution` | Çıktı videosunun çözünürlüğü. 4k olarak oluşturmak için tam küçük harfli `"4k"` değerini kullanın. (varsayılan: `"720p"`) | COMBO | Evet | `"720p"`<br>`"1080p"`<br>`"4k"` |
| `ratio` | Çıktı videosunun en boy oranı. (varsayılan: `"16:9"`) | COMBO | Evet | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi. (varsayılan: 5) | INT | Evet | 4 ile 30 arası |
| `generate_audio` | Çıktı videosu için ses oluşturmayı etkinleştirir. (varsayılan: True) | BOOLEAN | Evet | True / False |
| `output_format` | Çıktı videosunun kapsayıcı biçimi. (varsayılan: `"mp4"`) | COMBO | Evet | `"mp4"` |

### Seedance 2.5 Girdileri

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video oluşturma için metin istemi. Oluşturulan diyaloğu yönlendirmek için konuşma satırlarını çift tırnak içine alın. | STRING | Evet | — |
| `resolution` | Çıktı videosunun çözünürlüğü. 4k olarak oluşturmak için tam küçük harfli `"4k"` değerini kullanın. Seedance 2.5 Draft modeli yalnızca 480p oluşturur; 4k elde etmek için taslağın finalini ByteDance Seedance 2.5 Draft to Final Video düğümüyle oluşturun ve bu düğümün `resolution` değerini `"4k"` olarak ayarlayın (varsayılanı `"1080p"`dir). Draft'ı yeniden çalıştırırsanız önce seed denetimini sabit olarak ayarlayın (veya incelediğiniz taslağın `draft_task_id` değerini bu düğüme yapıştırın); aksi halde yeniden çalıştırma yeni bir taslak oluşturur ve final, incelediğiniz taslakla eşleşmez. (varsayılan: `"720p"`) | COMBO | Evet | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"4k"` |
| `ratio` | Çıktı videosunun en boy oranı. (varsayılan: `"16:9"`) | COMBO | Evet | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi. (varsayılan: 5) | INT | Evet | 4 ile 30 arası |
| `generate_audio` | Çıktı videosu için ses oluşturmayı etkinleştirir. (varsayılan: True) | BOOLEAN | Evet | True / False |
| `output_format` | Çıktı videosunun kapsayıcı biçimi. (varsayılan: `"mp4"`) | COMBO | Evet | `"mp4"` |

### Seedance 2.5 Draft Girdileri

Bu girdiler `Seedance 2.5 Draft` seçildiğinde görünür. Parametre kümesi yukarıdaki Seedance 2.5 ile aynıdır; ancak `resolution` yalnızca `"480p"` sunar (varsayılan `"480p"`).

### Seedance 2.5 Flash Girdileri

Bu girdiler `Seedance 2.5 Flash` seçildiğinde görünür.

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video oluşturma için metin istemi. Oluşturulan diyaloğu yönlendirmek için konuşma satırlarını çift tırnak içine alın. | STRING | Evet | — |
| `resolution` | Çıktı videosunun çözünürlüğü. (varsayılan: `"720p"`) | COMBO | Evet | `"480p"`<br>`"720p"` |
| `ratio` | Çıktı videosunun en boy oranı. (varsayılan: `"16:9"`) | COMBO | Evet | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi. (varsayılan: 5) | INT | Evet | 4 ile 30 arası |
| `generate_audio` | Çıktı videosu için ses oluşturmayı etkinleştirir. (varsayılan: True) | BOOLEAN | Evet | True / False |
| `output_format` | Çıktı videosunun kapsayıcı biçimi. (varsayılan: `"mp4"`) | COMBO | Evet | `"mp4"` |

### Seedance 2.0 Girdileri

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video oluşturma için metin istemi. | STRING | Evet | — |
| `resolution` | Çıktı videosunun çözünürlüğü. | COMBO | Evet | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"4k"` |
| `ratio` | Çıktı videosunun en boy oranı. (varsayılan: `"16:9"`) | COMBO | Evet | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi. (varsayılan: 7) | INT | Evet | 4 ile 15 arası |
| `generate_audio` | Çıktı videosu için ses oluşturmayı etkinleştirir. (varsayılan: True) | BOOLEAN | Evet | True / False |

### Seedance 2.0 Fast ve Seedance 2.0 Mini Girdileri

Seedance 2.0 Fast ve Seedance 2.0 Mini tarafından paylaşılır; her iki model de aynı parametreleri sunar.

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video oluşturma için metin istemi. | STRING | Evet | — |
| `resolution` | Çıktı videosunun çözünürlüğü. | COMBO | Evet | `"480p"`<br>`"720p"` |
| `ratio` | Çıktı videosunun en boy oranı. (varsayılan: `"16:9"`) | COMBO | Evet | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi. (varsayılan: 7) | INT | Evet | 4 ile 15 arası |
| `generate_audio` | Çıktı videosu için ses oluşturmayı etkinleştirir. (varsayılan: True) | BOOLEAN | Evet | True / False |

**Not:** `model` seçici dinamiktir; her model bölümünün altında gösterilen girdiler o model seçildiğinde görünür. İstem, boşluklar kaldırıldıktan sonra en az 1 karakter uzunluğunda olmalıdır. Çözünürlük ve süre sınırları seçilen modele bağlıdır: Seedance 2.5, 480p/720p/1080p/4k ile 4 ile 30 saniye arasını destekler; Seedance 2.0, 480p/720p/1080p/4k ile 4 ile 15 saniye arasını destekler; Seedance 2.0 Fast ve Seedance 2.0 Mini yalnızca 480p/720p ile 4 ile 15 saniye arasını destekler; Seedance 2.5 Draft yalnızca 480p ile 4 ile 30 saniye arasını destekler. Seedance 2.5 Flash, 480p/720p ile 4 ile 30 saniye arasını destekler. Seedance 2.6, 720p/1080p/4k ile 4 ile 30 saniye arasını destekler. Her çalıştırma görev kimliğini `draft_task_id` olarak döndürür; ancak yalnızca bir `Seedance 2.5 Draft` çalıştırmasının kimliği ByteDance Seedance 2.5 Draft to Final Video düğümü tarafından oluşturulabilir; bu nedenle diğer tüm modellerde çıktı bağlantısız bırakılmalıdır, aksi halde çalıştırma başarısız olur. `seed` değeri yalnızca düğümün yeniden çalıştırılıp çalıştırılmayacağını denetler; sonuçları deterministik hale getirmez.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `video` | Oluşturulan video dosyası. | VIDEO |
| `draft_task_id` | Çalıştırma tarafından döndürülen görev kimliği. Yalnızca bir `Seedance 2.5 Draft` çalıştırması, ByteDance Seedance 2.5 Draft to Final Video düğümünün oluşturabileceği bir taslak üretir; diğer tüm modellerde çıktı bağlantısız bırakılmalıdır, aksi halde çalıştırma başarısız olur. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDance2TextToVideoNode/tr.md)

---
**Source fingerprint (SHA-256):** `9087d700dbff89899e6cbf1eb3905d9687ec415636da8d11b1f4a2051be7e44b`
