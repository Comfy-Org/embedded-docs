# Flux Video Yükseltme (Eski)

Flux Video Upscale, FLUX süper çözünürlüğünü kullanarak bir video klibini 1.5 ile 3 kat arasında büyütür. Yaratıcı modda ince ayrıntıları geri kazandırır ve oluşturur; hassas modda kaynağı değiştirmeden keskinleştirir.

**Not:** Bu düğüm, kaynak kodunda kullanımdan kaldırılmış olarak işaretlenmiştir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-----------|-----------|----------|--------|
| `video` | 1:4 ile 4:1 arasında en boy oranına sahip, 60 saniyeye kadar kaynak klip; 61 saniyeye kadar olan klipler 60 saniyeye kesilir. Çıktı, kaynak kare hızını 30 fps'e kadar korur (60 fps, 30 fps olur) ve kare başına yaklaşık 14.4 megapiksel ile sınırlandırılır. | VIDEO | Evet | 60 saniyeye kadar süre; 1:4 ile 4:1 arası en boy oranı |
| `upscale_factor` | Kaynağa göre çıktı boyutu. Çok büyük kaynaklar, kare başına üst sınır nedeniyle istenen çarpandan daha az büyütülür. (varsayılan: 2.0) | FLOAT | Evet | 1.5 ile 3.0 arası (adım: 0.1) |
| `mod` | 'creative', ince ayrıntıları geri kazandırır ve oluşturur; üretilmiş görüntüler, dokular ve manzaralar için en iyisidir. 'precise', kaynağı değiştirmeden keskinleştirir; yüzler, ürünler ve gerçek çekimler içindir. (varsayılan: "creative") | COMBO | Evet | "creative"<br>"precise" |
| `istem` | Geliştirilmiş ayrıntıyı yönlendiren, tam cümlelerle klibin isteğe bağlı açıklaması; 'creative' modu üç veya daha az sözcükten oluşan ifadeleri yok sayar. Nötr bir büyütme için boş bırakın. (varsayılan: boş) | STRING | Evet | Çok satırlı metin |
| `auto_downscale` | Alanı 2560x1440 pikselden büyük kaynakları giriş sınırına sığacak şekilde otomatik olarak küçültür. En boy oranı korunur; daha küçük videolara dokunulmaz. (varsayılan: true) | BOOLEAN | Evet | true<br>false |
| `safety_tolerance` | Moderasyon toleransı; 0 en katı değerdir. (varsayılan: 2, gelişmiş parametre) | INT | Evet | 0 ile 4 arası |
| `seed` | Düğümün yeniden çalıştırılıp çalıştırılmayacağını belirlemek için tohum değeri; FLUX kendi tohumunu seçer, bu nedenle gerçek sonuçlar bu değerden bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 4294967295 arası |

Not: Kaynak video, 1:4 ile 4:1 arasında en boy oranına sahip ve 60 saniyeye kadar uzunlukta olmalıdır. `auto_downscale` devre dışı bırakılırsa ve video alanı 2560x1440 pikseli aşarsa düğüm bir hata verir. Çıktı, kaynak kare hızını 30 fps'e kadar korur (60 fps, 30 fps olur) ve kare başına yaklaşık 14.4 megapiksel ile sınırlandırılır; bu nedenle çok büyük kaynaklar istenen çarpandan daha az büyütülebilir. Çıktının her bir kenarı en az 130 piksel uzunluğunda olmalıdır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-----------|-----------|-----------|
| `video` | Büyütülmüş video klibi. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/FluxVideoUpscaleNode/tr.md)

---
**Source fingerprint (SHA-256):** `55e3e816b3524cfebe21eca86c13de94af5a2f0566fd2b0369cb65351e1cf426`
