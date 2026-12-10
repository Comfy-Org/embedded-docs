# Ideogram 4.6 Snapback

Ideogram 4.6 Snapback düğümü, bir düzenlemenin değiştirmediği pikselleri referans görüntüden geri yükler; böylece değişmeyen alanlar tekrarlanan düzenlemelerde kaymaz. Bir piksel, bulanıklaştırılmış farkı `change_threshold` değerine ulaştığında değişmiş sayılır ve değişen alanlar yumuşak bir kenarla düzenlemeye geri karıştırılır. Düğüm, referans boyutuyla zaten eşleşen bir düzenlemeyi ve referans boyutunun 32'nin katlarına aşağı yuvarlanmış haliyle eşleşen (önce referans boyutuna yeniden boyutlandırılan) bir düzenlemeyi işler; diğer boyutlar değiştirilmeden geçer. Değişmeyen pikseller referanstan kopyalanır; ancak değişen alanların çevresindeki yumuşatılmış kenarda düzenlemenin bir kısmı karışmış olarak kalır.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `görüntü` | Çözümlenmiş düzenleme. | IMAGE | Evet | N/A |
| `referans` | Düzenlenen görüntü, yani düzenlemenin ilk referansı. | IMAGE | Evet | N/A |
| `maske` | Her zaman düzenlenmiş pikselleri koruyan alanlar. 0.5'in üzerindeki maske değeri bir pikseli değişmiş olarak işaretler; `shade_match` etkinleştirildiğinde bu pikseller, orijinal renkleri yerine renk kaydırılmış düzenlemeyi korur. | MASK | Hayır | N/A |
| `change_threshold` | 0 ile 255 ölçeğinde, bulanıklaştırma sonrası ölçülen ve bir pikselin değişmiş sayıldığı ortalama RGB farkı (varsayılan: 15.0). Gelişmiş girdi. | FLOAT | Evet | 0.0 ile 255.0 arası (adım: 0.5) |
| `bulanıklaştırma` | Eşik öncesi ölçülen fark görüntüsünün piksel cinsinden Gauss sigma değeri (varsayılan: 8.0). Gelişmiş girdi. | FLOAT | Evet | 0.0 ile 64.0 arası (adım: 0.5) |
| `kenar yumuşatma` | Değişen alanlardan referansa geri karışımın piksel cinsinden genişliği (varsayılan: 60.0). Gelişmiş girdi. | FLOAT | Evet | 0.0 ile 512.0 arası (adım: 1.0) |
| `shade_match` | Değişen alanların hemen dışında düzenlemenin renklerini referansla eşleşecek şekilde kaydır (varsayılan: True). Gelişmiş girdi. | BOOLEAN | Evet | True<br>False |

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `image` | Değişmeyen pikselleri referanstan alınan düzenlenmiş görüntü; yalnızca değişen alanların çevresindeki yumuşatılmış kenarda düzenlemenin bir kısmı korunur. | IMAGE |

## Kısıtlamalar ve Sınırlamalar

- Hiçbir piksel eşiğe ulaşmadığında ve 0.5'in üzerinde maske bağlı olmadığında, referans değiştirilmeden döndürülür.
- Gölge eşleştirme, değişen alanların etrafındaki halkada 50'den fazla piksel gerektirir; tam olarak 50 pikselden oluşan bir halka renk kaydırması almaz.
- Referans grubunun ilk görüntüsü, gruptaki her görüntü için kullanılır ve maskeler dizine göre eşleştirilir, son maske ekstra görüntüler için yeniden kullanılır.
- Büyük `bulanıklaştırma` değeri küçük görüntülerde hata verir: bulanıklaştırma çekirdeği yaklaşık `blur * 8 + 1` piksel genişliğindedir ve yansıma dolgusu görüntü boyutundan küçük olmalıdır; bu yüzden 256×256 bir görüntüde `bulanıklaştırma` 64 hata üretir. Bu durumda `bulanıklaştırma` değerini düşürün.

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46Snapback/tr.md)

---
**Source fingerprint (SHA-256):** `26aea1d416009557e88680fb8e3f1c6ec8f0851f046a98f6b0aff0e54c895cd8`
