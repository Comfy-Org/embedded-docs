# Matematiksel İfade

ComfyMathExpression düğümü, metin olarak yazdığınız bir matematiksel formülü değerlendirir. Formül, `a`, `b`, `c` gibi harf adlarını kullanarak düğümün girdi değerlerine başvurabilir ve büyütülebilir `values` grubu aracılığıyla ihtiyaç duyduğunuz kadar girdi değeri ekleyebilirsiniz. Hesaplama sonucu aynı anda kayan noktalı sayı, tam sayı ve boolean değer olarak döndürülür.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `ifade` | Değerlendirilecek matematiksel formül; girdi değerlerinin harf adlarını değişken olarak kullanarak metin biçiminde yazılır (örneğin `a + b`). Çok satırlı girdi. (varsayılan: "a + b") | STRING | Evet | Yok |
| `değerler` | İfade için değişkenleri sağlayan büyütülebilir girdi değerleri grubu. Gruba eklenen her değer otomatik olarak `a` ile başlayan bir sonraki küçük harf adını alır (`a`, `b`, `c`, ...) ve bu ad daha sonra `expression` içinde kullanılabilir. Her öğe bir sayı (INT veya FLOAT) ya da bir boolean (TRUE/FALSE) kabul eder. Hiçbir değerin bağlanması gerekmez: grup varsayılan olarak bir yuva gösterir ve ifade yalnızca sabitleri de kullanabilir. | FLOAT, INT, BOOLEAN | Hayır | 0 ile 26 değer arası, `a` ile `z` arasında adlandırılmış |

### Notlar ve kısıtlar

- `expression` boş olamaz veya yalnızca boşluk karakterlerinden oluşamaz.
- İfade, sayısal bir sonuca (INT veya FLOAT) ya da boolean bir sonuca (TRUE/FALSE) değerlendirilmelidir. Boolean sonuçlar TRUE için 1, FALSE için 0 olarak ele alınır. Sonuç metin gibi farklı bir türse düğüm hata verir.
- Sayısal sonuç sonlu olmalı ve kayan noktalı sayıya dönüştürülebilmelidir. Çok büyük veya sonlu olmayan sonuçlar hataya neden olur.
- Girdi değerlerinin tamamı, `values` değişken adı altında ifade içinde (bir liste olarak) da kullanılabilir; böylece `sum(values)` gibi ifadeler mümkündür.
- İfade içinde aşağıdaki matematik fonksiyonları kullanılabilir: `sum`, `min`, `max`, `abs`, `round`, `pow`, `sqrt`, `ceil`, `floor`, `log`, `log2`, `log10`, `sin`, `cos`, `tan`, `int`, `float`.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `FLOAT` | İfadenin kayan noktalı sayı olarak sonucu. | FLOAT |
| `INT` | İfadenin, ondalık kısmı kesilerek tam sayıya dönüştürülmüş sonucu. | INT |
| `BOOL` | Boolean değere dönüştürülmüş sonuç: sayısal sonuç sıfır değilse TRUE, sıfırsa FALSE. | BOOLEAN |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ComfyMathExpression/tr.md)

---
**Source fingerprint (SHA-256):** `d4990b34d636aed487ed8de1e2d6a2b853c320fc7ae13deb97081e1a6d9b81e4`
