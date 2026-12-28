# ByteDance Seedance 2.6 Metinden Videoya

Bu düğüm, ByteDance'in Seedance 2.6, 2.5 veya 2.0 modellerini kullanarak bir metin isteminden video üretir. İstemi seçilen modele gönderir, videonun işlenmesinin tamamlanmasını bekler ve elde edilen video dosyasını döndürür. `Seedance 2.5 Draft` modelini seçmek bunun yerine hızlı bir 480p önizleme oluşturur; 1080p veya 4k nihai videoyu oluşturmak için elde edilen `draft_task_id` değerini ByteDance Seedance 2.5 Draft to Final Video düğümüne bağlayın.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model` | Video üretimi için kullanılacak Seedance modeli. Seedance 2.6, en yeni modeldir; 30 saniyeye kadar 720p ile 4k arası videoları ve mp4 çıktısını destekler; Seedance 2.6 Flash, 30 saniyeye kadar daha düşük maliyetli 480p ile 1080p arası videolar içindir; Seedance 2.5, 30 saniyeye kadar 480p ile 4k arası videoları ve mp4 çıktısını destekler; Seedance 2.5 Draft, hızlı bir 480p önizleme oluşturur; bu önizlemenin `draft_task_id` çıktısı, ByteDance Seedance 2.5 Draft to Final Video düğümünde 1080p veya 4k nihai videoyu oluşturur; Seedance 2.5 Flash, 30 saniyeye kadar 480p ve 720p videolar içindir; Seedance 2.0, maksimum kalite ve 4k içindir; Seedance 2.0 Fast, hız optimizasyonu içindir; Seedance 2.0 Mini, en hızlı ve en düşük maliyetli üretim içindir. Bir model seçmek; istem, çözünürlük, en boy oranı, süre ve ses üretimi için ek girdileri gösterir. | DYNAMIC_COMBO | Evet | `"Seedance 2.6"`<br>`"Seedance 2.6 Flash"`<br>`"Seedance 2.5"`<br>`"Seedance 2.5 Draft"`<br>`"Seedance 2.5 Flash"`<br>`"Seedance 2.0"`<br>`"Seedance 2.0 Fast"`<br>`"Seedance 2.0 Mini"` |
| `seed` | Düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar `seed` değerinden bağımsız olarak deterministik değildir. (varsayılan: 0) | INT | Hayır | 0 ile 2147483647 arası |
| `watermark` | Videoya filigran eklenip eklenmeyeceği. (varsayılan: False) Bu gelişmiş bir ayardır. | BOOLEAN | Hayır | True / False |

### Seedance 2.6 Girdileri

Bu girdiler `Seedance 2.6` seçildiğinde görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video üretimi için metin istemi. Oluşturulan diyaloğu yönlendirmek için konuşulan satırları çift tırnak içine alın. | STRING | Evet | — |
| `resolution` | Çıktı videosunun çözünürlüğü. 4k olarak oluşturmak için tam olarak küçük harfli `"4k"` değerini kullanın. (varsayılan: `"720p"`) | COMBO | Evet | `"720p"`<br>`"1080p"`<br>`"4k"` |
| `ratio` | Çıktı videosunun en boy oranı. (varsayılan: `"16:9"`) | COMBO | Evet | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi. (varsayılan: 5) | INT | Evet | 4 ile 30 arası |
| `generate_audio` | Çıktı videosu için ses üretimini etkinleştirir. (varsayılan: True) | BOOLEAN | Evet | True / False |
| `output_format` | Çıktı videosunun kapsayıcı biçimi. (varsayılan: `"mp4"`) | COMBO | Evet | `"mp4"` |

### Seedance 2.6 Flash Girdileri

Bu girdiler `Seedance 2.6 Flash` seçildiğinde görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video üretimi için metin istemi. Oluşturulan diyaloğu yönlendirmek için konuşulan satırları çift tırnak içine alın. | STRING | Evet | — |
| `resolution` | Çıktı videosunun çözünürlüğü. (varsayılan: `"720p"`) | COMBO | Evet | `"480p"`<br>`"720p"`<br>`"1080p"` |
| `ratio` | Çıktı videosunun en boy oranı. (varsayılan: `"16:9"`) | COMBO | Evet | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi. (varsayılan: 5) | INT | Evet | 4 ile 30 arası |
| `generate_audio` | Çıktı videosu için ses üretimini etkinleştirir. (varsayılan: True) | BOOLEAN | Evet | True / False |
| `output_format` | Çıktı videosunun kapsayıcı biçimi. (varsayılan: `"mp4"`) | COMBO | Evet | `"mp4"` |

### Seedance 2.5 Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video üretimi için metin istemi. Oluşturulan diyaloğu yönlendirmek için konuşulan satırları çift tırnak içine alın. | STRING | Evet | — |
| `resolution` | Çıktı videosunun çözünürlüğü. 4k olarak oluşturmak için tam olarak küçük harfli `"4k"` değerini kullanın. Seedance 2.5 Draft modeli yalnızca 480p oluşturur; 4k elde etmek için taslağın nihai çıktısını ByteDance Seedance 2.5 Draft to Final Video düğümüyle oluşturun ve o düğümün `resolution` değerini `"4k"` olarak ayarlayın (varsayılanı `"1080p"`dir). Draft'ı yeniden çalıştırırsanız, önce onun seed denetimini sabit olarak ayarlayın (veya incelediğiniz taslağın `draft_task_id` değerini o düğüme yapıştırın); aksi takdirde yeniden çalıştırma yeni bir taslak oluşturur ve nihai çıktı incelediğinizle eşleşmez. (varsayılan: `"720p"`) | COMBO | Evet | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"4k"` |
| `ratio` | Çıktı videosunun en boy oranı. (varsayılan: `"16:9"`) | COMBO | Evet | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi. (varsayılan: 5) | INT | Evet | 4 ile 30 arası |
| `generate_audio` | Çıktı videosu için ses üretimini etkinleştirir. (varsayılan: True) | BOOLEAN | Evet | True / False |
| `output_format` | Çıktı videosunun kapsayıcı biçimi. (varsayılan: `"mp4"`) | COMBO | Evet | `"mp4"` |

### Seedance 2.5 Draft Girdileri

Bu girdiler `Seedance 2.5 Draft` seçildiğinde görünür. Parametre kümesi yukarıdaki Seedance 2.5 ile eşleşir; ancak `resolution` yalnızca `"480p"` sunar (varsayılan `"480p"`).

### Seedance 2.5 Flash Girdileri

Bu girdiler `Seedance 2.5 Flash` seçildiğinde görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video üretimi için metin istemi. Oluşturulan diyaloğu yönlendirmek için konuşulan satırları çift tırnak içine alın. | STRING | Evet | — |
| `resolution` | Çıktı videosunun çözünürlüğü. (varsayılan: `"720p"`) | COMBO | Evet | `"480p"`<br>`"720p"` |
| `ratio` | Çıktı videosunun en boy oranı. (varsayılan: `"16:9"`) | COMBO | Evet | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi. (varsayılan: 5) | INT | Evet | 4 ile 30 arası |
| `generate_audio` | Çıktı videosu için ses üretimini etkinleştirir. (varsayılan: True) | BOOLEAN | Evet | True / False |
| `output_format` | Çıktı videosunun kapsayıcı biçimi. (varsayılan: `"mp4"`) | COMBO | Evet | `"mp4"` |

### Seedance 2.0 Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video üretimi için metin istemi. | STRING | Evet | — |
| `resolution` | Çıktı videosunun çözünürlüğü. | COMBO | Evet | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"4k"` |
| `ratio` | Çıktı videosunun en boy oranı. (varsayılan: `"16:9"`) | COMBO | Evet | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi. (varsayılan: 7) | INT | Evet | 4 ile 15 arası |
| `generate_audio` | Çıktı videosu için ses üretimini etkinleştirir. (varsayılan: True) | BOOLEAN | Evet | True / False |

### Seedance 2.0 Fast ve Seedance 2.0 Mini Girdileri

Seedance 2.0 Fast ve Seedance 2.0 Mini tarafından paylaşılır; her iki model de aynı parametreleri sunar.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video üretimi için metin istemi. | STRING | Evet | — |
| `resolution` | Çıktı videosunun çözünürlüğü. | COMBO | Evet | `"480p"`<br>`"720p"` |
| `ratio` | Çıktı videosunun en boy oranı. (varsayılan: `"16:9"`) | COMBO | Evet | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Çıktı videosunun saniye cinsinden süresi. (varsayılan: 7) | INT | Evet | 4 ile 15 arası |
| `generate_audio` | Çıktı videosu için ses üretimini etkinleştirir. (varsayılan: True) | BOOLEAN | Evet | True / False |

**Not:** `model` seçicisi dinamiktir; her model bölümünün altında gösterilen girdiler, o model seçildiğinde görünür. İstem, boşluklar kaldırıldıktan sonra en az 1 karakter uzunluğunda olmalıdır. Çözünürlük ve süre sınırları seçilen modele bağlıdır: Seedance 2.5, 480p/720p/1080p/4k ve 4 ile 30 saniye arasını destekler; Seedance 2.0, 480p/720p/1080p/4k ve 4 ile 15 saniye arasını destekler; Seedance 2.0 Fast ve Seedance 2.0 Mini yalnızca 480p/720p ve 4 ile 15 saniye arasını destekler; Seedance 2.5 Draft yalnızca 480p ve 4 ile 30 saniye arasını destekler. Seedance 2.5 Flash, 480p/720p ve 4 ile 30 saniye arasını destekler. Seedance 2.6, 720p/1080p/4k ve 4 ile 30 saniye arasını destekler. Seedance 2.6 Flash, 480p/720p/1080p ve 4 ile 30 saniye arasını destekler. Her çalıştırma görev kimliğini `draft_task_id` olarak döndürür; ancak yalnızca bir `Seedance 2.5 Draft` çalıştırmasının kimliği ByteDance Seedance 2.5 Draft to Final Video düğümü tarafından oluşturulabilir; bu nedenle diğer herhangi bir modelde çıktı bağlantısız bırakılmalıdır, aksi takdirde çalıştırma başarısız olur. `seed` değeri yalnızca düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçları deterministik yapmaz.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `video` | Oluşturulan video dosyası. | VIDEO |
| `draft_task_id` | Çalıştırma tarafından döndürülen görev kimliği. Yalnızca bir `Seedance 2.5 Draft` çalıştırması, ByteDance Seedance 2.5 Draft to Final Video düğümünün oluşturabileceği bir taslak üretir; diğer herhangi bir modelde çıktı bağlantısız bırakılmalıdır, aksi takdirde çalıştırma başarısız olur. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDance2TextToVideoNode/tr.md)

---
**Source fingerprint (SHA-256):** `a160c6c29bbf51b42bfdac66e6a8ca7e235db02ffde53dfb6188081521aaf81a`
