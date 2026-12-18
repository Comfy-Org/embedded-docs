# Rodin 3D Gen-2.5 - Görüntüden 3D'ye

## Genel Bakış

Bu düğüm, Rodin Gen-2.5 API'sini kullanarak bir ile beş referans görselinden 3D model üretir. Üretim hızı ile maliyeti dengelemek için Fast, Regular veya Extreme-High kalite modları arasında seçim yapabilirsiniz.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|----------|--------|
| `görüntüler` | Bir ile beş arasında girdi görseli. Birden fazla görsel sağlandığında ilk görsel malzemeler için kullanılır. | IMAGE | Evet | 1 ile 5 görsel arası |
| `mod` | Üretim kalite modu. Daha yüksek kalite modları daha iyi sonuçlar üretir ancak daha yüksek maliyetlidir. | COMBO | Evet | `"Fast"`<br>`"Regular"`<br>`"Extreme-High"` |
| `materyal` | Üretilen 3D model için malzeme türü. | COMBO | Evet | `"PBR"`<br>`"Matte"` |
| `geometri_dosya_formatı` | 3D model geometrisi için çıktı dosya biçimi. | COMBO | Evet | `"glb"`<br>`"obj"`<br>`"stl"`<br>`"usdz"` |
| `doku_modu` | Doku üretim modu. "Original" girdi dokularını korur, "Clean" bunları kaldırır ve "Style" stilize bir doku uygular. | COMBO | Evet | `"Original"`<br>`"Clean"`<br>`"Style"` |
| `tohum` | Yeniden üretilebilir sonuçlar için rastgele tohum. Aynı çıktıyı almak için aynı tohumu kullanın. | INT | Evet | 0 ile 2147483647 arası |
| `TAPose` | Üretilen modele T-pose uygulanıp uygulanmayacağı. | BOOLEAN | Evet | True / False |
| `hd_doku` | Yüksek çözünürlüklü doku haritası üretilip üretilmeyeceği. | BOOLEAN | Evet | True / False |
| `doku_aydınlatma` | Doku üretiminden önce girdi görsellerinden aydınlatmanın kaldırılıp kaldırılmayacağı. | BOOLEAN | Evet | True / False |
| `orijinal_alfa_kullan` | Girdi görsellerindeki orijinal alfa kanalının kullanılıp kullanılmayacağı. | BOOLEAN | Evet | True / False |
| `ek_highpack` | Standart sürüme ek olarak modelin yüksek çokgenli bir sürümünün üretilip üretilmeyeceği. | BOOLEAN | Evet | True / False |
| `bbox_genişliği` | Üretilen model için sınırlayıcı kutunun santimetre cinsinden genişliği. | INT | Evet | 1 ile 1000 arası |
| `bbox_yüksekliği` | Üretilen model için sınırlayıcı kutunun santimetre cinsinden yüksekliği. | INT | Evet | 1 ile 1000 arası |
| `bbox_uzunluğu` | Üretilen model için sınırlayıcı kutunun santimetre cinsinden uzunluğu. | INT | Evet | 1 ile 1000 arası |
| `yükseklik_cm` | Üretilen modelin santimetre cinsinden yüksekliği. | INT | Evet | 1 ile 300 arası |

**Görsel Sayısı Notu:** Düğüm 1 ile 5 arasında görsel kabul eder. Bir görsel grubu sağlarsanız (ör. 4 görsellik bir grup), gruptaki her görsel ayrı bir girdi görseli olarak değerlendirilir. 5'ten fazla görsel sağlamak hatayla sonuçlanır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-----------|----------|-----------|
| `model_dosyası` | Seçilen geometri biçimindeki üretilmiş 3D model dosyası. | FILE3D |
| `rodin_task_id` | Bu üretimin görev kimliği. Model dosyasını yeniden yüklemek yerine bunu `rodin_task_id` kabul eden daha sonraki bir Rodin düğümüne aktarın. | RODIN_TASK_ID, STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Rodin3D_Gen25_Image/tr.md)

---
**Source fingerprint (SHA-256):** `0b61e4282c24ac517661af110137ffeadd874b06069672e8c8f46c2a79fa9c63`
