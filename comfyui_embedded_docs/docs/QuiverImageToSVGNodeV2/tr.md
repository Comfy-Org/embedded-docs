# Quiver Görüntüyü SVG'ye Dönüştür

Quiver AI ile raster bir görüntüyü ölçeklenebilir vektör grafiğe (SVG) dönüştürün. Görüntü Quiver AI'nin API'sine gönderilir ve API vektörleştirilmiş sonucu döndürür.

Bir `model` seçmek, aşağıda listelenen modele özgü parametreleri gösterir.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|---------|--------|
| `model` | SVG vektörleştirme için kullanılacak model. | DYNAMIC_COMBO | Evet | `"arrow-2"`<br>`"arrow-2-telos"`<br>`"arrow-2.5"`<br>`"arrow-2.5-telos"` |
| `image` | Vektörleştirilecek girdi görüntüsü. | IMAGE | Evet | Yok |
| `auto_crop` | Baskın özneye otomatik olarak kırp. Gelişmiş parametre (varsayılan: False). | BOOLEAN | Evet | `True`<br>`False` |
| `target_size` | Vektörleştirmeden önce girdi görüntüsüne uygulanan kare yeniden boyutlandırma, piksel cinsinden. 0 kaynak boyutu korur; bu, zorla yeniden boyutlandırmaya kıyasla daha temiz vektörleştirme sağlar. 128'in altındaki diğer tüm değerler 128'e sabitlenir. Bu, çıktı tuvalini ayarlamaz; bunun için `width` ve `height` kullanın. Gelişmiş parametre (varsayılan: 0). | INT | Evet | 0 ile 4096 arası |
| `width` | Çıktı SVG tuvalinin (viewBox) genişliği, kullanıcı birimleri cinsinden. Çıktı boyutunu ve en-boy oranını kontrol etmek için hem `width` hem de `height` değerlerini ayarlayın; modelin seçmesine izin vermek için herhangi birini 0 bırakın, bu genellikle kare bir tuval verir. Gelişmiş parametre (varsayılan: 0). | INT | Evet | 0 ile 8192 arası |
| `height` | Çıktı SVG tuvalinin (viewBox) yüksekliği, kullanıcı birimleri cinsinden. Çıktı boyutunu ve en-boy oranını kontrol etmek için hem `width` hem de `height` değerlerini ayarlayın; modelin seçmesine izin vermek için herhangi birini 0 bırakın, bu genellikle kare bir tuval verir. Gelişmiş parametre (varsayılan: 0). | INT | Evet | 0 ile 8192 arası |
| `seed` | Düğümün yeniden çalıştırılıp çalıştırılmayacağını belirlemek için seed; gerçek sonuçlar seed değerinden bağımsız olarak deterministik değildir. Bu parametre "control after generate" işlevine sahiptir (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası |

### Modele Özgü Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|---------|--------|
| `reasoning_effort` | Modelin çizimden önce ne kadar akıl yürütme harcayacağı. Daha yüksek seviyeler ayrıntıyı iyileştirir ve daha fazla token harcar. (varsayılan: `"high"`). | COMBO | Evet | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"` |
| `temperature` | Rastgelelik kontrolü. Daha yüksek değerler rastgeleliği artırır. `"arrow-2-telos"` veya `"arrow-2.5-telos"` modelleri tarafından kullanılmaz. Gelişmiş parametre (varsayılan: 1.0). | FLOAT | Evet | 0.0 ile 2.0 arası (adım: 0.1) |
| `top_p` | Nucleus örnekleme parametresi. `"arrow-2-telos"` veya `"arrow-2.5-telos"` modelleri tarafından kullanılmaz. Gelişmiş parametre (varsayılan: 1.0). | FLOAT | Evet | 0.05 ile 1.0 arası (adım: 0.05) |
| `presence_penalty` | Token varlık cezası. `"arrow-2-telos"` veya `"arrow-2.5-telos"` modelleri tarafından kullanılmaz. Gelişmiş parametre (varsayılan: 0.0). | FLOAT | Evet | -2.0 ile 2.0 arası (adım: 0.1) |

**Not:** `target_size` vektörleştirmeden önce uygulanır ve çıktı tuvalini değiştirmez. Modelin tuval boyutunu seçmesine izin vermek için `width` veya `height` değerini 0 bırakın.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-----------|----------|-----------|
| `SVG` | Vektörleştirilmiş SVG çıktısı. | SVG |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/QuiverImageToSVGNodeV2/tr.md)

---
**Source fingerprint (SHA-256):** `3531975fd46f5514e6d13b73bbbda413b7a08d8e36afeea73945ae7ea68d7216`
