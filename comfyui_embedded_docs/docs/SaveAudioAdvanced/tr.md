# Ses Kaydet (Gelişmiş)

Sesi, ComfyUI çıktı dizininize kaydeder. Bu düğüm; FLAC, MP3 ve Opus dahil çeşitli biçimlerde, yapılandırılabilir kalite ayarlarıyla ses dışa aktarmanızı sağlar.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `ses` | Kaydedilecek ses. | AUDIO | Evet | - |
| `dosya_adı_ön_eki` | Kaydedilecek dosyanın ön eki. %date:yyyy-MM-dd% gibi biçimlendirme belirteçleri içerebilir. (varsayılan: "audio/ComfyUI") | STRING | Evet | - |
| `format` | Sesin kaydedileceği dosya biçimi. | DYNAMIC_COMBO | Evet | "flac"<br>"mp3"<br>"opus" |

### MP3 Girdileri

Biçim olarak "mp3" seçildiğinde aşağıdaki ayar kullanılabilir hale gelir.

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `quality` | Çıktı MP3 dosyasının kodlama kalitesi. (varsayılan: "V0") | COMBO | Hayır | "V0"<br>"128k"<br>"320k" |

### Opus Girdileri

Biçim olarak "opus" seçildiğinde aşağıdaki ayar kullanılabilir hale gelir.

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `quality` | Çıktı Opus dosyasının kodlama kalitesi. (varsayılan: "128k") | COMBO | Hayır | "64k"<br>"96k"<br>"128k"<br>"192k"<br>"320k" |

Not: `quality` ayarı yalnızca ilgili biçim seçildiğinde kullanılabilir. "flac" seçildiğinde ek bir kalite ayarı bulunmaz.

**Not:** Ön ek yer tutucular içerebilir ve bunlar değerlerle değiştirilir: `%date:yyyy-MM-dd%` tarihle, `%Empty Latent Image.width%` başka bir düğümün widget değeriyle, `%year%`, `%month%`, `%day%`, `%hour%`, `%minute%`, `%second%` ise zaman değerleriyle değiştirilir. Tarih ve düğüm değeri yer tutucuları kuyruğa alınırken ComfyUI arayüzü tarafından doldurulur, bu yüzden yalnızca bu alana doğrudan yazılan ön ekte genişletilir; başka bir düğümden bağlantıyla gelen ön ek bu adımı atlar, bu yüzden bu yer tutucular olduğu gibi kalır, zaman yer tutucularını ise arka uç yine de değiştirir. İstisna, **Run widget replace on values** etkinleştirilmiş bir Primitive düğümüdür: ön eki göndermeden önce tarih ve düğüm değeri yer tutucularını genişletir, bu yüzden bağlantıyla gelen değer bu durumda artık olduğu gibi kalmaz.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `audio` | Giriş sesi, kaydedildikten sonra değiştirilmeden geçirilir. | AUDIO |

Düğüm ayrıca, kaydedilen ses dosyası bilgilerini içeren UI bilgisi döndürür.

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/SaveAudioAdvanced/tr.md)

---
**Source fingerprint (SHA-256):** `5f3af49670b485bbd31f0ed0c5667c12e9b9b23014cadcf64442a486255d0e6d`
