# Meta Muse Video Düzenleme

Meta Muse Video Edit, Meta'nın Muse Video modelini kullanarak bir metin istemiyle yönlendirilen mevcut videoları düzenler veya onları takip eder. Referans görüntüleri ve ses klipleri isteğe bağlıdır; istem, bağlı girdilere @Video1, @Image1, @Audio1 vb. olarak atıfta bulunabilir.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model` | Kullanılacak model. | DYNAMIC_COMBO | Evet | `"muse-video-2.0"` |

Listeden bir model seçmek, o modelin desteklediği ayarları gösterir. Kullanılabilir tek model `muse-video-2.0`'tır; ayarları aşağıda listelenmiştir.

### muse-video-2.0 Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `reference_videos` | Düzenlenecek veya takip edilecek 1-5 video. Üzerinde işlem yapılacak olanı @Video1, @Video2, ... olarak adlandırın; istemin adlandırmadığı videoların tümü sırayla kullanılır. Girdi videosunun saniyesi başına faturalandırılır. Genişletilebilir yuva: videoları `video_1` ile `video_5` arasına bağlayın. | AUTOGROW | Evet | 1 ile 5 video arası |
| `reference_images` | En fazla 20 referans görüntüsü. Tek bir görüntü ilk kare olarak kullanılır. Genişletilebilir yuva: görüntüleri `image_1` ile `image_20` arasına bağlayın. | AUTOGROW | Evet | En fazla 20 görüntü |
| `reference_audios` | En fazla 5 referans ses klibi. Genişletilebilir yuva: ses kliplerini `audio_1` ile `audio_5` arasına bağlayın. | AUTOGROW | Evet | En fazla 5 ses klibi |
| `prompt` | Videoyu açıklar. Bağlı girdilere @Image1, @Video1, @Audio1, ... olarak atıfta bulunun; bunlar girdi sırasına göre numaralandırılır (en az 1 karakter). | STRING | Evet | Çok satırlı metin (en az 1 karakter) |
| `ratio` | Çıktı videosunun en boy oranı. | COMBO | Evet | `"16:9"`<br>`"9:16"`<br>`"4:3"`<br>`"3:4"`<br>`"1:1"`<br>`"21:9"` |
| `duration` | Çıktı videosunun saniye cinsinden uzunluğu (varsayılan: 10). | INT | Evet | 4 ile 30 arası |
| `seed` | Düğümün yeniden çalışıp çalışmayacağını belirlemek için tohum; API'de tohum yoktur, bu nedenle bu değerden bağımsız olarak gerçek sonuçlar deterministik değildir (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası |

**Not:** Her girdi videosu 24 fps olmalı, en az 4 saniye uzunluğunda olmalı, MP4 olarak kodlandığında en fazla 50 MB olmalı ve şu boyutlardan biri olmalıdır: 1280x720, 720x1280, 960x720, 720x960, 720x720 veya 1680x720. Girdi videoları birlikte en fazla 30 saniye sürmelidir. İstem en az bir karakter içermelidir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `VIDEO` | Ses içeren düzenlenmiş veya oluşturulmuş video. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MetaMuseVideoEditApi/tr.md)

---
**Source fingerprint (SHA-256):** `cc824af2ee7d98d903b56e68d0a739e193b4929b3e49739ef4604b95282a1cb6`
