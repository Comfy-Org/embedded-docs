# Quiver Icon Set

Quiver AI kullanarak tek bir ortak stil özetinden uyumlu bir ikon SVG'leri seti oluşturun. Her satıra bir konu listeleyin, görünümü bir kez açıklayın; düğüm başarıyla çizilen her konu için konuların listelendiği sırayla bir SVG döndürür. İsteğe bağlı stil referans görselleri, kaydedilmiş bir stil kimliği ve stil bileşenleri (renkler, kontur genişliği, çizgi ucu, dolgu stili) ikonların çalıştırmalar arasında tutarlı kalmasını sağlar.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `style_reference_images` | Genişletilebilir yuva: setin stilini kopyalayacağı bir veya daha fazla isteğe bağlı mevcut ikonu (`ref_1`, `ref_2`, ...) bağlayın. | IMAGE | Hayır | 0 ile 14 görsel arası |
| `subjects` | Her satıra bir ikon konusu, en fazla 9. Konular birbirinden farklı olmalıdır; boş satırlar yok sayılır. | STRING | Evet | Çok satırlı metin |
| `model` | Seti çizmek için kullanılacak model. `"arrow-2.5-telos"` yapı hakkında daha fazla akıl yürütür ve karmaşık ikonlarda ayrıntıyı daha iyi korur, yaklaşık %50 daha yüksek fiyata. (varsayılan: `"arrow-2.5"`) | COMBO | Evet | `"arrow-2.5"`<br>`"arrow-2.5-telos"` |
| `style_prompt` | Setteki her ikonun paylaştığı görünüm; kontur kalınlığı, çizgi uçları, köşeler, renk ve kullanılacak ayrıntı miktarı gibi. (varsayılan: boş) | STRING | Hayır | Çok satırlı metin |
| `style_ref` | Önceki bir çalıştırmadan kaydedilmiş stil kimliği; yeni konuları aynı stilde çizmek için. Aşağıdaki stil istemi, referans görselleri ve stil bileşenlerine göre önceliklidir. (varsayılan: boş) | STRING | Hayır | - |
| `save_style` | Quiver'dan bu çalıştırmanın stilini kaydetmesini ve kimliğini döndürmesini isteyin, böylece sonraki çalıştırmalar seti genişletebilir. Quiver kuruluşunuzun depolama ilkesine tabidir. (varsayılan: False) | BOOLEAN | Hayır | `True`<br>`False` |
| `colors` | Setin çizileceği virgülle ayrılmış onaltılık renkler, ör. `#0f172a, #f97316`. Modelin seçmesine izin vermek için boş bırakın. (varsayılan: boş) | STRING | Hayır | - |
| `stroke_width` | Her dış çizgi için kullanıcı birimleri cinsinden tam kontur genişliği. 0, modelin seçmesine izin verir. (varsayılan: 0) | FLOAT | Hayır | 0.0 ile 1000.0 arası (adım: 0.25) |
| `line_cap` | Açık kontur uçlarının nasıl çizileceği. (varsayılan: `"default"`) | COMBO | Hayır | `"default"`<br>`"butt"`<br>`"round"`<br>`"square"` |
| `fill_style` | İkonların dış çizgiler olarak mı yoksa dolu şekiller olarak mı çizileceği. (varsayılan: `"default"`) | COMBO | Hayır | `"default"`<br>`"outline"`<br>`"solid"` |
| `width` | Çıktı SVG tuvalinin (viewBox) genişliği, kullanıcı birimleri cinsinden. Çıktı boyutunu ve en boy oranını kontrol etmek için hem `width` hem de `height` değerlerini ayarlayın; modelin seçmesine izin vermek için herhangi birini 0 bırakın, bu genellikle kare bir tuval verir. Gelişmiş parametre (varsayılan: 0). | INT | Hayır | 0 ile 8192 arası |
| `height` | Çıktı SVG tuvalinin (viewBox) yüksekliği, kullanıcı birimleri cinsinden. Çıktı boyutunu ve en boy oranını kontrol etmek için hem `width` hem de `height` değerlerini ayarlayın; modelin seçmesine izin vermek için herhangi birini 0 bırakın, bu genellikle kare bir tuval verir. Gelişmiş parametre (varsayılan: 0). | INT | Hayır | 0 ile 8192 arası |
| `seed` | Düğümün yeniden çalıştırılıp çalıştırılmayacağını belirlemek için tohum; gerçek sonuçlar tohumdan bağımsız olarak deterministik değildir. Bu parametre "oluşturma sonrası kontrol" işlevine sahiptir (varsayılan: 42). | INT | Hayır | 0 ile 2147483647 arası |

**Not:** En az bir ikon konusu girin, aksi halde düğüm bir hata verir. En fazla 9 konu gönderilir ve her konu 256 karakterle sınırlıdır; dokuzuncu satırdan sonraki herhangi bir satır yok sayılır ve 256 karakterden uzun bir konu reddedilir. `style_ref` ayarlandığında stil istemi, referans görselleri ve stil bileşenlerine göre önceliklidir; bunlar gönderilmez. Çizilemeyen konular günlükte bir uyarıyla atlanır; hiç ikon çizilmediğinde düğüm bir hata verir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `SVG` | Başarıyla çizilen her konu için, konuların listelendiği sırayla bir SVG. | SVG |
| `style_ref` | `save_style` istendiğinde ve Quiver kaydettiğinde kaydedilen stil kimliği. Aynı stilde konu eklemek için bunu `style_ref` alanına geri besleyin. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/QuiverIconsNode/tr.md)

---
**Source fingerprint (SHA-256):** `d959ae0b1126d1740e26a7b9b8ead10625314b12e4940147acf0427c978a6490`
