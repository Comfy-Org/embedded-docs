# VEED Fabric H3

VEED Fabric H3 ile durağan bir görüntüyü ve bir konuşma sesini konuşan, dudak senkronizasyonlu bir videoya dönüştürün. İstem; jestleri, nesneleri, duyguyu ve kamera hareketini yönlendirebilir; video görüntünün en-boy oranını korur ve sesin süresi kadar uzun olur.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|----------|-------|
| `image` | Yüzü net görünen görüntü. Video, görüntünün en-boy oranını korur. | IMAGE | Evet | - |
| `audio` | Dudak senkronizasyonu yapılacak konuşma sesi, 1 ile 14 saniye arası. Video uzunluğunu belirler. | AUDIO | Evet | 1 ile 14 saniye arası |
| `prompt` | İsteğe bağlı. Görmek istediğinizi açıklayın: jestler, nesneler, duygu ve tek bir kamera hareketi; örneğin `Bardağı kaldırır, bir yudum alır, sonra konuşmaya devam eder. Sabit kamera.` Konuşulan sözcükleri yazmayın. (varsayılan: `""`) | STRING | Evet | - |
| `seed` | Seed, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |
| `resolution` | Videonun kısa kenarı. Model 768p oluşturur; 1080p ve 2k bu çözünürlükten yükseltilir. (varsayılan: `"768p"`) | COMBO | Evet | `"768p"`<br>`"1080p"`<br>`"2k"` |

**Kısıtlamalar:**

* Görüntü, kısa kenarda en az 128 piksel olmalı ve en-boy oranı 1:4 ile 4:1 arasında olmalıdır.
* Konuşma sesi 1 ile 14 saniye arasında olmalıdır; video uzunluğunu belirler.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `VIDEO` | Konuşan video: konuşma sesiyle eşleşecek şekilde canlandırılmış girdi görüntüsü. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/VeedFabricH3Node/tr.md)

---
**Source fingerprint (SHA-256):** `529b07cda009100b29bbc5bb3ee14fca2f8301eb51ddfc0f5f3fba5233eb0ec3`
