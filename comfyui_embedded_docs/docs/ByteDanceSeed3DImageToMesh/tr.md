# ByteDance Seed3D 3.0: Image(s) to Mesh

ByteDance Seed3D 3.0 ile bir nesnenin fotoğraflarını dokusuz bir 3B mesh'e dönüştürün; 3D baskı için veya temel model olarak kullanın. Ön görünüm zorunludur; arka görünüm, ön görünümün gösteremediği tarafı belirler.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `image_front` | Nesnenin ön görünümü. Zorunludur. | IMAGE | Evet | — |
| `image_back` | Nesnenin isteğe bağlı arka görünümü. Arka görünüm, ön görünümün gösteremediği tarafı belirler. | IMAGE | Hayır | — |
| `image_left` | Nesnenin isteğe bağlı sol görünümü. | IMAGE | Hayır | — |
| `image_right` | Nesnenin isteğe bağlı sağ görünümü. | IMAGE | Hayır | — |
| `image_top` | Nesnenin isteğe bağlı üst görünümü. | IMAGE | Hayır | — |
| `image_bottom` | Nesnenin isteğe bağlı alt görünümü. | IMAGE | Hayır | — |
| `geometry_quality` | Mesh ayrıntı düzeyi. İnce yüzey kabartması `high` seviyesinde başlar; `low` ve `medium` modelleri yaklaşık 2 birim genişliğindedir, `high` ve üzeri yaklaşık 1'dir. Bir düzey seçildiğinde `face_count` ve `high` ve üzeri için `geometry_detail` görünür. (varsayılan: `"low"`) | DYNAMIC_COMBO | Evet | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"`<br>`"ultra"` |
| `file_format` | Çıktı mesh biçimi. `glb` bir GLB mesh döndürür; `stl` ve `3mf`, `size_mm` değerine göre ölçeklenmiş baskıya hazır bir dosya döndürür. (varsayılan: `"glb"`) | DYNAMIC_COMBO | Evet | `"glb"`<br>`"stl"`<br>`"3mf"` |
| `seed` | Tohum, düğümün yeniden çalışıp çalışmayacağını belirler; sonuçlar tohumdan bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

### Geometri Kalitesi Girdileri

Bu girdiler `geometry_quality` alanının altında görünür; `geometry_detail` yalnızca `high`, `xhigh` ve `ultra` için gösterilir.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `face_count` | Oluşturulacak yüz sayısı. Sınırlar `geometry_quality` değerine bağlıdır: low 10.000 ile 500.000 arası (varsayılan 300.000), medium 30.000 ile 1.000.000 arası (varsayılan 500.000), high 30.000 ile 2.000.000 arası (varsayılan 1.500.000), xhigh 1.500.000 ile 2.500.000 arası (varsayılan 2.000.000), ultra 2.000.000 ile 3.500.000 arası (varsayılan 2.500.000). Adım 1000. | INT | Evet | `geometry_quality` değerine bağlıdır |
| `geometry_detail` | `micro` ince yüzey ayrıntısını korur; `smooth` daha pürüzsüz yüzeyleri tercih eder. (varsayılan: `"micro"`) | COMBO | Evet | `"micro"`<br>`"smooth"` |

### Dosya Biçimi Girdileri

Bu girdiler `file_format` değeri `stl` veya `3mf` olarak ayarlandığında görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `size_mm` | Modelin en uzun kenarının milimetre cinsinden uzunluğu. (varsayılan: 100) | INT | Evet | 1 ile 1000 arası |

**Not:** Her görüntü, yüklemeden önce en fazla 2.5:1 en-boy oranına beyazla doldurulur ve kısa kenarı 300 pikselin altındaysa büyütülür. Bir görüntü topluluğu, ilk görüntüsü olarak kabul edilir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `model_3d` | Seçilen dosya biçiminde oluşturulan 3B mesh. | FILE3DANY |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeed3DImageToMesh/tr.md)

---
**Source fingerprint (SHA-256):** `a712e922acbb26b117e690864d947995ad7a4e9750194223d77591a1917fb4c1`
