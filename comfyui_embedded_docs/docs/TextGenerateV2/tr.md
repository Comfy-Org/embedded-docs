# Metin Oluştur

Generate Text düğümü, bir istemden metin üretmek için CLIP modeli kullanır. Daha eski tek ekli düğümün aksine, ek bağlam olarak büyütülebilir görsel, video ve ses dosyası yığınlarını kabul eder; böylece tek bir düğümde tam bir referans kümesi besleyebilirsiniz. Çıktı uzunluğunu, örneklemenin kullanılıp kullanılmayacağını ve modelin kendi sohbet şablonunun ve düşünme modunun uygulanıp uygulanmayacağını kontrol edersiniz. Bağlı bir model durumu, sohbeti turlar arasında taşır.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `clip` | İstemi tokenize etmek ve metni üretmek için kullanılan CLIP modeli. | CLIP | Evet | - |
| `istem` | Üretimi yönlendiren istem. Birden çok satırı ve dinamik istemleri destekler (varsayılan: boş dize). | STRING | Evet | - |
| `görüntüler` | `image1` ile `image50` arasındaki, en fazla 50 görselden oluşan büyütülebilir grup; model için görsel bağlam olarak kullanılır. | AUTOGROW | Hayır | 0 ile 50 görsel arası |
| `videolar` | `video1` ile `video100` arasındaki, en fazla 100 video girdisinden oluşan büyütülebilir grup. Her video, 24 FPS olduğu varsayılan ve dahili olarak modelin kare hızına alt örneklenen bir kareler yığınıdır. | AUTOGROW | Hayır | 0 ile 100 video arası |
| `sesler` | `audio1` ile `audio100` arasındaki, en fazla 100 ses girdisinden oluşan büyütülebilir grup; model için ses bağlamı olarak kullanılır. | AUTOGROW | Hayır | 0 ile 100 ses dosyası arası |
| `max_length` | Üretilecek maksimum token sayısı (varsayılan: 512). | INT | Evet | 1 ile 32768 arası |
| `sampling_mode` | `on` çıktıyı örnekler ve aşağıdaki örnekleme parametrelerini gösterir. `off` rastgele örnekleme olmadan açgözlü üretim yapar. | DYNAMIC_COMBO | Evet | `"on"`<br>`"off"` |
| `düşünme` | Model destekliyorsa düşünme modunda çalışır (varsayılan: False). | BOOLEAN | Hayır | True veya False |
| `use_default_template` | Modelde varsa yerleşik sistem istemini veya sohbet şablonunu kullanır (varsayılan: True). Gelişmiş parametre. | BOOLEAN | Hayır | True veya False |
| `mtp` | Kontrol noktasının çoklu token tahmini başlığıyla spekülatif kod çözme. MTP ağırlıkları olmadan etkisi yoktur. `"auto"` taslak derinliğini ve genişliğini gözlemlenen token eşleşmelerine ve yürütme maliyetine uyarlar; `"2"` ile `"5"` sabit bir taslak derinliği belirler; `tree` modları ise hem genişliği hem de derinliği sabitler. Örneklenen çıktı doğru dağılımda kalır ancak aynı seed için MTP olmayan çıktıdan farklıdır (varsayılan: `"auto"`). | COMBO | Hayır | `"auto"`<br>`"off"`<br>`"2"`<br>`"3"`<br>`"4"`<br>`"5"`<br>`"tree2s1"`<br>`"tree2s2"`<br>`"tree3s1"`<br>`"tree4s1m8"` |
| `system_prompt` | Modelin sohbet şablonundaki sistem isteminin yerine geçer. Varsayılan şablon kullanılmadığında yok sayılır. Düğüme yazmak yerine bir STRING girdisi bağlayın (varsayılan: boş). | STRING | Hayır | - |
| `model_state` | Bu model durumunun tuttuğu sohbeti sürdürür ve bu turla genişletir. İstem tek bir metin turu olmalıdır. | MODEL_STATE | Hayır | - |

### Örnekleme Parametreleri (`sampling_mode` `"on"` olduğunda)

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `temperature` | Çıktının rastgeleliğini kontrol eder. Düşük değerler çıktıyı daha öngörülebilir, yüksek değerler daha yaratıcı yapar (varsayılan: 0.7). | FLOAT | Evet | 0.01 ile 2.0 arası |
| `top_k` | Örnekleme havuzunu en olası K sonraki token ile sınırlar. 0 değeri filtreyi devre dışı bırakır (varsayılan: 64). | INT | Evet | 0 ile 1000 arası |
| `top_p` | Çekirdek örnekleme: kümülatif olasılığı bu değere ulaşan en olası tokenlerden oluşan en küçük kümeyi korur (varsayılan: 0.95). | FLOAT | Evet | 0.0 ile 1.0 arası |
| `min_p` | Bir tokenin havuzda kalması için ulaşması gereken minimum olasılık (varsayılan: 0.05). | FLOAT | Evet | 0.0 ile 1.0 arası |
| `repetition_penalty` | Tekrarı azaltmak için zaten üretilmiş tokenleri cezalandırır. 1.0 değeri ceza uygulamaz (varsayılan: 1.05). | FLOAT | Evet | 0.0 ile 5.0 arası |
| `presence_penalty` | Yeni tokenleri metinde şimdiye kadar görünüp görünmediklerine göre cezalandırır ve modeli yeni konulara geçmeye teşvik eder (varsayılan: 0.0). | FLOAT | Evet | 0.0 ile 5.0 arası |
| `seed` | Yeniden üretilebilir sonuçlar için rastgele sayı üretecini başlatmakta kullanılan sayı (varsayılan: 0). | INT | Evet | 0 ile 18446744073709551615 arası |

**Not:** Bir sohbeti sürdürmek için önceki bir tur tarafından veya Save Model State tarafından döndürülen bir `model_state` bağlayın: tur o duruma eklenir ve bir kopyası döndürülür, böylece aynı durum yeniden kullanılabilir. Durum zaten bir sohbet tutuyorsa `system_prompt` tekrar gönderilmez.

**Not:** Yukarıdaki örnekleme parametreleri yalnızca `sampling_mode` `"on"` olduğunda bulunur. `"off"` ile düğüm, rastgele örnekleme olmadan metin üretir ve parametreler gizlenir.

**Not:** Modelin çıktısı `<think>` ile bir akıl yürütme bloğu açtığında düğüm bunu ayırır: `generated_text` yanıtı taşır ve `thinking`, açılış etiketi kaldırılmış akıl yürütmeyi taşır. Aksi takdirde `generated_text` modelin ürettiği her şeyi taşır ve `thinking` boştur. `max_length` nedeniyle kesilen akıl yürütme `generated_text` içinde kalır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
| --- | --- | --- |
| `generated_text` | Modelin ürettiği metin; varsa akıl yürütme bloğu `thinking` çıktısına ayrılmıştır. | STRING |
| `thinking` | Modelin ürettiği akıl yürütme bloğu; açılış `<think>` etiketi kaldırılmıştır. Model akıl yürütme bloğu üretmediğinde boştur. | STRING |
| `model_state` | Bu turla genişletilmiş girdi durumunun bir kopyası; girdi olduğu gibi bırakılır. | MODEL_STATE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextGenerateV2/tr.md)

---
**Source fingerprint (SHA-256):** `ce78d42f206895853e4687514e80bef6d6f8fa4d69c574a4b5110565ddb88e83`
