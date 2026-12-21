# Hi3D: Çoklu Görünümden Modele

Hi3D v3.0 ile bir ön görünüm ve isteğe bağlı arka, sol ve sağ görünümlerden 3D model oluşturun. Ek açılar, tek bir resmin gösteremediği yüzeyleri tamamlar. Quality ve Master kademeleri son ağın kaç yüz içereceğini belirler ve sonuç tek bir GLB veya STL dosyasıdır.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `ön` | Nesnenin ön görünümü. Gerekli. | IMAGE | Evet | Tek görüntü |
| `arka` | Nesnenin isteğe bağlı arka görünümü. | IMAGE | Hayır | Tek görüntü |
| `sol` | Nesnenin sol tarafının isteğe bağlı görünümü. | IMAGE | Hayır | Tek görüntü |
| `sağ` | Nesnenin sağ tarafının isteğe bağlı görünümü. | IMAGE | Hayır | Tek görüntü |
| `model` | Kalite kademesi. `"Quality"`, `face_count` değerini 2.000.000 yüze kadar ayarlamanıza izin verir; `"Master"` ise 5.000.000 yüze kadar. Bir kademe seçmek, o kademenin `texture`, `face_count`, `remove_background`, `format` ve `seed` girdilerini gösterir. | DYNAMIC_COMBO | Evet | `"Quality"`<br>`"Master"` |

### Quality Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `texture` | `"geometry only"` dokulandırmayı atlar, `"texture"` renk haritasını ekler, `"texture + PBR"` metalik-pürüzlülük haritası ekler (varsayılan: `"texture + PBR"`). | COMBO | Evet | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `face_count` | Oluşturulan ağdaki yüz sayısı (varsayılan: 2000000). | INT | Evet | 100000 ile 2000000 arası (adım 10000) |
| `remove_background` | Özneyi arka plandan ayırır (varsayılan: True). Arka plan dahil tüm sahneyi oluşturmak için kapatın. | BOOLEAN | Evet | True / False |
| `format` | Çıktı dosyası biçimi (varsayılan: `"GLB"`). STL'de doku yoktur. | COMBO | Evet | `"GLB"`<br>`"STL"` |
| `seed` | Düğümün yeniden çalışıp çalışmayacağını kontrol eden tohum; sonuçlar tohumdan bağımsız olarak deterministik değildir (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası |

### Master Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `texture` | `"geometry only"` dokulandırmayı atlar, `"texture"` renk haritasını ekler, `"texture + PBR"` metalik-pürüzlülük haritası ekler (varsayılan: `"texture + PBR"`). | COMBO | Evet | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `face_count` | Oluşturulan ağdaki yüz sayısı (varsayılan: 5000000). | INT | Evet | 100000 ile 5000000 arası (adım 10000) |
| `remove_background` | Özneyi arka plandan ayırır (varsayılan: True). Arka plan dahil tüm sahneyi oluşturmak için kapatın. | BOOLEAN | Evet | True / False |
| `format` | Çıktı dosyası biçimi (varsayılan: `"GLB"`). STL'de doku yoktur. | COMBO | Evet | `"GLB"`<br>`"STL"` |
| `seed` | Düğümün yeniden çalışıp çalışmayacağını kontrol eden tohum; sonuçlar tohumdan bağımsız olarak deterministik değildir (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası |

**Not:** Yalnızca `front` gereklidir. `back`, `left` ve `right` değerlerinden herhangi bir kombinasyonu bağlayın veya boş bırakın.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `model_3d` | Seçilen biçimde oluşturulan 3D model. | FILE3D |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DMultiViewToModelNode/tr.md)

---
**Source fingerprint (SHA-256):** `76ffb4b80bd3c47e7d32a3a59c10f284ed756083342115194097bae93a459cd5`
