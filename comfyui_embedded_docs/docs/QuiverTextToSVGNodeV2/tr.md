# Quiver Metinden SVG'ye

Quiver AI ile bir metin isteminden ölçeklenebilir vektör grafik (SVG) oluşturun. İsteğe bağlı referans görseller ve stil talimatları üretimi yönlendirebilir.

Bir `model` seçildiğinde, aşağıda listelenen modele özgü parametreler görünür.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|----------|--------|
| `model` | SVG oluşturma için kullanılacak model. | DYNAMIC_COMBO | Evet | `"arrow-2"`<br>`"arrow-2-telos"`<br>`"arrow-2.5"`<br>`"arrow-2.5-telos"` |
| `prompt` | İstenen SVG çıktısının metin açıklaması. En az bir karakter içermelidir (varsayılan: boş). | STRING | Evet | Herhangi bir metin |
| `instructions` | Ek stil veya biçimlendirme yönlendirmesi. İsteğe bağlı gelişmiş parametre (varsayılan: boş). | STRING | Hayır | Herhangi bir metin |
| `reference_images` | Genişletilebilir yuva: üretimi yönlendiren bir veya daha fazla isteğe bağlı referans görselini (`ref_1`, `ref_2`, ...) bağlayın. Maksimum görsel sayısı 14'tür. | IMAGE | Hayır | 14'e kadar |
| `width` | Çıktı SVG tuvalinin (viewBox) kullanıcı birimlerindeki genişliği. Çıktı boyutunu ve en-boy oranını kontrol etmek için hem `width` hem de `height` değerlerini ayarlayın; modelin seçmesine izin vermek için herhangi birini 0'da bırakın; bu genellikle kare bir tuval verir. Gelişmiş parametre (varsayılan: 0). | INT | Evet | 0 ile 8192 arası |
| `height` | Çıktı SVG tuvalinin (viewBox) kullanıcı birimlerindeki yüksekliği. Çıktı boyutunu ve en-boy oranını kontrol etmek için hem `width` hem de `height` değerlerini ayarlayın; modelin seçmesine izin vermek için herhangi birini 0'da bırakın; bu genellikle kare bir tuval verir. Gelişmiş parametre (varsayılan: 0). | INT | Evet | 0 ile 8192 arası |
| `seed` | Düğümün yeniden çalıştırılıp çalıştırılmayacağını belirlemek için tohum; gerçek sonuçlar tohum değerine bakılmaksızın deterministik değildir. Bu parametre "oluşturma sonrası kontrol" işlevine sahiptir (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası |

### Modele Özgü Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|----------|-----------|----------|--------|
| `reasoning_effort` | Modelin çizimden önce ne kadar akıl yürütme harcayacağı. Daha yüksek seviyeler ayrıntıyı iyileştirir ve daha fazla token maliyetine yol açar. (varsayılan: `"high"`). | COMBO | Evet | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"` |
| `temperature` | Rastgelelik kontrolü. Daha yüksek değerler rastgeleliği artırır. `"arrow-2-telos"` veya `"arrow-2.5-telos"` modelleri tarafından kullanılmaz. Gelişmiş parametre (varsayılan: 1.0). | FLOAT | Evet | 0.0 ile 2.0 arası (adım: 0.1) |
| `top_p` | Nucleus örnekleme parametresi. `"arrow-2-telos"` veya `"arrow-2.5-telos"` modelleri tarafından kullanılmaz. Gelişmiş parametre (varsayılan: 1.0). | FLOAT | Evet | 0.05 ile 1.0 arası (adım: 0.05) |
| `presence_penalty` | Token varlık cezası. `"arrow-2-telos"` veya `"arrow-2.5-telos"` modelleri tarafından kullanılmaz. Gelişmiş parametre (varsayılan: 0.0). | FLOAT | Evet | -2.0 ile 2.0 arası (adım: 0.1) |

**Not:** `reference_images` için maksimum sayı 14'tür. Tuval boyutunu modelin seçmesine izin vermek için `width` veya `height` değerini 0'da bırakın.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `SVG` | Oluşturulan SVG çıktısı. | SVG |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/QuiverTextToSVGNodeV2/tr.md)

---
**Source fingerprint (SHA-256):** `a76184592a0c3a24d2758056e0823d8aa8e2684c27659caa2ee1772131cf8d8c`
