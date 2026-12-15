# LTX Video Shot Edit

LTX Video Shot Edit, düzenlenmiş karelerden bir çekimi düzenleyen bir API düğümüdür. Bir klibi ve ondan alınan, değişikliğin zaten boyanmış olduğu bir veya daha fazla hareketsiz görüntüyü bağlarsınız ve LTX bu değişikliği tüm klip boyunca taşır: yeniden renklendirme, kaldırma, değiştirme, ekleme, yeniden aydınlatma veya yeniden stil verme. Çıktı, giriş videosunun kare hızını, kare sayısını ve sesini korur; boyutu da girişle aynıdır, ancak tek sayılı bir genişlik veya yükseklik bir piksel doldurularak tamamlanır.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `video` | Düzenlenecek klip. Saniyede 20 ila 30 kare hızında çalışmalı, en fazla 241 kare içermeli ve her iki yönde de en fazla 1920x1080 olmalıdır. | VIDEO | Evet | — |
| `stills` | Klibe sabitlenecek düzenlenmiş hareketsiz görüntü sayısı. Sürekli bir çekim için 0. karede bir hareketsiz görüntü yeterlidir; her kesimden hemen sonra bir tane ve kaydırmanın yeni içerik ortaya çıkardığı yere bir tane ekleyin. Bir sayı seçmek, aşağıda o kadar `image_N` / `frame_N` çifti gösterir. | DYNAMIC_COMBO | Evet | `"1"`<br>`"2"`<br>`"3"`<br>`"4"`<br>`"5"`<br>`"6"`<br>`"7"`<br>`"8"`<br>`"9"`<br>`"10"` |
| `prompt` | Düzenlemeyi tanımlayın. Sonucu hareketsiz görüntüler yönlendirir, bu nedenle düzenlemeyi gösterdiklerinde varsayılan çalışır. Boş olmamalıdır. (varsayılan: "Apply the edit.") | STRING | Evet | 1 ile 5000 karakter arası |
| `edit_strength` | Düzenlemenin klip boyunca ne kadar sıkı tutunduğu. Yaklaşık 0.85'in altında düzenleme kaynağa doğru solar; bir yeniden aydınlatma veya yeniden stil verme solduğunda bunu yükseltin. (varsayılan: 1.0) | FLOAT | Evet | 0.5 ile 1.5 arası (adım 0.05) |
| `seed` | Tohum, düğümün yeniden çalışıp çalışmayacağını belirler; sonuçlar tohumdan bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 4294967295 arası |

### Hareketsiz Görüntü Girdileri

Bu girdiler her hareketsiz görüntü için bir kez görünür ve seçilen sayıya göre `image_1` / `frame_1` ile `image_N` / `frame_N` arasında adlandırılır.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `image_N` | Düzenlemenin boyanmış olduğu videonun bir karesi. Her düzenlemeyi her hareketsiz görüntüde gösterin. Her hareketsiz görüntü için tam olarak bir görüntü bağlayın; bir görüntü grubu reddedilir. | IMAGE | Evet | — |
| `frame_N` | Bu hareketsiz görüntünün yapıldığı video karesi, 0'dan başlayarak sayılır, Get Image from Batch düğümünün `batch_index` girdisindeki gibi. Videoda var olmalıdır. (varsayılan: 0) | INT | Evet | 0 ile 240 arası |

**Not:** Her kare, videonun gerçekte içerdiği bir kare olmalıdır ve iki hareketsiz görüntü aynı kareyi kullanamaz. En-boy oranı videodan yaklaşık %1'den fazla farklı olan hareketsiz görüntüler, yüklenmeden önce video boyutuna yeniden ölçeklenir, bu nedenle mümkünse düzenlemeyi zaten klibin çerçevelemesiyle eşleşen bir hareketsiz görüntü üzerine boyayın.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `video` | LTX API tarafından döndürülen düzenlenmiş video. Kare hızı ve kare sayısı girişle eşleşir ve giriş sesi korunur; genişlik veya yükseklik tek sayıysa API bir piksel ekleyerek çift sayıya tamamlar. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/LtxApiVideoShotEdit/tr.md)

---
**Source fingerprint (SHA-256):** `723d5114488a99fb27db37f52b3a702b76c582fd50dad69d92b1c8e3532f5275`
