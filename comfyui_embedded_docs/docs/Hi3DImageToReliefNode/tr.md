# Hi3D: Görüntüden Kabartmaya

Bir görüntüyü Hi3D ile yazdırılabilir bir kabartma ağına dönüştürün. Boyutlar milimetre cinsindendir, böylece sonuç doğrudan bir dilimleyiciye gider.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `görüntü` | Kabartmaya dönüştürülecek görüntü. | IMAGE | Evet | Tek görüntü |
| `model` | Hi3D kabartma modeli sürümü (varsayılan: `"pro"`). | COMBO | Evet | `"base"`<br>`"pro"` |
| `genişlik_mm` | Saydam kenar boşlukları dahil tüm görüntünün genişliği, milimetre cinsinden (varsayılan: 40). | INT | Evet | 20 ile 600 arası |
| `yükseklik_mm` | Kabartma yüksekliği, milimetre cinsinden (varsayılan: 1.3). | FLOAT | Evet | 0.1 ile 50.0 arası (adım: 0.1) |
| `stil` | `"emboss"` konuyu yükseltir, `"engrave"` onu içeri doğru oyar (varsayılan: `"emboss"`). | COMBO | Evet | `"emboss"`<br>`"engrave"` |
| `arka plan` | `"remove"` kabartmayı konunun ana hatlarına göre keser, `"keep"` ise onu bir taban plakası üzerine oluşturur. Bir seçenek seçildiğinde kendi girdilerini gösterir. | DYNAMIC_COMBO | Evet | `"remove"`<br>`"keep"` |
| `biçim` | Çıktı dosyası biçimi (varsayılan: `"GLB"`). STL renk içermez. | COMBO | Evet | `"GLB"`<br>`"STL"` |
| `seed` | Düğümün yeniden çalışıp çalışmayacağını kontrol eden tohum; sonuçlar tohumdan bağımsız olarak deterministik değildir (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası |

### Remove Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `strength` | Konunun çevresindeki görüntünün ne kadarının kesilip çıkarılacağı. Daha yüksek değerler daha fazlasını kaldırır (varsayılan: 0.02). | FLOAT | Evet | 0.0 ile 1.0 arası (adım: 0.01) |

### Keep Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `base_shape` | Taban plakasının şekli (varsayılan: `"square"`). | COMBO | Evet | `"square"`<br>`"circle"` |
| `base_thickness_mm` | Taban plakasının kalınlığı, milimetre cinsinden (varsayılan: 1.0). | FLOAT | Evet | 0.1 ile 20.0 arası (adım: 0.1) |

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `model_3d` | Seçilen biçimdeki kabartma ağı. | FILE3D |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DImageToReliefNode/tr.md)

---
**Source fingerprint (SHA-256):** `3ea79075f2625299aa590829c1694948dc1040c3b634c74399d2ad91f264535e`
