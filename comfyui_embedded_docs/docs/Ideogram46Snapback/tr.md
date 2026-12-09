# Ideogram 4.6 Snapback

Ideogram 4.6 Snapback düğümü, bir düzenlemenin değiştirmediği pikselleri referans görüntüden geri yükler; böylece değişmeyen alanlar tekrarlanan düzenlemeler boyunca kaymaz. Değişen alanlar, `change_threshold` üzerinde bulanıklaştırılmış bir fark olarak bulunur ve yumuşatılmış kenarla düzenlemeye geri karıştırılır. Referans boyutunun 32'nin katlarına aşağı yuvarlanmış hâlinde oluşturulan bir düzenleme, önce referans boyutuna yeniden boyutlandırılır; diğer tüm boyutlardaki görüntüler değişmeden geçirilir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `image` | Kodu çözülmüş düzenleme. | IMAGE | Evet | Yok |
| `reference` | Düzenlenen görüntü, yani düzenlemenin ilk referansı. | IMAGE | Evet | Yok |
| `mask` | Düzenlenmiş pikselleri her zaman koruyan alanlar. | MASK | Hayır | Yok |
| `change_threshold` | Bulanıklaştırma sonrası ölçülen, 0 ile 255 ölçeğindeki ortalama RGB farkı; bu değerden itibaren bir piksel değişmiş sayılır (varsayılan: 15.0). Gelişmiş girdi. | FLOAT | Evet | 0.0 ile 255.0 arası (adım: 0.5) |
| `blur` | Eşikten önce ölçülen fark görüntüsünün piksel cinsinden Gauss sigma değeri (varsayılan: 8.0). Gelişmiş girdi. | FLOAT | Evet | 0.0 ile 64.0 arası (adım: 0.5) |
| `feather` | Değişen alanlardan referansa geri karışımın piksel cinsinden genişliği (varsayılan: 60.0). Gelişmiş girdi. | FLOAT | Evet | 0.0 ile 512.0 arası (adım: 1.0) |
| `shade_match` | Düzenlemenin renklerini, değişen alanların hemen dışındaki referansla eşleşecek şekilde kaydır (varsayılan: True). Gelişmiş girdi. | BOOLEAN | Evet | True<br>False |

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `image` | Değişmeyen pikselleri referanstan geri yüklenmiş düzenlenmiş görüntü. | IMAGE |

## Kısıtlamalar ve Sınırlamalar

- Hiçbir piksel eşiği geçmediğinde ve hiçbir maske bağlı olmadığında, referans değiştirilmeden döndürülür.
- Ton eşleştirme, değişen alanların çevresindeki halkada 50'den fazla piksel gerektirir; daha küçük değişiklik bölgeleri renk kaydırması olmadan karıştırılır.
- Referans toplu işinin ilk görüntüsü, toplu işteki her görüntü için kullanılır ve maskeler dizine göre eşleştirilir; fazladan görüntüler için son maske yeniden kullanılır.

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46Snapback/tr.md)

---
**Source fingerprint (SHA-256):** `26aea1d416009557e88680fb8e3f1c6ec8f0851f046a98f6b0aff0e54c895cd8`
