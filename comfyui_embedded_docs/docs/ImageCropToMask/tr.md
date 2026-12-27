# Görüntüyü Maskeye Göre Kırp

Bir görüntüyü maskesinin sınırlayıcı kutusuna kırpar ve düz bir arka plan rengi üzerinde ortalanmış bir özne üretir. Düğüm, maskelenmiş görüntüyü seçilen arka plan üzerine birleştirir ve sonucu belirtilen çıktı boyutlarına yeniden boyutlandırır; bu da onu sabit çözünürlükte ortalanmış, arka planı olmayan bir özne bekleyen 3B işlem hatları için uygun hale getirir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `görüntüler` | Kırpılacak giriş görüntüsü veya görüntü toplu işi. | IMAGE | Evet | — |
| `maskeler` | Özne alanını tanımlayan maske veya maske toplu işi. Tek bir maske tüm görüntülere uygulanır; aksi takdirde maske toplu iş boyutu görüntü toplu iş boyutuyla eşleşmelidir. Maske çözünürlüğü görüntü çözünürlüğünden farklıysa maske eşleşmesi için otomatik olarak yeniden boyutlandırılır. | MASK | Evet | — |
| `genişlik` | Piksel cinsinden çıktı genişliği. (varsayılan: 1024) | INT | Evet | 64 ile 4096 arası (adım: 8) |
| `yükseklik` | Piksel cinsinden çıktı yüksekliği. (varsayılan: 1024) | INT | Evet | 64 ile 4096 arası (adım: 8) |
| `pad_factor` | Maskenin sınırlayıcı kutusu çevresindeki ek kenar boşluğu, çarpan olarak. (varsayılan: 1.0) | FLOAT | Evet | 1.0 ile 2.0 arası (adım: 0.01) |
| `grow_mask` | Kırpmadan önce maskeyi bu kadar piksel büyütün veya küçültün. Pozitif değerler maskeyi genişletir, negatif değerler daraltır. (varsayılan: 0) | INT | Evet | -32 ile 32 arası (adım: 1) |
| `arka plan` | Maskelenmiş öznenin arkasındaki arka plan rengi. (varsayılan: #000000) | COLOR | Evet | — |

Not: Kırpma bölgesi maskenin sınırlayıcı kutusunda ortalanır ve en boy oranı `width` / `height` ile eşleşir. Düğüm, ters çevrilmiş bir maskeyi otomatik olarak algılar ve düzeltir (kenarlık boyunca ön plan pikselleri, merkezde arka plan). Maske hiç ön plan pikseli içermiyorsa düğüm ters çevrilmiş maskeyi dener; bu da boşsa bir uyarı günlüğe kaydeder ve tüm görüntüyü kırpar. Maske toplu iş boyutu görüntü toplu iş boyutuyla eşleşmediğinde ve tek bir maske olmadığında bir hata oluşturulur.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-------------|
| `görüntüler` | Kırpılmış birleşik görüntüler (seçilen arka plan rengi üzerinde maskelenmiş özne), `width` x `height` boyutlarına yeniden boyutlandırılır. Toplu iş boyutu giriş görüntü toplu iş boyutuyla eşleşir. | IMAGE |
| `masks` | Öznenin kırpılmış maskesi, `width` x `height` boyutlarına yeniden boyutlandırılır ve çıktı görüntüleriyle hizalanır. Toplu iş boyutu giriş görüntü toplu iş boyutuyla eşleşir. | MASK |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ImageCropToMask/tr.md)

---
**Source fingerprint (SHA-256):** `8cc34a2cbea327f1e4037f8b5cb6473c36083307b732211da6e66e1dd28c3be9`
