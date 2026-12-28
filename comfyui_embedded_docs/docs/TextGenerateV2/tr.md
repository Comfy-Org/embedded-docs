# Metin Oluştur

The Generate Text düğümü, bir istemden metin üretmek için CLIP modeli kullanır. Daha eski tek ekli düğümün aksine, ek bağlam olarak büyütülebilir görsel, video ve ses dosyası yığınlarını kabul eder; böylece tek bir düğümde bütün bir referans kümesi beslenebilir. Çıktı uzunluğunu, örnekleme kullanılıp kullanılmayacağını ve modelin kendi sohbet şablonu ile düşünme modunun uygulanıp uygulanmayacağını kontrol edersiniz. Bağlanan bir model durumu, bir konuşmayı turlar arasında taşır.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `clip` | İstemi token'laştırmak ve metni oluşturmak için kullanılan CLIP modeli. | CLIP | Evet | - |
| `istem` | Oluşturmayı yönlendiren istem. Birden çok satırı ve dinamik istemleri destekler (varsayılan: boş dize). | STRING | Evet | - |
| `görüntüler` | Model için görsel bağlam olarak kullanılan, `image1` ile `image50` arasındaki en fazla 50 görselden oluşan büyütülebilir grup. | AUTOGROW | Hayır | 0 ile 50 görsel arası |
| `videolar` | `video1` ile `video100` arasındaki en fazla 100 video girdisinden oluşan büyütülebilir grup. Her video, 24 FPS olduğu varsayılan ve dahili olarak modelin kare hızına alt örneklenen bir kare grubudur. | AUTOGROW | Hayır | 0 ile 100 video arası |
| `sesler` | Model için ses bağlamı olarak kullanılan, `audio1` ile `audio100` arasındaki en fazla 100 ses girdisinden oluşan büyütülebilir grup. | AUTOGROW | Hayır | 0 ile 100 ses dosyası arası |
| `max_length` | Oluşturulacak maksimum token sayısı (varsayılan: 512). | INT | Evet | 1 ile 32768 arası |
| `sampling_mode` | `on` çıktıyı örnekler ve aşağıdaki örnekleme parametrelerini gösterir. `off` rastgele örnekleme olmadan açgözlü biçimde oluşturur. | DYNAMIC_COMBO | Evet | `"on"`<br>`"off"` |
| `düşünme` | Model destekliyorsa düşünme modunda çalışır (varsayılan: False). | BOOLEAN | Hayır | True veya False |
| `use_default_template` | Modelde yerleşik bir sistem istemi veya sohbet şablonu varsa bunu kullanır (varsayılan: True). Gelişmiş parametre. | BOOLEAN | Hayır | True veya False |
| `mtp` | Spekülatif kod çözme. `"auto"`, kullanılabilir olduğunda uyarlanabilir yerel MTP kullanır, aksi halde varsa paketle birlikte gelen DFlash taslak oluşturucuyu kullanır ve taslak derinliğini ve genişliğini gözlenen token eşleşmelerine ve yürütme maliyetine göre uyarlar; `"2"` ile `"5"` arası sabit bir taslak derinliği belirler; `tree` modları ise hem genişliği hem derinliği sabitler. `"dflash8"` ve `"dflash16"`, paketle birlikte gelen DFlash doğrulama genişliğini sabitler; `"dflash auto"` ise bunlar arasında uyarlanır. `"off"` sıradan oluşturmayı kullanır. Yerel MTP modları, MTP ağırlıkları olmayan kontrol noktalarında etkili olmaz. `"dflash8"`, `"dflash16"` ve `"dflash auto"` için DFlash taslak oluşturucu içeren bir kontrol noktası gerekir ve yoksa hata verir (DFlash taslak oluşturucu, yerel MTP başlığı olmadan da çalışır); `"dflash16"` ayrıca 16 satır doğrulamasını destekleyen bir arka uç gerektirir. Örneklenen çıktı, aynı seed değeri için sıradan oluşturmadan farklıdır (varsayılan: `"auto"`). | COMBO | Hayır | `"auto"`<br>`"off"`<br>`"dflash8"`<br>`"dflash16"`<br>`"dflash auto"`<br>`"2"`<br>`"3"`<br>`"4"`<br>`"5"`<br>`"tree2s1"`<br>`"tree2s2"`<br>`"tree3s1"`<br>`"tree4s1m8"` |
| `system_prompt` | Modelin sohbet şablonundaki sistem istemini değiştirir. Varsayılan şablon kullanılmadığında yok sayılır. Düğümde yazmak yerine bir STRING girdisi bağlayın (varsayılan: boş). | STRING | Hayır | - |
| `model_state` | Bu model durumunun tuttuğu konuşmayı sürdürür ve bu tur ile genişletir. İstem tek bir metin turu olmalıdır. | MODEL_STATE | Hayır | - |

### Örnekleme Parametreleri (`sampling_mode` `"on"` olduğunda)

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `temperature` | Çıktının rastgeleliğini kontrol eder. Daha düşük değerler çıktıyı daha öngörülebilir, daha yüksek değerler daha yaratıcı hale getirir (varsayılan: 0.7). | FLOAT | Evet | 0.01 ile 2.0 arası |
| `top_k` | Örnekleme havuzunu, sonraki en olası K token ile sınırlar. 0 değeri filtreyi devre dışı bırakır (varsayılan: 64). | INT | Evet | 0 ile 1000 arası |
| `top_p` | Çekirdek örnekleme: kümülatif olasılığı bu değere ulaşan en olası token'lardan oluşan en küçük kümeyi tutar (varsayılan: 0.95). | FLOAT | Evet | 0.0 ile 1.0 arası |
| `min_p` | Bir token'ın havuzda kalması için ulaşması gereken minimum olasılık (varsayılan: 0.05). | FLOAT | Evet | 0.0 ile 1.0 arası |
| `repetition_penalty` | Tekrarı azaltmak için zaten oluşturulmuş token'ları cezalandırır. 1.0 değeri ceza uygulamaz (varsayılan: 1.05). | FLOAT | Evet | 0.0 ile 5.0 arası |
| `presence_penalty` | Yeni token'ları, metinde şimdiye kadar görünüp görünmediklerine göre cezalandırır ve modeli yeni konulara geçmeye teşvik eder (varsayılan: 0.0). | FLOAT | Evet | 0.0 ile 5.0 arası |
| `seed` | Yeniden üretilebilir sonuçlar için rastgele sayı üretecini başlatmak üzere kullanılan sayı (varsayılan: 0). | INT | Evet | 0 ile 18446744073709551615 arası |

**Not:** Bir konuşmayı sürdürmek için önceki bir turdan veya Save Model State düğümünden döndürülen bir `model_state` bağlayın: tur bu duruma eklenir ve bir kopya döndürülür; böylece aynı durum yeniden kullanılabilir. Durum zaten bir konuşma içeriyorsa `system_prompt` tekrar gönderilmez.

**Not:** Yukarıdaki örnekleme parametreleri yalnızca `sampling_mode` `"on"` olduğunda bulunur. `"off"` ile düğüm, rastgele örnekleme olmadan metin oluşturur ve parametreler gizlenir.

**Not:** Modelin çıktısı `<think>` ile bir akıl yürütme bloğu açtığında düğüm bunu ayırır: `generated_text` yanıtı taşır ve `thinking`, açılış etiketi kaldırılmış akıl yürütmeyi taşır. Aksi durumda `generated_text` modelin ürettiği her şeyi taşır ve `thinking` boştur. `max_length` tarafından kesilen akıl yürütme `generated_text` içinde kalır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
| --- | --- | --- |
| `Oluşturulan metin` | Modelin oluşturduğu metin; varsa akıl yürütme bloğu `thinking` çıktısına ayrılmıştır. | STRING |
| `Düşünme` | Modelin ürettiği akıl yürütme bloğu; açılış `<think>` etiketi kaldırılmıştır. Model bir akıl yürütme bloğu üretmediğinde boştur. | STRING |
| `model_state` | Bu tur ile genişletilmiş girdi durumunun bir kopyası; girdi olduğu gibi bırakılır. | MODEL_STATE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextGenerateV2/tr.md)

---
**Source fingerprint (SHA-256):** `714f5044d4b47be63287151e9e2fe1f0986d69d1e92aaef0e47333e823aad287`
