# ByteDance Seedance 2.5 Referanstan Videoya

ByteDance Seedance 2.5 Reference to Video, ByteDance Seedance modelleri (Seedance 2.6, 2.5, 2.5 Draft, 2.0, 2.0 Fast ve 2.0 Mini) kullanılarak bir metin istemi ve isteğe bağlı referans görseller, videolar, sesler veya önceden yüklenmiş kütüphane varlıkları rehberliğinde video üretir, düzenler veya uzatır. Referansları yükler, bir üretim görevi gönderir, tamamlanmasını bekler ve biten video dosyasını döndürür. `Seedance 2.5 Draft` seçimi bunun yerine hızlı bir 480p önizleme oluşturur; elde edilen `draft_task_id` değerini 1080p veya 4k finali oluşturmak için ByteDance Seedance 2.5 Draft to Final Video düğümüne bağlayın.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model` | Model seçici. En yeni model için Seedance 2.6; 30 saniyeye kadar 720p ile 4k arası videolar; 30 saniyeye kadar 480p ile 4k arası videolar için Seedance 2.5; `draft_task_id` çıktısı ByteDance Seedance 2.5 Draft to Final Video düğümünde 1080p veya 4k finali oluşturan hızlı bir 480p önizleme için Seedance 2.5 Draft; 30 saniyeye kadar 480p ve 720p videolar için Seedance 2.5 Flash; maksimum kalite ve 4k için Seedance 2.0; hız optimizasyonu için Fast; en hızlı, en düşük maliyetli üretim için Mini. Bir model seçmek aşağıda gösterilen girdi bileşenlerini değiştirir. | DYNAMIC_COMBO | Evet | "Seedance 2.6"<br>"Seedance 2.5"<br>"Seedance 2.5 Draft"<br>"Seedance 2.5 Flash"<br>"Seedance 2.0"<br>"Seedance 2.0 Fast"<br>"Seedance 2.0 Mini" |
| `seed` | Seed, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. Varsayılan: 0. | INT | Evet | 0 ile 2147483647 arası |
| `watermark` | Videoya filigran eklenip eklenmeyeceği. Varsayılan: False. Gelişmiş ayar. | BOOLEAN | Evet | true<br>false |

### Seedance 2.6 Girdileri

Bu girdiler `model` "Seedance 2.6" olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video üretimi için metin istemi. Oluşturulan diyaloğu yönlendirmek için konuşulan satırları çift tırnak içine alın. Varsayılan: boş dize. | STRING | Evet | Çok satırlı metin |
| `resolution` | Çıktı videosunun çözünürlüğü. Varsayılan: 720p. 4k olarak oluşturmak için tam küçük harfli `"4k"` değerini kullanın. | COMBO | Evet | "720p"<br>"1080p"<br>"4k" |
| `ratio` | Çıktı videosunun en boy oranı. Varsayılan: 16:9. | COMBO | Evet | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | Çıktı videosunun saniye cinsinden süresi (4-30). Varsayılan: 5. | INT | Evet | 4 ile 30 arası |
| `generate_audio` | Çıktı videosu için ses üretimini etkinleştirir. Varsayılan: True. | BOOLEAN | Evet | true<br>false |
| `task_type` | Referans medyayla ne yapılacağı. auto dışındaki her değer görev gönderildiğinde doğrulanır; bu nedenle uyuşmayan ayarlar üretim başlamadan önce başarısız olur.<br>auto: model, görevi istemden ve girdilerden çıkarır ve bunun yorumuyla çelişen ayarlar yalnızca üretim başladıktan sonra başarısız olur.<br>reference: referans görseller, videolar ve sesler rehberliğinde yeni bir video oluşturur.<br>edit: bağlı bir referans videosunu değiştirir (ekleme, kaldırma, değiştirme); çıktı, kaynak klibin kendi uzunluğunu ve en boy oranını korur ve duration ile ratio bileşenleri yok sayılır.<br>extend: bağlı bir referans videosunu ileri veya geri doğru sürdürür; istem "extend forward", "extend backward" veya "continue" demelidir, en boy oranı kaynak klibi izler ve çıktı, kaynak klibi değil, belirlediğiniz sürede yalnızca yeni oluşturulan segmenti içerir. Varsayılan: auto. | COMBO | Evet | "auto"<br>"reference"<br>"edit"<br>"extend" |
| `output_format` | Çıktı videosunun kapsayıcı biçimi. Varsayılan: mp4. | COMBO | Evet | "mp4" |

### Seedance 2.5 Girdileri

Bu girdiler `model` "Seedance 2.5" olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video üretimi için metin istemi. Oluşturulan diyaloğu yönlendirmek için konuşulan satırları çift tırnak içine alın. Varsayılan: boş dize. | STRING | Evet | Çok satırlı metin |
| `resolution` | Çıktı videosunun çözünürlüğü. Varsayılan: 720p. 4k olarak oluşturmak için tam küçük harfli `"4k"` değerini kullanın. Seedance 2.5 Draft modeli yalnızca 480p oluşturur; 4k elde etmek için taslağın finalini ByteDance Seedance 2.5 Draft to Final Video düğümüyle oluşturun ve o düğümün `resolution` değerini `"4k"` olarak ayarlayın (varsayılanı `"1080p"`). Draft'ı yeniden çalıştırırsanız, önce seed kontrolünü sabit olarak ayarlayın (veya incelediğiniz taslağın `draft_task_id` değerini o düğüme yapıştırın); aksi takdirde yeniden çalıştırma yeni bir taslak oluşturur ve final incelediğinizle eşleşmez. | COMBO | Evet | "480p"<br>"720p"<br>"1080p"<br>"4k" |
| `ratio` | Çıktı videosunun en boy oranı. Varsayılan: 16:9. | COMBO | Evet | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | Çıktı videosunun saniye cinsinden süresi (4-30). Varsayılan: 5. | INT | Evet | 4 ile 30 arası |
| `generate_audio` | Çıktı videosu için ses üretimini etkinleştirir. Varsayılan: True. | BOOLEAN | Evet | true<br>false |
| `task_type` | Referans medyayla ne yapılacağı. auto dışındaki her değer görev gönderildiğinde doğrulanır; bu nedenle uyuşmayan ayarlar üretim başlamadan önce başarısız olur.<br>auto: model, görevi istemden ve girdilerden çıkarır ve bunun yorumuyla çelişen ayarlar yalnızca üretim başladıktan sonra başarısız olur.<br>reference: referans görseller, videolar ve sesler rehberliğinde yeni bir video oluşturur.<br>edit: bağlı bir referans videosunu değiştirir (ekleme, kaldırma, değiştirme); çıktı, kaynak klibin kendi uzunluğunu ve en boy oranını korur ve duration ile ratio bileşenleri yok sayılır.<br>extend: bağlı bir referans videosunu ileri veya geri doğru sürdürür; istem "extend forward", "extend backward" veya "continue" demelidir, en boy oranı kaynak klibi izler ve çıktı, kaynak klibi değil, belirlediğiniz sürede yalnızca yeni oluşturulan segmenti içerir. Varsayılan: auto. | COMBO | Evet | "auto"<br>"reference"<br>"edit"<br>"extend" |
| `output_format` | Çıktı videosunun kapsayıcı biçimi. Varsayılan: mp4. | COMBO | Evet | "mp4" |

### Seedance 2.5 Draft Girdileri

Bu girdiler `model` "Seedance 2.5 Draft" olarak ayarlandığında görünür. Parametre kümesi yukarıdaki Seedance 2.5 ile eşleşir; ancak `resolution` yalnızca `"480p"` sunar (varsayılan `"480p"`).

### Seedance 2.5 Flash Girdileri

Bu girdiler `model` "Seedance 2.5 Flash" olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video üretimi için metin istemi. Oluşturulan diyaloğu yönlendirmek için konuşulan satırları çift tırnak içine alın. Varsayılan: boş dize. | STRING | Evet | Çok satırlı metin |
| `resolution` | Çıktı videosunun çözünürlüğü. (varsayılan: `"720p"`) | COMBO | Evet | "480p"<br>"720p" |
| `ratio` | Çıktı videosunun en boy oranı. Varsayılan: 16:9. | COMBO | Evet | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | Çıktı videosunun saniye cinsinden süresi (4-30). Varsayılan: 5. | INT | Evet | 4 ile 30 arası |
| `generate_audio` | Çıktı videosu için ses üretimini etkinleştirir. Varsayılan: True. | BOOLEAN | Evet | true<br>false |
| `task_type` | Referans medyayla ne yapılacağı. auto dışındaki her değer görev gönderildiğinde doğrulanır; bu nedenle uyuşmayan ayarlar üretim başlamadan önce başarısız olur.<br>auto: model, görevi istemden ve girdilerden çıkarır ve bunun yorumuyla çelişen ayarlar yalnızca üretim başladıktan sonra başarısız olur.<br>reference: referans görseller, videolar ve sesler rehberliğinde yeni bir video oluşturur.<br>edit: bağlı bir referans videosunu değiştirir (ekleme, kaldırma, değiştirme); çıktı, kaynak klibin kendi uzunluğunu ve en boy oranını korur ve duration ile ratio bileşenleri yok sayılır.<br>extend: bağlı bir referans videosunu ileri veya geri doğru sürdürür; istem "extend forward", "extend backward" veya "continue" demelidir, en boy oranı kaynak klibi izler ve çıktı, kaynak klibi değil, belirlediğiniz sürede yalnızca yeni oluşturulan segmenti içerir. Varsayılan: auto. | COMBO | Evet | "auto"<br>"reference"<br>"edit"<br>"extend" |
| `output_format` | Çıktı videosunun kapsayıcı biçimi. Varsayılan: mp4. | COMBO | Evet | "mp4" |

### Seedance 2.0 Girdileri

Bu girdiler `model` "Seedance 2.0" olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video üretimi için metin istemi. Varsayılan: boş dize. | STRING | Evet | Çok satırlı metin |
| `resolution` | Çıktı videosunun çözünürlüğü. | COMBO | Evet | "480p"<br>"720p"<br>"1080p"<br>"4k" |
| `ratio` | Çıktı videosunun en boy oranı. Varsayılan: adaptive. | COMBO | Evet | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | Çıktı videosunun saniye cinsinden süresi (4-15). Varsayılan: 7. | INT | Evet | 4 ile 15 arası |
| `generate_audio` | Çıktı videosu için ses üretimini etkinleştirir. Varsayılan: True. | BOOLEAN | Evet | true<br>false |

### Seedance 2.0 Fast ve Seedance 2.0 Mini Girdileri

Bu girdiler `model` "Seedance 2.0 Fast" veya "Seedance 2.0 Mini" olarak ayarlandığında görünür. Her iki model de aynı girdi kümesini paylaşır.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Video üretimi için metin istemi. Varsayılan: boş dize. | STRING | Evet | Çok satırlı metin |
| `resolution` | Çıktı videosunun çözünürlüğü. | COMBO | Evet | "480p"<br>"720p" |
| `ratio` | Çıktı videosunun en boy oranı. Varsayılan: adaptive. | COMBO | Evet | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | Çıktı videosunun saniye cinsinden süresi (4-15). Varsayılan: 7. | INT | Evet | 4 ile 15 arası |
| `generate_audio` | Çıktı videosu için ses üretimini etkinleştirir. Varsayılan: True. | BOOLEAN | Evet | true<br>false |

### Referans Girdileri

Bu büyütülebilir referans yuvaları tüm modellerde kullanılabilir. Maksimum yuva sayısı modele göre değişir: Seedance 2.6 ve Seedance 2.5 en fazla 30 görsel, 10 video, 10 ses ve 30 varlık destekler; Seedance 2.5 Flash en fazla 10 görsel, 5 video, 5 ses ve 10 varlık destekler; Seedance 2.0, 2.0 Fast ve 2.0 Mini en fazla 9 görsel, 3 video, 3 ses ve 9 varlık destekler. Seedance 2.5 Draft, Seedance 2.5 sınırlarını paylaşır.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `reference_images` | Büyütülebilir yuva: çıktıyı yönlendiren 1..N referans görsel bağlayın. Sayı sınırı modele göredir (model bölümlerine bakın). Görseller en boy oranı (0.4 ile 2.5 arası) açısından doğrulanır ve en uzun kenarı 6000 pikseli aşmayacak şekilde otomatik olarak küçültülür. | IMAGE | Hayır | 1..9 yuva (Seedance 2.0 ailesi)<br>1..30 yuva (Seedance 2.6 / 2.5 / 2.5 Draft)<br>1..10 yuva (Seedance 2.5 Flash) |
| `reference_videos` | Büyütülebilir yuva: 1..N referans video bağlayın. Sayı sınırı modele göredir (model bölümlerine bakın). Her video en az 1.8 saniye uzunluğunda olmalı ve seçilen model ile çözünürlük için piksel sınırlarına uymalıdır. | VIDEO | Hayır | 1..3 yuva (Seedance 2.0 ailesi)<br>1..10 yuva (Seedance 2.6 / 2.5 / 2.5 Draft)<br>1..5 yuva (Seedance 2.5 Flash) |
| `reference_audios` | Büyütülebilir yuva: 1..N referans ses parçası bağlayın. Sayı sınırı modele göredir (model bölümlerine bakın). Her ses en az 1.8 saniye uzunluğunda olmalıdır. | AUDIO | Hayır | 1..3 yuva (Seedance 2.0 ailesi)<br>1..10 yuva (Seedance 2.6 / 2.5 / 2.5 Draft)<br>1..5 yuva (Seedance 2.5 Flash) |
| `reference_assets` | Büyütülebilir yuva: Seedance sanal kütüphanesine zaten yüklenmiş medya için 1..N varlık kimliği dizesi bağlayın. Her varlık Active durumunda olmalıdır. İstemde `asset1` veya `asset 1` gibi belirteçlerle bir varlığa başvurabilirsiniz; düğüm bunları varlığın konumsal etiketiyle (örneğin "Image 2" veya "Video 1") değiştirir. | STRING | Hayır | 1..9 yuva (Seedance 2.0 ailesi)<br>1..30 yuva (Seedance 2.6 / 2.5 / 2.5 Draft)<br>1..10 yuva (Seedance 2.5 Flash) |
| `auto_downscale` | Seçilen çözünürlük için modelin piksel bütçesini aşan referans videoları otomatik olarak küçültür. En boy oranı korunur; zaten sınırlar içinde olan videolara dokunulmaz. Varsayılan: True. | BOOLEAN | Hayır | true<br>false |
| `auto_upscale` | Seçilen çözünürlük için modelin minimum piksel sayısının altında kalan referans videoları otomatik olarak büyütür. En boy oranı korunur; minimumu zaten karşılayan videolara dokunulmaz. Not: düşük çözünürlüklü bir kaynağı büyütmek gerçek ayrıntı eklemez ve daha düşük kaliteli üretimler oluşturabilir. Varsayılan: False. Gelişmiş ayar. | BOOLEAN | Hayır | true<br>false |

**Not:** Düğümü çalıştırmak için en az bir referans görsel, video veya varlık gerekir (Seedance 2.6, Seedance 2.5 ve Seedance 2.5 Flash yalnızca ses içeren referansları da kabul eder). Referans videolar ve sesler ayrı ayrı en az 1.8 saniye uzunluğunda olmalıdır ve tüm referans videoların (ve ayrı olarak tüm referans seslerin) birleşik süresi seçilen modelin maksimum toplam saniyesini aşmamalıdır. Referans görsellerin en boy oranı yaklaşık 2:5 ile 5:2 arasında (0.4 ile 2.5 arası) olmalı, en az 300x300 piksel olmalı ve en uzun kenarı 6000 pikseli aşmayacak şekilde otomatik olarak küçültülür. `task_type` "edit" ve "extend" seçenekleri yalnızca Seedance 2.6, Seedance 2.5 ve Seedance 2.5 Flash ile kullanılabilir ve her ikisi de en az bir referans video gerektirir; "edit" kullanıldığında çıktı, kaynak klibin kendi uzunluğunu ve en boy oranını korur ve `duration` ile `ratio` bileşenleri yok sayılır; "extend" kullanıldığında ise çıktı, belirlediğiniz sürede yalnızca yeni oluşturulan segmenti içerir. Referans verilen varlıklar Active durumunda olmalıdır; aksi takdirde görev başarısız olur. Her çalıştırma görev kimliğini `draft_task_id` olarak döndürür, ancak yalnızca bir `Seedance 2.5 Draft` çalıştırmasının kimliği ByteDance Seedance 2.5 Draft to Final Video düğümü tarafından işlenebilir; bu nedenle diğer modellerde çıktı bağlantısız bırakılmalıdır, aksi takdirde çalıştırma başarısız olur.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `video` | Üretim görevi tamamlandığında sağlayıcıdan indirilen oluşturulmuş video. Ses üretimi etkinleştirildiğinde ses içerir. | VIDEO |
| `draft_task_id` | Çalıştırma tarafından döndürülen görev kimliği. Yalnızca `Seedance 2.5 Draft` çalıştırması, ByteDance Seedance 2.5 Draft to Final Video düğümünün oluşturabileceği bir taslak üretir; diğer herhangi bir modelde çıktı bağlantısız bırakılmalıdır, aksi takdirde çalıştırma başarısız olur. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDance2ReferenceNodeV2/tr.md)

---
**Source fingerprint (SHA-256):** `0812d9bb723c984c3f81b2717023f94b7f8a9b79cf0ae5380903e4b3467416f4`
