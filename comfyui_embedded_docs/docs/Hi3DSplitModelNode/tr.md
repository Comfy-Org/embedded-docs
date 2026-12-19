# Hi3D: Modeli Böl

Hi3D ile bir modeli yazdırılabilir parçalara ayırın. Her parça tek bir GLB dosyasında ayrı bir mesh olarak geri gelir; böylece bir 3B görüntüleyicide veya dilimleyicide kit olarak açılır.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model_3d` | Bölünecek model. GLB, STL veya OBJ, en fazla 200 MB. | FILE3D | Evet | GLB<br>STL<br>OBJ |
| `mod` | `"character"` bir figürü parça düzenine göre böler, `"general"` herhangi bir modeli şekline göre parçalara böler. Bir mod seçmek kendi girdilerini görünür kılar. | DYNAMIC_COMBO | Evet | `"character"`<br>`"general"` |
| `tohum` | Düğümün yeniden çalışıp çalışmayacağını kontrol eden tohum; sonuçlar tohumdan bağımsız olarak deterministik değildir (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası |

### Karakter Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `template` | Figürü kesmek için parça düzeni (varsayılan: `"6 parts: head, torso, 2 arms, 2 legs"`). | COMBO | Evet | `"2 parts: head, body"`<br>`"3 parts: head, torso with arms, legs"`<br>`"4 parts: head, torso with arms, 2 legs"`<br>`"4 parts: head with torso, 2 arms, legs"`<br>`"5 parts: head with torso, 2 arms, 2 legs"`<br>`"6 parts: head, torso, 2 arms, 2 legs"` |
| `joint` | Parçalar arasındaki bağlantı stili (varsayılan: `"ball"`). | COMBO | Evet | `"none"`<br>`"ball"`<br>`"dovetail"`<br>`"pin"` |
| `merge_joints` | Bağlantıları ayrı parçalar yapmak yerine parçalara ekler (varsayılan: True). `joint` `"none"` olduğunda yok sayılır. | BOOLEAN | Evet | True veya False |

### Genel Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `detail` | Modelin ne kadar ince bölüneceği (varsayılan: `"medium"`). | COMBO | Evet | `"low"`<br>`"medium"`<br>`"high"` |

**Not:** Girdi GLB, STL veya OBJ olmalıdır. Düğüm, yüklemeden önce biçimi kontrol eder ve diğer biçimleri reddeder.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `GLB` | Her parça ayrı bir mesh olarak bulunan tek bir GLB dosyası. | FILE3DGLB |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DSplitModelNode/tr.md)

---
**Source fingerprint (SHA-256):** `d1f50abfffe008c836d4d58146494d8cdd42ba89c130f51b62305032b6851e20`
