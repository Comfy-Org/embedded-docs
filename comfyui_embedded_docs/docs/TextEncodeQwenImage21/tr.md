# Qwen Image 2.1 Metin Kodlama

The TextEncodeQwenImage21 düğümü, Qwen-Image 2.1 modeli için bir istem ve negatif istemi kodlar ve isteğe bağlı olarak referans görseller ekler. Referans görseller metin kodlayıcı tarafından görülür ve bir VAE bağlandığında ayrıca diziye eklenen latentler olarak kodlanır; böylece koşullandırma hem metin talimatını hem de görsel referansı taşır. Düğüm, ilk referans görselin boyutuna göre ayarlanmış boş bir latent ile birlikte pozitif ve negatif koşullandırmayı döndürür ve örneklemeye hazırdır.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `clip` | İstemleri tokenize etmek ve kodlamak için kullanılan Qwen-Image 2.1 metin kodlayıcısı. | CLIP | Evet | - |
| `prompt` | Oluşturulacak görseli veya uygulanacak düzenlemeyi tanımlayan metin istemi. Çok satırlı girişi ve dinamik istemleri destekler. | STRING | Evet | Herhangi bir metin |
| `negative_prompt` | Sonucun kaçınması gerekenleri tanımlayan metin istemi. Çok satırlı girişi ve dinamik istemleri destekler. | STRING | Evet | Herhangi bir metin |
| `vae` | Referans görselleri referans latentlere kodlamak için kullanılan VAE. Atlanırsa referans görseller sonucu yalnızca metin kodlayıcı aracılığıyla koşullandırır. | VAE | Hayır | - |
| `resolution` | Referans görseller yaklaşık `resolution` x `resolution` piksele, 32'nin katları olacak şekilde ve en-boy oranı korunarak yeniden boyutlandırılır. 0, her bir referansı 32'nin katına yuvarlanmış kendi boyutunda tutar (varsayılan: 1024). | INT | Evet | 0 ile 4096 arası (adım 32) |
| `images` | Metin kodlayıcı tarafından görülen ve VAE latentleri olarak diziye eklenen referans görseller. Genişletilebilir yuva: en fazla 16 görsel bağlayın (`image_1` ... `image_16`). | IMAGE | Hayır | 0 ile 16 görsel arası |
| `targets` | Bir latentte birlikte oluşturulan hedef görsel sayısı; birkaç hizalı görseli birlikte tahmin etmek için eğitilmiş modeller içindir. (varsayılan: 1) Bu gelişmiş bir ayardır. | INT | Hayır | 1 ile 16 arası |

Boş latent çıktısı, bağlanan ilk referans görselin boyutuna veya referans görsel bağlanmadığında `resolution` değerine göre boyutlandırılır. Bu düğümün döndürdüğü latent üzerinde örnekleme yapın: başka herhangi bir boyut düzenlemeyi kaydırır. Bir VAE bağlandığında, aynı referans latentler hem pozitif hem de negatif koşullandırmaya eklenir; böylece tek bir örnekleyici adımı her ikisini de gürültüsüzleştirebilir. `targets` 1'den büyük olduğunda, latent bu kadar hedef görseli tek bir toplu işte tutar; birkaç hizalı görseli birlikte tahmin etmek için eğitilmiş modeller içindir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
| --- | --- | --- |
| `positive` | İstem için kodlanmış koşullandırma; bir VAE bağlandığında referans latentleri taşır. | CONDITIONING |
| `negative` | Negatif istem için kodlanmış koşullandırma; aynı referans latentleri taşır. | CONDITIONING |
| `latent` | İlk referans görselin boyutunda boş latent veya referans görsel bağlanmadığında 1024 x 1024. | LATENT |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextEncodeQwenImage21/tr.md)

---
**Source fingerprint (SHA-256):** `4b12d9a6e5b9c54e3d46e6bcb12f35fe57f73720071ed538aaefab665ebad2b2`
