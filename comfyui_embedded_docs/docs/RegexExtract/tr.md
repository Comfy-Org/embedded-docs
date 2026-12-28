# Regex Çıkar

RegexExtract düğümü, düzenli ifadeler kullanarak metinde desen arar. İlk eşleşmeyi, tüm eşleşmeleri, eşleşmelerden belirli grupları veya birden çok eşleşmedeki tüm grupları bulabilir. Düğüm; büyük/küçük harf duyarlılığı, çok satırlı eşleştirme ve dotall davranışı için çeşitli regex bayraklarını destekler.

## Girdiler

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
| --- | --- | --- | --- | --- |
| `dize` | Desenlerin aranacağı giriş metni | STRING | Evet | - |
| `regex_deseni` | Aranacak düzenli ifade deseni | STRING | Evet | - |
| `mod` | Çıkarım modu, eşleşmelerin hangi bölümlerinin döndürüleceğini belirler (varsayılan: "First Match") | COMBO | Evet | "First Match"<br>"All Matches"<br>"First Group"<br>"All Groups" |
| `büyük/küçük harf duyarsız` | Eşleştirme sırasında büyük/küçük harfin yok sayılıp sayılmayacağı (varsayılan: True) | BOOLEAN | Hayır | - |
| `çok satırlı` | Dizenin birden fazla satır olarak ele alınıp alınmayacağı (varsayılan: False) | BOOLEAN | Hayır | - |
| `nokta her şey` | Noktanın (.) yeni satırlarla eşleşip eşleşmeyeceği (varsayılan: False) | BOOLEAN | Hayır | - |
| `grup_indeksi` | Grup modları kullanılırken çıkarılacak yakalama grubu dizini (varsayılan: 1) | INT | Hayır | 0-100 |

**Not:** "First Group" veya "All Groups" modları kullanılırken `group_index` parametresi hangi yakalama grubunun çıkarılacağını belirtir. Grup 0, eşleşmenin tamamını temsil eder; 1+ gruplar ise regex deseninizdeki numaralandırılmış yakalama gruplarını temsil eder. "All Groups" modunda yakalama grubu içermeyen eşleşmeler atlanır; bu nedenle yakalama grubu olmayan bir desende grup 0 hiçbir giriş döndürmez.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
| --- | --- | --- |
| `output` | Seçilen moda ve parametrelere göre çıkarılan metin | STRING |
| `eşleşmeler` | Her çıkarılan değer bir liste olarak; her eşleşme başına veya grup modlarında seçilen yakalama grubu başına bir giriş içerir. "All Matches" modunda desen yakalama grupları içeriyorsa, her giriş tam eşleşme yerine o eşleşmenin ilk yakalama grubudur. "All Groups" modunda yakalama grubu içermeyen eşleşmeler atlanır; bu nedenle yakalama grubu olmayan bir desen, `group_index` 0 olsa bile boş bir liste döndürür. | STRING |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/RegexExtract/tr.md)

---
**Source fingerprint (SHA-256):** `f2227f2dba0f418bddf5d15460661e84ec5e0d70face892b5bc3dcaee2c090a1`
