# LTX Video Compositing

LTX Video Compositing, çekim görüntüsünün üzerine yerleştirilmiş bir öğeyi çekime harmanlayan bir API düğümüdür. Öğenin hâlihazırda temel çekim görüntüsünün üzerinde yer aldığı kaba kompoziti bağlarsınız; LTX öğenin ışığını ve rengini çekimle eşleştirir, kenarları yumuşatır ve temas gölgeleri ile yansımalar ekler. Çıktı, giriş videosunun kare hızını, kare sayısını ve sesini korur; boyutu da girişle aynıdır, ancak tek sayılı bir genişlik veya yükseklik bir piksel doldurularak tamamlanır.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `video` | Kaba kompozit: öğenin hâlihazırda çekim görüntüsünün üzerine yerleştirildiği hali. Saniyede 20 ile 60 kare arasında olmalı, en fazla 20 saniye sürmeli ve her iki yönde de en az 448x256, en fazla 3840x2176 boyutunda olmalıdır. | VIDEO | Evet | — |
| `prompt` | Bitmiş çekimi tanımlayın: yapıştırılan öğe ve bulunduğu yer, ışığın nereden geldiği ve istediğiniz gölgeler veya yansımalar. Başka bir nesne veya konum belirtmek LTX'in bir tane eklemesine neden olur. Kompoziti girişe yakın tutması için LTX'e izin vermek üzere boş bırakın. (varsayılan: boş) | STRING | Evet | En fazla 5000 karakter |
| `seed` | Seed, düğümün yeniden çalıştırılıp çalıştırılmayacağını belirler; sonuçlar seed'den bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 4294967295 arası |

**Not:** Kare sınırı, giriş videosunun piksel alanına bağlıdır: 921.600 piksele (1280x720) kadar 1689 kare, 2.073.600 piksele (1920x1080) kadar 761 kare, 3.686.400 piksele (2560x1440) kadar 417 kare, daha büyük boyutlarda 185 kare. Daha uzun klipleri bağlamadan önce yeniden zamanlayın veya kırpın. `prompt` boş bırakılabilir; bu durumda LTX yalnızca kompozite dayanır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `video` | LTX API tarafından döndürülen kompozitlenmiş video. Kare hızı ve kare sayısı girişle eşleşir ve giriş sesi korunur; genişlik veya yükseklik tek sayıysa API bir piksel ekleyerek çift sayıya tamamlar. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/LtxApiVideoCompositing/tr.md)

---
**Source fingerprint (SHA-256):** `5989f4b297d2691e30d0adb80e304da9a14f0136760e422eb12c4ffef5fdf133`
