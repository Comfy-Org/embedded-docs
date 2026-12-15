# FLUX 3.1 Image

FLUX 3.1 Image, Black Forest Labs' FLUX 3.1 ile bir istemden görüntü oluşturur veya 10 adede kadar referans görseli düzenler ve birleştirir. Bağlı referanslara görsel 1, görsel 2 vb.; Create Bounding Boxes düğümünden gelen kutulara ise `<box_1>`, `<box_2>` olarak başvurun. `mode` girdisi maliyet ile kalite arasında denge kurar ve isteğe bağlı maske, değişikliği görsel 1'in bir bölümüyle sınırlar.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Ne oluşturulacağı veya yapılacak düzenleme. Bağlı referans görsellerine görsel 1, görsel 2 vb. olarak başvurun. (varsayılan: "") | STRING | Evet | 1 ile 32768 karakter arası |
| `images` | Referans görselleri için büyütülebilir yuva; toplamda en fazla 10 veya maske kullanıldığında 9 bağlayın. Maske ve "match image 1", görsel 1'e uygulanır. | IMAGE | Hayır | 0 ile 10 görsel arası |
| `mask` | Görsel 1'in beyaz alanları değişebilir, siyah alanlar olduğu gibi kalır. Görsel 1'in en-boy oranına sahip olmalıdır. | MASK | Hayır | - |
| `bounding_boxes` | Nesneleri veya metni yerleştiren Create Bounding Boxes düğümünden isteğe bağlı kutular. Konumlar çıktı çerçevesine göredir ve bir tıklama, bir nesneyi o noktaya, çerçevenin yaklaşık %10'u boyutunda yerleştirir. | ARRAY | Hayır | 0 ile 32 kutu arası |
| `mode` | `quality` metin, çok sayıda referans ve ince ayrıntıda daha iyidir; `fast` daha düşük maliyetlidir. (varsayılan: "quality") | COMBO | Evet | `"fast"`<br>`"quality"` |
| `aspect_ratio` | `auto`, istemden bir oran seçer veya tek bir referansı izler; `match image 1`, görsel 1'in çerçevelemesini korur. (varsayılan: "auto") | COMBO | Evet | `"auto"`<br>`"match image 1"`<br>`"21:9"`<br>`"2:1"`<br>`"16:9"`<br>`"3:2"`<br>`"7:5"`<br>`"4:3"`<br>`"5:4"`<br>`"1:1"`<br>`"4:5"`<br>`"3:4"`<br>`"5:7"`<br>`"2:3"`<br>`"9:16"`<br>`"1:2"`<br>`"9:21"` |
| `resolution` | Çıktı boyutu: 1K 1 megapiksel, 1.5K 2 MP, 2K 4 MP, 2.5K 8 MP, 3.5K 12 MP ve 4K 16 MP'dir. `match image 1`, görsel 1'in boyutunu 4K'ya kadar korur. (varsayılan: "2K") | COMBO | Evet | `"1K"`<br>`"1.5K"`<br>`"2K"`<br>`"2.5K"`<br>`"3.5K"`<br>`"4K"`<br>`"match image 1"` |
| `grounding` | Modelin web'de gerçekleri ve referans görsellerini aramasına izin verin. `auto`, istem gerektirdiğinde arar; `force` her zaman arar ve `off` hiçbir zaman aramaz. (varsayılan: "auto") | COMBO | Evet | `"off"`<br>`"auto"`<br>`"force"` |
| `seed` | Seed, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar seed'den bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 4294967295 arası |
| `safety_tolerance` | Moderasyon toleransı; 0 en katı değerdir. (varsayılan: 4) | INT | Evet | 0 ile 4 arası |

`safety_tolerance` gelişmiş bir girdidir ve `seed`, arayüzde Control After Generate kontrollerini içerir.

Referans görselleri istek gönderilmeden önce yüklenir. Tek bir yuva bir toplu iş taşıyabilir ve her toplu işin her karesi 10 görsel sınırına dahil edilir.

"match image 1" ve maske, bağlı bir görsel 1 gerektirir. "match image 1" ile çerçeveleme en fazla 8:1 olabilir ve `resolution` için kullanılması, görsel 1'in en az 0.25 megapiksel olmasını gerektirir.

Bir maske bağlıyken en fazla 9 görsel bağlayın, `aspect_ratio` değerini `auto` veya `match image 1` olarak tutun, maskeye görsel 1'in en-boy oranını verin ve sonucun görsel 1'in alanının üç katından büyük olmamasını bekleyin.

Görüntülenen fiyat `mode` ve `resolution` değerlerine bağlıdır: 1K'da `fast` için $0.02145 ile 4K'da `fast` için $0.1573 arasında ve 1K'da `quality` için $0.0429 ile 4K'da `quality` için $0.4004 arasında.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `IMAGE` | FLUX 3.1 sonucundan indirilen oluşturulmuş görüntü. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Flux31ImageNode/tr.md)

---
**Source fingerprint (SHA-256):** `bea27cf5504ad071ca9607a92398e7c222541313736cbb33eaa57a3ddaea5553`
