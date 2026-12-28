# Pruna P-Video-2 Pro Replace

Pruna P-Video-2 Pro Replace ile bir videodaki bir veya iki kişiyi fotoğraflarınızdaki kişilerle değiştirin. Videonun hareketi, kamera hareketi ve sesi korunur ve çıktı 24 fps'te oluşturulur.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `video` | Kaynak video, 1 ile 120 saniye arasında uzunlukta ve 1:4 ile 4:1 arasında en boy oranına sahip. | VIDEO | Evet | 1 ile 120 saniye arası; en boy oranı 1:4 ile 4:1 arası |
| `images` | Her yeni kişi için bir fotoğraf. İki fotoğraf iki kişi içindir: istem olmadan kişileri soldan sağa değiştirirler ve video yalnızca bir kişi gösteriyorsa ikinci bir kişi eklenir. | AUTOGROW | Evet | 1 ile 2 görsel arası |
| `prompt` | İsteğe bağlı: kimin kime dönüşeceği. Video birkaç kişi veya kesme içeriyorsa, her çekimde kimin değiştirileceğini belirtin, örneğin "Her çekimde yalnızca genç kadını görsel 1'deki kadınla değiştirin. Yaşlı adamı değiştirmeden bırakın." (varsayılan: boş) En fazla 5000 karakter. | STRING | Evet | En fazla 5000 karakter |
| `resolution` | Çıktı çözünürlüğü (varsayılan: `"768p"`). | COMBO | Evet | `"480p"`<br>`"768p"`<br>`"1080p"`<br>`"2k"`<br>`"4k"` |
| `seed` | Tohum, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar tohumdan bağımsız olarak deterministik değildir (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası<br>Adım: 1 |

**Notlar:**

- Yeni kişinin en az bir fotoğrafını bağlayın; hiçbir fotoğraf bağlı değilse düğüm bir hata verir.
- Kaynak video 1 ile 120 saniye arasında uzunlukta ve 1:4 ile 4:1 arasında en boy oranına sahip olmalıdır. İstem en fazla 5000 karakter kabul eder.
- Kaynak videoda bir ses parçası varsa çıktıda korunur.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
| --- | --- | --- |
| `video` | Kişilerin değiştirildiği video. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/PrunaReplaceNode/tr.md)

---
**Source fingerprint (SHA-256):** `fdc507c234137b3894d21dc7eef80319604985011ad71d0f8abaddae513fab08`
