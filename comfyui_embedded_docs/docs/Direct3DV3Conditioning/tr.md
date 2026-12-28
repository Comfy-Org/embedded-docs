# Direct3D-V3 Koşullandırma

Direct3D-V3 Conditioning düğümü, referans görüntüleri kodlar ve mesh'i ilk Direct3D-V3 aşamasının seyrek yapısına vokselleştirir. Aşamalar 512, 1024 ve 1536'dır; her birinin kendi modeli vardır. Kaskad bunlardan herhangi birinde başlayabilir ve Direct3D-V3 Upsample Stage düğümü sonraki aşamaları hazırlar.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `clip_vision` | Görüntüleri kodlamak için kullanılan DINOv3 ViT-H/16+ görüntü modeli. | CLIP_VISION | Evet | N/A |
| `çözünürlük` | Bu aşamanın SDF ızgarası; aynı çözünürlükteki modeli kullanın. Görüntüler sonraki aşamalar için de kodlanır (varsayılan: `"512"`). | COMBO | Evet | `"512"`<br>`"1024"`<br>`"1536"` |
| `mesh` | Ön görüntünün yöneliminde kaba mesh. | MESH | Evet | N/A |
| `front_image` | Mesh ile hizalanmış ön görüntü. Kil render'ları veya normal harita görüntüleri en fazla yüzey ayrıntısını verir; yalnızca renkli bir fotoğrafta boyanmış ayrıntılar büyük ölçüde kaybolur. | IMAGE | Evet | N/A |
| `front_mask` | Ön plan maskesi, ör. Remove Background'dan. Maske yoksa görüntünün tamamı özne olarak alınır. | MASK | Hayır | N/A |
| `left_image` | Karakterin sol tarafı, tam karşıdan görülecek şekilde ve ön görüntü gibi aydınlatılmış. Her adım ayrıca her ek görünümden mesh tahmin eder ve yüzeyin o görünüme baktığı yerlerde bunu harmanlar. | IMAGE | Hayır | N/A |
| `left_mask` | Sol görüntünün ön plan maskesi. | MASK | Hayır | N/A |
| `back_image` | Karakterin arka tarafı, tam karşıdan görülecek şekilde ve ön görüntü gibi aydınlatılmış. Her adım ayrıca her ek görünümden mesh tahmin eder ve yüzeyin o görünüme baktığı yerlerde bunu harmanlar. | IMAGE | Hayır | N/A |
| `back_mask` | Arka görüntünün ön plan maskesi. | MASK | Hayır | N/A |
| `right_image` | Karakterin sağ tarafı, tam karşıdan görülecek şekilde ve ön görüntü gibi aydınlatılmış. Her adım ayrıca her ek görünümden mesh tahmin eder ve yüzeyin o görünüme baktığı yerlerde bunu harmanlar. | IMAGE | Hayır | N/A |
| `right_mask` | Sağ görüntünün ön plan maskesi. | MASK | Hayır | N/A |
| `üst_görüntü` | Karakterin üst kısmı, sırtı görüntünün üstünde olacak şekilde tam yukarıdan görülür ve ön görüntü gibi aydınlatılmıştır. Her adım ayrıca her ek görünümden mesh tahmin eder ve yüzeyin o görünüme baktığı yerlerde bunu harmanlar. | IMAGE | Hayır | N/A |
| `üst_mask` | Üst görüntünün ön plan maskesi. | MASK | Hayır | N/A |
| `alt_görüntü` | Karakterin alt kısmı, sırtı görüntünün üstünde olacak şekilde tam aşağıdan görülür ve ön görüntü gibi aydınlatılmıştır. Her adım ayrıca her ek görünümden mesh tahmin eder ve yüzeyin o görünüme baktığı yerlerde bunu harmanlar. | IMAGE | Hayır | N/A |
| `alt_mask` | Alt görüntünün ön plan maskesi. | MASK | Hayır | N/A |

**Not:** Ek görünüm girdileri (left, back, right, top, bottom) isteğe bağlıdır ve gelişmiş olarak işaretlenmiştir. Mask girdileri, görüntü boyutundan farklı olduklarında görüntü boyutuna enterpole edilir. Çözünürlüğü seçilen aşamayla eşleşen modeli kullanın.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `pozitif` | Bu aşamanın kodlanmış görüntüleri ve vokselleştirilmiş seyrek yapısıyla pozitif koşullandırma. | CONDITIONING |
| `negatif` | Bu aşama için negatif koşullandırma. | CONDITIONING |
| `LATENT` | Bu aşama için üretilen latent; bir örnekleyiciye beslenir, örneklenen latent Upsample Stage düğümüne aktarılır. | LATENT |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Direct3DV3Conditioning/tr.md)

---
**Source fingerprint (SHA-256):** `e3bf8f397b3581fbe08ce02e695516605fded4bf5d5698ff2362e0cff51b43ce`
