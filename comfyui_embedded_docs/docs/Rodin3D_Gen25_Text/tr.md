# Rodin 3D Gen-2.5 - Metinden 3D'ye

## Genel Bakış

Rodin Gen-2.5 API'sini kullanarak bir metin isteminden 3D model oluşturun. Üretim hızı ile çıktı kalitesini dengelemek için farklı kalite modları (Fast, Regular veya Extreme-High) arasından seçim yapabilirsiniz.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `istem` | 3D model için metin istemi. | STRING | Evet | 1 ile 1024 karakter arası |
| `mod` | Üretim kalitesi ve hız modu. "Fast" en hızlıdır, "Extreme-High" en yüksek kaliteyi üretir ancak daha uzun sürer. | COMBO | Evet | `"Fast"`<br>`"Regular"`<br>`"Extreme-High"` |
| `malzeme` | Oluşturulan 3D model için materyal stili. | COMBO | Evet | `"PBR"`<br>`"Matte"`<br>`"Shiny"` |
| `geometri_dosya_formatı` | Çıktı 3D modeli için dosya formatı. | COMBO | Evet | `"glb"`<br>`"obj"`<br>`"stl"`<br>`"usdz"` |
| `doku_modu` | Doku üretim modu. "None" doku üretmez, "Generated" standart dokular oluşturur, "Generated+HD" yüksek çözünürlüklü dokular oluşturur. | COMBO | Evet | `"None"`<br>`"Generated"`<br>`"Generated+HD"` |
| `tohum` | Tekrarlanabilir sonuçlar için rastgele tohum. Aynı girdilerle aynı tohumu kullanmak aynı çıktıyı üretir. | INT | Evet | 0 ile 2147483647 arası |
| `TAPose` | Oluşturulan modele T-pose (kolların yana açılması) uygulanıp uygulanmayacağı. | BOOLEAN | Evet | True / False |
| `hd_doku` | Model için yüksek çözünürlüklü dokular oluşturulup oluşturulmayacağı. | BOOLEAN | Evet | True / False |
| `doku_aydınlatma_kaldır` | Modele doku iyileştirmesi (gelişmiş doku kalitesi) uygulanıp uygulanmayacağı. | BOOLEAN | Evet | True / False |
| `eklenti_highpack` | Standart sürüme ek olarak modelin yüksek çokgenli bir sürümünün oluşturulup oluşturulmayacağı. | BOOLEAN | Evet | True / False |
| `bbox_genişlik` | Sınırlayıcı kutunun dünya birimlerindeki genişliği. | INT | Evet | 1 ile 1000 arası |
| `bbox_yükseklik` | Sınırlayıcı kutunun dünya birimlerindeki yüksekliği. | INT | Evet | 1 ile 1000 arası |
| `bbox_uzunluk` | Sınırlayıcı kutunun dünya birimlerindeki uzunluğu. | INT | Evet | 1 ile 1000 arası |
| `yükseklik_cm` | Oluşturulan modelin santimetre cinsinden yüksekliği. | INT | Evet | 1 ile 300 arası |

**Not:** `prompt` parametresi 1 ile 1024 karakter arasında olmalıdır. `seed` parametresi belirtilmezse varsayılan olarak 0 (rastgele) değerini alır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `model_dosyası` | Belirtilen formatta oluşturulan 3D model dosyası. | FILE3DANY |
| `rodin_task_id` | Bu üretimin görev kimliği. Model dosyasını yeniden yüklemek yerine `rodin_task_id` kabul eden sonraki bir Rodin düğümüne iletin. | RODIN_TASK_ID, STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Rodin3D_Gen25_Text/tr.md)

---
**Source fingerprint (SHA-256):** `906963b189eb1088346644e350079796874d1d1ddc4ae6ef00395a47582ac173`
