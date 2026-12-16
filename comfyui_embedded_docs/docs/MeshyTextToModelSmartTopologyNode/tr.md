# Meshy: Metinden Modele (Akıllı Topoloji)

Bu düğüm, bir metin isteminden hedef yüz sayısında oyuna hazır bir ağ oluşturur: Meshy T2.5 ile üçgenler, Meshy T3 Preview ile dörtgenler veya üçgenler. Topoloji, sonradan poligon azaltma uygulanmak yerine istenen poligon sayısında oluşturulur; böylece sonuç, ayrı bir yeniden topolojilendirme geçişi olmadan oyun motoruna hazır olur. Dörtgenler FBX çıktısında korunur; GLB üçgenleştirilir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model` | Model seçici. `"meshy-t2.5"` bir üçgen ağ oluşturur; `"meshy-t3-preview"` dörtgen veya üçgen oluşturur. Bir model seçildiğinde ilgili girdiler aşağıda görünür. | DYNAMIC_COMBO | Evet | `"meshy-t2.5"`<br>`"meshy-t3-preview"` |
| `istem` | Oluşturulacak 3B modelin metin açıklaması. | STRING | Evet | 1 ile 800 karakter arası |
| `hedef_poligon_sayısı` | Oluşturulan ağdaki yaklaşık yüz sayısı; `"meshy-t3-preview"` ve `"quad"` ile dörtgen sayısını hedefler, bu nedenle sonuç dörtgen ağırlıklıdır. Varsayılan: 15000. | INT | Evet | 100 ile 30000 arası (üçgen)<br>100 ile 15000 arası (dörtgen) |
| `pose_mode` | Oluşturulan karakterin pozu. Boş bir dize, belirli bir poz istenmediğini belirtir. Bu gelişmiş bir ayardır. Varsayılan: `""` (boş dize). | COMBO | Evet | `""`<br>`"A-pose"`<br>`"T-pose"` |
| `tohum` | `seed`, düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar seed değerine bakılmaksızın deterministik değildir. Varsayılan: 42. | INT | Evet | 0 ile 2147483647 arası |

### meshy-t3-preview Girdileri

`model` değeri `"meshy-t3-preview"` olarak ayarlandığında kullanılabilir.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `topology` | Oluşturulan ağın topolojisi. Dörtgenler FBX çıktısında korunur; GLB üçgenleştirilir. `"quad"` ile `target_polycount` dörtgenleri sayar ve 100 ile 15.000 arasıyla sınırlıdır; `"triangle"` ile 30.000'e kadar üçgenleri sayar. Varsayılan: `"quad"`. | COMBO | Evet | `"quad"`<br>`"triangle"` |

**Kısıtlamalar:**

* İstem 1 ile 800 karakter arasında olmalıdır.
* `target_polycount`, ağın oluşturulduğu yüz sayısını belirler; üretimden sonra uygulanan bir sınır değildir. `"meshy-t3-preview"` dörtgen modunda dörtgenleri sayar (100 ile 15.000 arası) ve sonuç dörtgen ağırlıklıdır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `meshy_task_id` | Meshy API görevinin benzersiz tanımlayıcısı. | MESHY_TASK_ID, STRING |
| `GLB` | GLB biçimindeki oluşturulan 3B model. | FILE3DGLB |
| `FBX` | FBX biçimindeki oluşturulan 3B model. | FILE3DFBX |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyTextToModelSmartTopologyNode/tr.md)

---
**Source fingerprint (SHA-256):** `3095a4eb4c4a63228dabf15d82b4aa59344e01391dc1d9646528dfe15f269698`
