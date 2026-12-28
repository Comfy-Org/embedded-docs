# MOSS Image

MOSS Image düğümü, MOSS Image API'si ile bir metin isteminden görüntü oluşturur; isteğe bağlı olarak, nesneleri ve metni düzende konumlandıran sınırlayıcı kutularla yönlendirilebilir. Nelerin nereye yerleşeceğini kontrol etmek için Create Bounding Boxes düğümünden kutuları bağlayın.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `istem` | Ne oluşturulacağı. Sınırlayıcı kutularla birlikte genel sahneyi ve stili burada açıklayın. İstem ve kutular birlikte en iyi 10.000 karakterin altında çalışır (varsayılan: boş). | STRING | Evet | 1 ile 32000 karakter arası |
| `bounding_boxes` | Görüntüdeki nesneleri veya metni yerleştiren Create Bounding Boxes düğümünden isteğe bağlı kutular. Konumlar tuvale göre görecelidir; bu nedenle görüntünün en boy oranını belirtin. | ARRAY | Hayır | N/A |
| `model` | SFT, metni daha güvenilir bir şekilde oluşturur. Base, ince ayardan önceki modeldir ve farklı bir görünüme sahiptir (varsayılan: `"MOSS-Image-SFT-1.0"`). | COMBO | Evet | `"MOSS-Image-SFT-1.0"`<br>`"MOSS-Image-Base-1.0"` |
| `aspect_ratio` | Oluşturulan görüntünün en boy oranı (varsayılan: `"1:1"`). | COMBO | Evet | `"21:9"`<br>`"2:1"`<br>`"16:9"`<br>`"3:2"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"2:3"`<br>`"9:16"`<br>`"1:2"`<br>`"9:21"` |
| `çözünürlük` | Çıktı çözünürlüğü seviyesi. 2K boyutları, piksel sayısı olarak 1K'nın yaklaşık iki katıdır (varsayılan: `"1K"`). | COMBO | Evet | `"1K"`<br>`"2K"` |
| `negative_prompt` | Daha az gösterilecek şeyler. Yönlendirme ölçeği 1'de etkisi yoktur (varsayılan: boş). | STRING | Evet | Çok satırlı metin (en fazla 32000 karakter) |
| `prompt_enhance` | MOSS'un istemi daha fazla ayrıntıyla yeniden yazmasına izin verin; bu en çok kısa istemlere yardımcı olur. Sonuçlar o zaman aynı tohumla bile değişir. Sınırlayıcı kutular bağlandığında kullanılmaz ve ücretlendirilmez (varsayılan: False). | BOOLEAN | Evet | False<br>True |
| `tohum` | Oluşturma için tohum (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası |
| `guidance_scale` | İstemi ne kadar yakından takip edeceği. MOSS 3 ile 6 arasını önerir; kısa istemler için daha yüksek değerler (varsayılan: 3.0). | FLOAT | Evet | 1.0 ile 10.0 arası (adım: 0.1) |
| `adımlar` | Daha az adım daha hızlıdır ancak daha az ayrıntılıdır. MOSS en az 50 önerir (varsayılan: 50). | INT | Evet | 1 ile 100 arası |
| `filigran` | Görüntüye "AI generated" filigranı eklenip eklenmeyeceği (varsayılan: False). | BOOLEAN | Evet | False<br>True |

**Not:** İstem en az bir karakter içermelidir ve her iki istem de 32000 karakterle sınırlıdır. Sınırlayıcı kutular bağlandığında, istem kutulardan oluşturulan bir düzen açıklaması olarak gönderilir ve `prompt_enhance` yok sayılır ve ücretlendirilmez.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `IMAGE` | Oluşturulan görüntü. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MossImageNode/tr.md)

---
**Source fingerprint (SHA-256):** `75353d181e379346a63c3f719a308d74aa8c4de1ab0883c9db06f89da5e1c7c9`
