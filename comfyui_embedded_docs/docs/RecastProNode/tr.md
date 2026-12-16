# Recast Pro

Bir videodaki bir veya iki kişiyi ya da hayvanı, videonun hareketini, kamerasını, kesmelerini ve sesini koruyarak fotoğraflarınızdakilerle değiştirir. Kaynak klibi ve 1 ile 10 arasında referans fotoğraf bağlayın; isteğe bağlı bir istem, kimin kime dönüşeceğini belirtir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|----------|--------|
| `video` | Kaynak video, 5 ile 45 saniye uzunluğunda, en az 256x256. | VIDEO | Evet | 5 ile 45 saniye arası |
| `reference_images` | Yeni kişi veya hayvanın ya da iki yeni kişi veya hayvanın 1 ile 10 arasında fotoğrafı; en az 256x256 ve 0.4 ile 2.5 arasında en boy oranına sahip. İstem olmadan, tüm fotoğraflar aynı kişiyi veya hayvanı göstermelidir. | AUTOGROW | Evet | 1 ile 10 görsel arası |
| `prompt` | İsteğe bağlı: kimin kime dönüşeceği. Fotoğraflara @Image1, @Image2, ... olarak başvurun; ör. 'Soldaki adamı @Image1 ile ve kadını @Image2 ile değiştirin.' Her fotoğrafı adlandırın ya da hiçbirini adlandırmayın. En fazla iki kişi veya hayvan. Varsayılan: boş dize. | STRING | Evet | 0 ile 20000 karakter arası |
| `keep_original_outfit` | Açık: yeni kişiler, değiştirdikleri kişilerin kıyafetlerini her zaman korur. Kapalı: istem, fotoğraflardaki kıyafeti talep etmedikçe onlar da bunları korur. Varsayılan: False. | BOOLEAN | Evet | True<br>False |
| `resolution` | Çıktı çözünürlüğü. Varsayılan: `"720p"`. | COMBO | Evet | `"480p"`<br>`"720p"`<br>`"1080p"` |
| `seed` | `seed`, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar `seed` değerinden bağımsız olarak deterministik değildir. Varsayılan: 42. | INT | Evet | 0 ile 2147483647 arası |

**Kısıtlamalar ve davranış:**

* Kaynak video 5 ile 45 saniye uzunluğunda ve en az 256x256 piksel olmalıdır.
* Her referans fotoğraf en az 256x256 piksel ve 0.4 ile 2.5 arasında bir en boy oranına sahip olmalıdır.
* İstem herhangi bir fotoğrafı adlandırdığında, bağlı her fotoğraf adlandırılmalıdır ve bağlı sayıyı aşan bir ad hata verir. Geçerli seçenekler yalnızca her fotoğrafı adlandırmak veya hiçbirini adlandırmamaktır.
* İstem 20000 karakterle sınırlıdır.
* Çıktı en fazla iki kişi veya hayvanı kapsar; kaynak klibin hareketi, kamera hareketi, kesmeleri ve sesi korunur.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-----------|----------|-----------|
| `video` | Sonuç videosu: kişilerin veya hayvanların referans fotoğraflarınızla değiştirildiği kaynak klip. | VIDEO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/RecastProNode/tr.md)

---
**Source fingerprint (SHA-256):** `3146b6b577ef6874d0f7bea76e4e854e8d72bea821313a800832e0cab803aff5`
