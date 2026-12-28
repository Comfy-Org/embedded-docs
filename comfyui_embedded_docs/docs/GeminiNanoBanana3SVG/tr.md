# Gemini Nano Banana 3 SVG

Gemini Nano Banana 3 SVG düğümü, Gemini Nano Banana 3'ün SVG katmanlama modunu kullanarak bir tasarımı düzenlenebilir katmanlı SVG'ye dönüştürür, mevcut bir SVG tasarımını düzenler veya bir metin isteminden yeni bir SVG oluşturur.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `görüntüler` | Dönüştürülecek isteğe bağlı tasarımlar veya referans görseller, en fazla 14. Genişletilebilir yuva: görselleri `image_1` ile `image_14` arasına bağlayın. | AUTOGROW | Evet | En fazla 14 görsel |
| `istem` | Oluşturulacak SVG'yi veya girdi tasarımına uygulanacak dönüştürme ve düzenlemeleri açıklayın (varsayılan: boş, en az 1 karakter). | STRING | Evet | Çok satırlı metin (en az 1 karakter) |
| `çözünürlük` | SVG'ye gömülü fotoğrafların yakınlaştırıldığında veya yazdırıldığında keskinliği. Normal boyutta her ikisi de aynı görünür. | COMBO | Evet | `"1K"`<br>`"2K"` |
| `düşünme_düzeyi` | Daha yüksek seviyeler daha fazla vektör ayrıntısı ekler ancak daha uzun sürer ve daha maliyetlidir (varsayılan: `"MEDIUM"`). | COMBO | Evet | `"MINIMAL"`<br>`"MEDIUM"`<br>`"HIGH"` |
| `tohum` | Model `seed` değerini yok sayar. Aynı girdilerle düğümü yeniden çalıştırmak için bu değeri değiştirin (varsayılan: 42). | INT | Evet | 0 ile 18446744073709551615 arası |
| `sistem_istemi` | Yapay zekanın davranışını belirleyen temel talimatlar (varsayılan: yerleşik Gemini görsel sistem istemi). | STRING | Hayır | Çok satırlı metin |

**Not:** İstem en az bir boşluk olmayan karakter içermelidir. `system_prompt` gelişmiş bir girdidir; boş bırakıldığında düğüm, model varsayılanının ötesinde sistem talimatı kullanmaz.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `svg` | Oluşturulan katmanlı SVG belgesi. | SVG |
| `görüntü` | Nihai tasarımın Google tarafından oluşturulan kendi render'ı. | IMAGE |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiNanoBanana3SVG/tr.md)

---
**Source fingerprint (SHA-256):** `7e245f690130f5086b7f407f774cb5e607c4e5081af0ffaa84cf0901178d4f07`
