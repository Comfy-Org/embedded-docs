# Fish Audio Metinden Konuşmaya

Bu düğüm, Fish Audio metinden sese modellerini kullanarak yazılı metni konuşma sesine dönüştürür. Metne gömülü ipuçlarını destekler: s2.1-pro üzerinde [happy] ve [whispering], s1 üzerinde (happy) ve s3-pro ile drama-3 üzerinde düz dille [directions] ve `<whisper>...</whisper>` sözcük etiketleri. Birden çok ses bağlandığında çok konuşmacılı diyalog @Voice1/@Voice2 etiketlerini kullanır. Dört model kullanılabilir: en fazla beş sesi ve çok konuşmacılı diyaloğu destekleyen s3-pro, drama-3 ve s2.1-pro ile tek isteğe bağlı ses kullanan s1.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `metin` | Konuşmaya dönüştürülecek metin. İki veya daha fazla ses bağlandığında konuşmacı değişikliklerini @Voice1, @Voice2 vb. ile işaretleyin. (varsayılan: boş) | STRING | Evet | Boş olmayan herhangi bir metin |
| `model` | Metinden sese dönüştürme için kullanılacak model. | DYNAMIC_COMBO | Evet | `"s3-pro"`<br>`"drama-3"`<br>`"s2.1-pro"`<br>`"s1"` |
| `seed` | Seed değeri, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. (varsayılan: 42) | INT | Evet | 0 ile 2147483647 arası |

### s3-pro Girdileri

Bu girdiler s3-pro modeli seçildiğinde görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `voices` | Büyütülebilir yuva: 0 ile 5 arasında ses öğesi (`voice0`, `voice1`, ...) bağlayın. Sentez için sesler. Varsayılan ses için boş bırakın. İki veya daha fazla sesle, metindeki konuşmacı değişikliklerini @Voice1, @Voice2 vb. ile işaretleyin. | FISHAUDIO_VOICE | Hayır | 0 ile 5 ses arası |
| `speed` | Konuşma hızı. 1.0 normal, <1.0 daha yavaş, >1.0 daha hızlıdır. (varsayılan: 1.0) | FLOAT | Evet | 0.5 ile 2.0 arası |
| `volume` | Desibel cinsinden ses düzeyi ayarı. 0 değişiklik yok. (varsayılan: 0.0) | FLOAT | Evet | -10.0 ile 10.0 arası |
| `normalize` | İngilizce ve Çince için sayıları ve metni normalleştirir; sayılar ve tarihler için kararlılığı artırır. (varsayılan: true) | BOOLEAN | Evet | true / false |

### drama-3 ve s2.1-pro Girdileri

Bu girdiler `drama-3` veya `s2.1-pro` modeli seçildiğinde görünür. Parametre kümeleri aynıdır.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `voices` | Büyütülebilir yuva: 0 ile 5 arasında ses öğesi (`voice0`, `voice1`, ...) bağlayın. Sentez için sesler. Rastgele bir ses için boş bırakın. İki veya daha fazla sesle, metindeki konuşmacı değişikliklerini @Voice1, @Voice2 vb. ile işaretleyin. | FISHAUDIO_VOICE | Hayır | 0 ile 5 ses arası |
| `temperature` | İfade gücü. Daha yüksek değerler daha çeşitli, daha düşük değerler daha tutarlıdır. (varsayılan: 0.7) | FLOAT | Evet | 0.0 ile 1.0 arası |
| `top_p` | Nucleus örneklemesiyle çeşitlilik. (varsayılan: 0.7) | FLOAT | Evet | 0.01 ile 1.0 arası |
| `speed` | Konuşma hızı. 1.0 normal, <1.0 daha yavaş, >1.0 daha hızlıdır. (varsayılan: 1.0) | FLOAT | Evet | 0.5 ile 2.0 arası |
| `volume` | Desibel cinsinden ses düzeyi ayarı. 0 değişiklik yok. (varsayılan: 0.0) | FLOAT | Evet | -10.0 ile 10.0 arası |
| `normalize` | İngilizce ve Çince için sayıları ve metni normalleştirir; sayılar ve tarihler için kararlılığı artırır. (varsayılan: true) | BOOLEAN | Evet | true / false |

### s1 Girdileri

Bu girdiler s1 modeli seçildiğinde görünür.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `voice` | Sentez için ses. Rastgele bir ses için bağlantısız bırakın. | FISHAUDIO_VOICE | Hayır | İsteğe bağlı tek ses |
| `temperature` | İfade gücü. Daha yüksek değerler daha çeşitli, daha düşük değerler daha tutarlıdır. (varsayılan: 0.7) | FLOAT | Evet | 0.0 ile 1.0 arası |
| `top_p` | Nucleus örneklemesiyle çeşitlilik. (varsayılan: 0.7) | FLOAT | Evet | 0.01 ile 1.0 arası |
| `speed` | Konuşma hızı. 1.0 normal, <1.0 daha yavaş, >1.0 daha hızlıdır. (varsayılan: 1.0) | FLOAT | Evet | 0.5 ile 2.0 arası |
| `volume` | Desibel cinsinden ses düzeyi ayarı. 0 değişiklik yok. (varsayılan: 0.0) | FLOAT | Evet | -10.0 ile 10.0 arası |
| `normalize` | İngilizce ve Çince için sayıları ve metni normalleştirir; sayılar ve tarihler için kararlılığı artırır. (varsayılan: true) | BOOLEAN | Evet | true / false |

**Not:** `text` girdisi boş olmamalıdır. Konuşmacı etiketleri (@Voice1, @Voice2 vb.) büyük/küçük harfe duyarsızdır ve bağlı bir sesi belirtmelidir; bağlı olmayan bir sesi etiketlemek hata oluşturur. İki veya daha fazla ses bağlandığında metin, bağlı her sesi en az bir kez belirtmelidir; aksi halde düğüm eksik etiketleri bildirir. s3-pro üzerinde sesleri boş bırakmak varsayılan sesi kullanır, 1 ses yalnızca o sesi kullanır ve 2 veya daha fazla ses çok konuşmacılı diyaloğu etkinleştirir. drama-3 ve s2.1-pro üzerinde 0 ses bağlamak rastgele bir ses kullanır, 1 ses yalnızca o sesi kullanır ve 2 veya daha fazla ses çok konuşmacılı diyaloğu etkinleştirir. s1 üzerinde isteğe bağlı tek ses kullanılır ve bağlantısız bırakıldığında rastgele bir ses kullanılır. Metne ipuçları yerleştirilebilir: s2.1-pro üzerinde [happy] ve [whispering], s1 üzerinde (happy) ve s3-pro ile drama-3 üzerinde düz dille [directions] ve `<whisper>...</whisper>` sözcük etiketleri. Konuşmacı etiketleri metni başlatmalı veya bir boşluktan sonra gelmeli; ardından sözcük karakteri olmayan bir karakter (boşluk, noktalama işareti ya da simge) veya metnin sonu gelmelidir. Sayıdan hemen sonra bir harf ya da alt çizgi gelirse etiket geçersiz olur; bir rakam daha gelirse numara uzar (`@Voice12` 12. sesi belirtir). @Voice1 ilk bağlanan sesle, @Voice2 ikinci sesle eşleşir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `audio` | Ses dosyası olarak oluşturulan konuşma. | AUDIO |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/FishAudioTextToSpeech/tr.md)

---
**Source fingerprint (SHA-256):** `2974c3ccf8a9cabe22886cfd5c16474f5fc680dfb52a6b2e8a79e5d719812ca7`
