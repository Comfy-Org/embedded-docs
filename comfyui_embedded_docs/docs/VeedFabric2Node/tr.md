# VEED Fabric 2.0

VEED Fabric 2.0 ile hareketsiz bir görüntüyü ve konuşma parçasını konuşan, dudakları senkronize edilmiş bir videoya dönüştürür. 5 dakikaya kadar uzun çekimler için tasarlanmıştır; video, sesin uzunluğu kadar olur.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `image` | Yüzü net görünen görüntü. Video 16:9, 9:16, 1:1 veya 3:2 ya da 2:3 oranlarına yakın olur; görüntü, bu oranlardan en yakınına kırpılır. | IMAGE | Evet | - |
| `audio` | Dudak senkronizasyonu uygulanacak konuşma, 1 ile 300 saniye arası. Video uzunluğunu belirler. | AUDIO | Evet | 1 ile 300 saniye arası |
| `resolution` | Çıktı çözünürlüğü. Varsayılan: `"1080p"`. | COMBO | Evet | `"720p"`<br>`"1080p"`<br>`"2k"` |
| `seed` | Seed, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. Varsayılan: 42. | INT | Evet | 0 ile 2147483647 arası |

**Kısıtlamalar ve davranış:**

* Konuşma parçası 1 ile 300 saniye arasında olmalıdır; video, sesin uzunluğu kadar olur.
* Görüntü, desteklenen en yakın en boy oranına kırpılır: 16:9, 9:16, 1:1, 3:2 veya 2:3.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `VIDEO` | Konuşan video: konuşma parçasına uyacak şekilde canlandırılmış girdi görüntüsü. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/VeedFabric2Node/tr.md)

---
**Source fingerprint (SHA-256):** `47a63f668e3a532db689874bd6e6b60c8ce62043cafdc5c77dff67d83faf509c`
