# TextGenerateLTX2Prompt

TextGenerateLTX2Prompt düğümü, kısa bir kullanıcı istemini LTX-2 serisi video modelleriyle video üretmeye uygun ayrıntılı, görsel-işitsel bir açıklamaya genişletir. Otomatik olarak göreve özgü sistem talimatları ekler, biçimlendirilmiş istemi bir dil modeline gönderir ve geliştirilmiş metni döndürür. İsteğe bağlı bir referans görüntü sağlandığında düğüm görüntüden videoya moduna geçer ve istemi o görüntünün içeriğinden başlayarak genişletir.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `clip` | Metin kodlama için kullanılan CLIP modeli. Düğüm, eşleşen talimatları seçmek için modelin tokenizer adını kontrol eder: Gemma 4 tabanlı modeller LTX-2.4 biçimini kullanır, diğer modeller ise LTX-2 (Gemma 3) biçimini kullanır. | CLIP | Evet | - |
| `istem` | Ayrıntılı bir video üretim istemine genişletilecek sahneyi veya kavramı tanımlayan ham metin girdisi. | STRING | Evet | - |
| `görsel` | Videonun ilk karesi olarak kullanılan isteğe bağlı girdi görüntüsü. Sağlandığında düğüm görüntüden videoya moduna geçer ve kullanıcı istemini görüntünün içeriğine göre genişleten bir sistem istemi kullanır. | IMAGE | Hayır | - |
| `video` | Ek bağlam olarak kullanılan isteğe bağlı video girdisi. Dil modeline görüntü grubu olarak iletilir; 24 FPS olduğu varsayılır ve dahili olarak modelin kare hızına alt örneklenir. | IMAGE | Hayır | - |
| `ses` | Üretim için ek bağlam olarak kullanılabilen isteğe bağlı ses girdisi. | AUDIO | Hayır | - |
| `maksimum_uzunluk` | Dil modelinin üretebileceği maksimum token sayısı (varsayılan: 512). | INT | Evet | 1 ile 32768 arası |
| `örnekleme_modu` | Metin üretimi sırasında rastgele örnekleme kullanılıp kullanılmayacağını kontrol eder. `"on"` olarak ayarlandığında aşağıdaki örnekleme parametreleri kullanılabilir hale gelir; `"off"` ile düğüm, rastgele örnekleme olmadan metin üretir. | DYNAMIC_COMBO | Evet | `"on"`<br>`"off"` |
| `düşünme` | Etkinleştirildiğinde, modelin yanıtlamadan önce akıl yürütmesi talimatı verilir. Akıl yürütme bloğu `generated_text` yerine `thinking` çıktısında döndürülür (varsayılan: False). | BOOLEAN | Hayır | True/False |
| `use_default_template` | Etkinleştirildiğinde, düğüm biçimlendirme için varsayılan sohbet şablonunu kullanır (varsayılan: True). Gelişmiş ayar. | BOOLEAN | Hayır | True/False |
| `mtp` | Spekülatif kod çözme. `"auto"`, kullanılabilir olduğunda uyarlanabilir yerel MTP kullanır ve taslak derinliğini ve genişliğini gözlenen token eşleşmelerine ve yürütme maliyetine göre uyarlar; `"2"` ile `"5"` arası sabit bir taslak derinliği belirler; `tree` modları ise hem genişliği hem derinliği sabitler. `"dflash8"` ve `"dflash16"`, paketle birlikte gelen DFlash doğrulama genişliğini sabitler; `"dflash auto"` ise bunlar arasında uyarlanır. `"off"` sıradan oluşturmayı kullanır. Yerel MTP modları, MTP ağırlıkları olmayan kontrol noktalarında etkili olmaz. `"dflash8"`, `"dflash16"` ve `"dflash auto"` için DFlash taslak oluşturucu içeren bir kontrol noktası gerekir ve yoksa hata verir (DFlash taslak oluşturucu, yerel MTP başlığı olmadan da çalışır); `"dflash16"` ayrıca 16 satır doğrulamasını destekleyen bir arka uç gerektirir. Örneklenen çıktı, aynı seed değeri için sıradan oluşturmadan farklıdır (varsayılan: `"auto"`). | COMBO | Hayır | `"auto"`<br>`"off"`<br>`"dflash8"`<br>`"dflash16"`<br>`"dflash auto"`<br>`"2"`<br>`"3"`<br>`"4"`<br>`"5"`<br>`"tree2s1"`<br>`"tree2s2"`<br>`"tree3s1"`<br>`"tree4s1m8"` |
| `system_prompt` | Yerleşik LTX-2 sistem istemini değiştirir. Boş bırakılırsa düğüm kendi talimatlarını kullanır: `image` bağlıysa görüntüden videoya istemi, aksi halde metinden videoya istemi. Düğümde yazmak yerine bir STRING girdisi bağlayın (varsayılan: boş). | STRING | Hayır | - |

### Örnekleme Parametreleri (`sampling_mode` "on" olduğunda)

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
| --- | --- | --- | --- | --- |
| `temperature` | Çıktının rastgeleliğini kontrol eder. Düşük değerler çıktıyı daha öngörülebilir, yüksek değerler daha yaratıcı yapar (varsayılan: 0.7). | FLOAT | Evet | 0.01 ile 2.0 arası |
| `top_k` | Örnekleme havuzunu, olasılığı en yüksek ilk K sonraki token ile sınırlar. 0 değeri bu filtreyi devre dışı bırakır (varsayılan: 64). | INT | Evet | 0 ile 1000 arası |
| `top_p` | Çekirdek örnekleme kullanır: kümülatif olasılığı bu değere ulaşan en olası tokenların en küçük kümesini tutar. (varsayılan: 0.95) | FLOAT | Evet | 0.0 ile 1.0 arası |
| `min_p` | Dikkate alınacak token'lar için minimum olasılık eşiği belirler (varsayılan: 0.05). | FLOAT | Evet | 0.0 ile 1.0 arası |
| `repetition_penalty` | Tekrarı azaltmak için zaten üretilmiş token'ları cezalandırır. 1.0 değeri hiçbir ceza uygulamaz (varsayılan: 1.05). | FLOAT | Evet | 0.0 ile 5.0 arası |
| `seed` | Yeniden üretilebilir sonuçlar için rastgele sayı üretecini başlatmak üzere kullanılan bir sayı (varsayılan: 0). | INT | Evet | 0 ile 18446744073709551615 arası |
| `presence_penalty` | Yeni token'ları, metinde şimdiye kadar görünüp görünmediklerine göre cezalandırır ve modeli yeni konulardan bahsetmeye teşvik eder (varsayılan: 0.0). | FLOAT | Hayır | 0.0 ile 5.0 arası |

**Not:** Yukarıdaki örnekleme parametreleri yalnızca `sampling_mode` "on" olarak ayarlandığında etkindir ve düğüm arayüzünde görünür. "off" olarak ayarlandığında hiçbir örnekleme parametresi kullanılamaz ve düğüm, rastgele örnekleme olmadan metin üretir.

**Not:** Düğümün davranışı girdilerine göre değişir:

- Bir `image` sağlanırsa, üretilen istem, istemin görüntünün içeriğine göre nasıl genişletileceğini açıklayan bir sistem istemi kullanılarak görüntüden videoya görevi için biçimlendirilir. Görüntü sağlanmazsa, biçimlendirme, istemi ayrıntılı bir video üretim açıklamasına genişleten bir sistem istemi kullanılarak metinden videoya görevi için yapılır.
- CLIP tokenizer'ının adı "gemma4" içeriyorsa, düğüm LTX-2.4 sistem istemlerini ve Gemma 4 sohbet biçimini kullanır. Aksi takdirde LTX-2 (Gemma 3) sistem istemlerini ve sohbet biçimini kullanır.
- `thinking`, bir Gemma 4 modeliyle etkinleştirildiğinde model akıl yürütme kanalında açılır; devre dışı bırakıldığında model doğrudan son yanıt kanalında açılır. Gemma 4 olmayan modeller için `thinking`, temel üretim adımına iletilir.
- Bir `system_prompt`, seçilen modun (görüntüden videoya veya metinden videoya) yerleşik talimatlarını değiştirir; boş olduğunda yerleşik istem kullanılır.
- Akıl yürütme bloğu `generated_text` yerine `thinking` çıktısında döndürülür.
- Dil modeli kullanılabilir metin üretmezse, düğüm bunun yerine özgün `prompt` değerini döndürür.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
| --- | --- | --- |
| `generated_text` | Dil modeli tarafından üretilen geliştirilmiş video üretim istemi; akıl yürütme bloğu `thinking` çıktısına ayrılır. Sonuç boşsa, özgün kullanıcı istemi döndürülür. | STRING |
| `thinking` | Modelin ürettiği akıl yürütme bloğu; açılış `<think>` etiketi çıkarılmıştır. Model akıl yürütme bloğu üretmediyse boştur; Gemma 4 modellerinde akıl yürütme bloğu yalnızca `thinking` etkinleştirildiğinde beklenir. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextGenerateLTX2Prompt/tr.md)

---
**Source fingerprint (SHA-256):** `48b073d5733b437855b0cc0dfdc1f7e60391e33b39c35ff87904c2fc109d8035`
