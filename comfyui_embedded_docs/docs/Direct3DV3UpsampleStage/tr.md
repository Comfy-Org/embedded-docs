# Direct3D-V3 Yükseltme Aşaması

Direct3D-V3 Upsample Stage düğümü, kaskadın bir sonraki aşamasını önceki aşamanın örneklenmiş latent'inden kurar: latent'i çözer ve ilk aşamanın görüntü özelliklerini yeniden kullanarak mesh'i daha yüksek çözünürlükte vokselleştirir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `pozitif` | Önceki aşamanın pozitif koşullandırması. | CONDITIONING | Evet | N/A |
| `örnekler` | Önceki aşamanın örneklenmiş latent'i. | LATENT | Evet | N/A |
| `çözünürlük` | Bu aşamanın SDF ızgarası; aynı çözünürlükteki modeli kullanın (varsayılan: `"1024"`). | COMBO | Evet | `"1024"`<br>`"1536"` |

**Not:** Pozitif girdi bir Direct3D-V3 Conditioning düğümünden veya önceki bir Upsample Stage'den gelmelidir; aksi takdirde düğüm bir hata verir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `pozitif` | Bu aşama için pozitif koşullandırma. | CONDITIONING |
| `negatif` | Bu aşama için negatif koşullandırma. | CONDITIONING |
| `LATENT` | Bu aşama için üretilen latent; bir örnekleyiciye beslenir, örneklenen latent sonraki Upsample Stage'e aktarılır. | LATENT |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Direct3DV3UpsampleStage/tr.md)

---
**Source fingerprint (SHA-256):** `2cde6240d7960bac894d1783dffb9397108798f4e68ab4f79cd3fce62808dff7`
