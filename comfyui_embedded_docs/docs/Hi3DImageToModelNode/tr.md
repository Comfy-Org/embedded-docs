# Hi3D: Görüntüden Modele

Hi3D v3.0 ile tek bir görüntüden 3D model oluşturun. Bir kademe seçin: Flash en hızlısıdır ve kendi yüz sayısını belirler; Quality ve Master, son ağ için bir yüz bütçesi ayarlamanıza olanak tanır. Düğüm tek bir dosya döndürür: dokulu bir GLB veya yazdırma için düz bir STL.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|----------|-----------|---------|--------|
| `görüntü` | 3D modele dönüştürülecek nesnenin görüntüsü. | IMAGE | Evet | Tek görüntü |
| `model` | Kalite kademesi. `"Flash"` en hızlısıdır ve kendi yüz sayısını belirler; `"Quality"` ve `"Master"`, `face_count` değerini sırasıyla 2.000.000 ve 5.000.000 yüze kadar ayarlamanıza olanak tanır. Bir kademe seçmek, o kademenin `texture`, `remove_background`, `format` ve `seed` girdilerini gösterir. | DYNAMIC_COMBO | Evet | `"Flash"`<br>`"Quality"`<br>`"Master"` |

### Flash Girdileri

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|----------|-----------|---------|--------|
| `texture` | `"geometry only"` doku eklemeyi atlar, `"texture"` renk haritasını ekler, `"texture + PBR"` metalik-pürüzlülük haritası ekler (varsayılan: `"texture + PBR"`). | COMBO | Evet | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `remove_background` | Özneyi arka plandan ayırır (varsayılan: True). Arka plan dahil tüm sahneyi oluşturmak için kapatın. | BOOLEAN | Evet | True veya False |
| `format` | Çıktı dosya biçimi (varsayılan: `"GLB"`). STL'de doku yoktur. | COMBO | Evet | `"GLB"`<br>`"STL"` |
| `seed` | Düğümün yeniden çalışıp çalışmayacağını kontrol eden tohum; sonuçlar tohumdan bağımsız olarak deterministik değildir (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası |

### Quality Girdileri

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|----------|-----------|---------|--------|
| `texture` | `"geometry only"` doku eklemeyi atlar, `"texture"` renk haritasını ekler, `"texture + PBR"` metalik-pürüzlülük haritası ekler (varsayılan: `"texture + PBR"`). | COMBO | Evet | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `face_count` | Oluşturulan ağdaki yüz sayısı (varsayılan: 2000000). | INT | Evet | 100000 ile 2000000 arası (adım 10000) |
| `remove_background` | Özneyi arka plandan ayırır (varsayılan: True). Arka plan dahil tüm sahneyi oluşturmak için kapatın. | BOOLEAN | Evet | True veya False |
| `format` | Çıktı dosya biçimi (varsayılan: `"GLB"`). STL'de doku yoktur. | COMBO | Evet | `"GLB"`<br>`"STL"` |
| `seed` | Düğümün yeniden çalışıp çalışmayacağını kontrol eden tohum; sonuçlar tohumdan bağımsız olarak deterministik değildir (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası |

### Master Girdileri

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|----------|-----------|---------|--------|
| `texture` | `"geometry only"` doku eklemeyi atlar, `"texture"` renk haritasını ekler, `"texture + PBR"` metalik-pürüzlülük haritası ekler (varsayılan: `"texture + PBR"`). | COMBO | Evet | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `face_count` | Oluşturulan ağdaki yüz sayısı (varsayılan: 5000000). | INT | Evet | 100000 ile 5000000 arası (adım 10000) |
| `remove_background` | Özneyi arka plandan ayırır (varsayılan: True). Arka plan dahil tüm sahneyi oluşturmak için kapatın. | BOOLEAN | Evet | True veya False |
| `format` | Çıktı dosya biçimi (varsayılan: `"GLB"`). STL'de doku yoktur. | COMBO | Evet | `"GLB"`<br>`"STL"` |
| `seed` | Düğümün yeniden çalışıp çalışmayacağını kontrol eden tohum; sonuçlar tohumdan bağımsız olarak deterministik değildir (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası |

**Not:** `"Flash"` için `face_count` girdisi yoktur; yüz sayısını kendisi seçer.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-----------|----------|-----------|
| `3b_model` | Seçilen biçimde oluşturulan 3D model. | FILE3D |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DImageToModelNode/tr.md)

---
**Source fingerprint (SHA-256):** `df3a70b35d8d4d98ab0a7460e9aa7da697eca0a369b3fea9fc0762b92369e043`
