# Meta Muse Video

Meta Muse Video, Meta'nın Muse Video modelini kullanarak bir metin isteminden sesli video üretir. Referans görselleri ve ses klipleri isteğe bağlıdır: tek bir referans görseli ilk kare olarak kullanılır ve istem, bağlı girdilere @Image1, @Audio1 vb. olarak başvurabilir.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model` | Kullanılacak model. | DYNAMIC_COMBO | Evet | `"muse-video-2.0"` |

Listeden bir model seçmek, o modelin desteklediği ayarları gösterir. Kullanılabilir tek model `muse-video-2.0`'tır; ayarları aşağıda listelenmiştir.

### muse-video-2.0 Girdileri

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `reference_images` | En fazla 20 referans görseli. Tek bir görsel ilk kare olarak kullanılır. Genişletilebilir yuva: görselleri `image_1` ile `image_20` arasına bağlayın. | AUTOGROW | Evet | En fazla 20 görsel |
| `reference_audios` | En fazla 5 referans ses klibi. Genişletilebilir yuva: ses kliplerini `audio_1` ile `audio_5` arasına bağlayın. | AUTOGROW | Evet | En fazla 5 ses klibi |
| `prompt` | Videoyu açıklar. Bağlı girdilere @Image1, @Audio1, ... olarak başvurun; girdi sırasına göre numaralandırılır (en az 1 karakter). | STRING | Evet | Çok satırlı metin (en az 1 karakter) |
| `ratio` | Çıktı videosunun en boy oranı. | COMBO | Evet | `"16:9"`<br>`"9:16"`<br>`"4:3"`<br>`"3:4"`<br>`"1:1"`<br>`"21:9"` |
| `duration` | Çıktı videosunun saniye cinsinden uzunluğu (varsayılan: 10). | INT | Evet | 4 ile 30 arası |
| `seed` | Düğümün yeniden çalıştırılıp çalıştırılmayacağını belirleyen tohum; API'de tohum yoktur, bu nedenle bu değerden bağımsız olarak gerçek sonuçlar deterministik değildir (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası |

**Not:** İstem en az bir karakter içermelidir. `seed` parametresi yalnızca düğümün ne zaman yeniden çalışacağını kontrol eder; API'ye gönderilmez, bu nedenle üretilen sonuçlar deterministik değildir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `VIDEO` | Sesli olarak üretilen video. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MetaMuseVideoApi/tr.md)

---
**Source fingerprint (SHA-256):** `a5a4706c27a9c39f4441c0017a294efdf8ee9354b6becf3234aa7964f8e6eda8`
