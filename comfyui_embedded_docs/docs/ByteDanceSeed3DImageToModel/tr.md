# ByteDance Seed3D 3.0: Image(s) to Model

ByteDance Seed3D 3.0 ile tek bir nesnenin fotoğraflarını dokulu bir 3D modele dönüştürün. Ön görünüm zorunludur; arka görünüm, ön görünümün gösteremediği tarafı tamamlar. Düğüm ayrıca oluşturulan dokunun temel renk, metalik ve pürüzlülük haritalarını döndürür.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `image_front` | Nesnenin ön görünümü. Zorunludur. | IMAGE | Evet | — |
| `image_back` | Nesnenin isteğe bağlı arka görünümü. Arka görünüm, ön görünümün gösteremediği tarafı tamamlar. | IMAGE | Hayır | — |
| `image_left` | Nesnenin isteğe bağlı sol görünümü. | IMAGE | Hayır | — |
| `image_right` | Nesnenin isteğe bağlı sağ görünümü. | IMAGE | Hayır | — |
| `image_top` | Nesnenin isteğe bağlı üst görünümü. | IMAGE | Hayır | — |
| `image_bottom` | Nesnenin isteğe bağlı alt görünümü. | IMAGE | Hayır | — |
| `geometry_quality` | Ağ ayrıntı düzeyi. İnce yüzey kabartması `high` seviyesinden itibaren başlar; `low` ve `medium` modeller yaklaşık 2 birim, `high` ve üzeri yaklaşık 1 birim genişliğindedir. Bir seviye seçildiğinde `face_count` ve `high` ile üzeri için `geometry_detail` görünür. (varsayılan: `"low"`) | DYNAMIC_COMBO | Evet | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"`<br>`"ultra"` |
| `texture_resolution` | Oluşturulan doku haritalarının çözünürlüğü. (varsayılan: `"4k"`) | COMBO | Evet | `"4k"`<br>`"8k"` |
| `file_format` | 3D model dosyasının biçimi. (varsayılan: `"glb"`) | COMBO | Evet | `"glb"`<br>`"usdz"` |
| `seed` | Seed, düğümün yeniden çalıştırılıp çalıştırılmayacağını belirler; sonuçlar seed değerinden bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

### Geometri Kalitesi Girdileri

Bu girdiler `geometry_quality` öğesinin altında görünür; `geometry_detail` yalnızca `high`, `xhigh` ve `ultra` için gösterilir.

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `face_count` | Oluşturulacak yüz sayısı. Sınırlar `geometry_quality` değerine bağlıdır: low 10.000 ile 500.000 arası (varsayılan 300.000), medium 30.000 ile 1.000.000 arası (varsayılan 500.000), high 30.000 ile 2.000.000 arası (varsayılan 1.500.000), xhigh 1.500.000 ile 2.500.000 arası (varsayılan 2.000.000), ultra 2.000.000 ile 3.500.000 arası (varsayılan 2.500.000). Adım 1000. | INT | Evet | `geometry_quality` değerine bağlıdır |
| `geometry_detail` | `micro` ince yüzey ayrıntısını korur; `smooth` daha pürüzsüz yüzeyleri tercih eder. (varsayılan: `"micro"`) | COMBO | Evet | `"micro"`<br>`"smooth"` |

**Not:** Her görüntü, yüklenmeden önce en fazla 2.5:1 en-boy oranına getirilecek şekilde beyazla doldurulur ve kısa kenarı 300 pikselin altındaysa yükseltilir. Bir görüntü grubu, ilk görüntüsü olarak sayılır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `model_3d` | Seçilen dosya biçimindeki oluşturulan dokulu 3D model. | FILE3DANY |
| `base_color` | Oluşturulan dokunun temel renk haritası. | IMAGE |
| `metallic` | Metalik-pürüzlülük dokusundan alınan metalik harita. | IMAGE |
| `roughness` | Metalik-pürüzlülük dokusundan alınan pürüzlülük haritası. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeed3DImageToModel/tr.md)

---
**Source fingerprint (SHA-256):** `6df8810b9a8e84b3a9c9b596bbdebb3ec027add1d2db5b45d7add2b556513077`
