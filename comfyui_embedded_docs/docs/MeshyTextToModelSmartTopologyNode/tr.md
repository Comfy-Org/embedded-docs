# Meshy: Metinden Modele (Akıllı Topoloji)

Bu düğüm, hedef yüz sayısında bir metin isteminden oyuna hazır bir mesh oluşturur: Meshy T2.5 ile üçgenler, Meshy T3 Preview ile dörtgenler veya üçgenler. Topoloji, istenen poligon sayısında oluşturulur ve sonradan decimate edilmez; bu nedenle sonuç, ayrı bir yeniden topoloji aşamasına gerek kalmadan oyun motoruna hazır olur. Dörtgenler FBX çıktısında korunur; GLB üçgenleştirilir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model` | Model seçici. `"meshy-t2.5"` bir üçgen mesh oluşturur; `"meshy-t3-preview"` dörtgenler veya üçgenler oluşturur. Bir model seçmek, aşağıdaki girdilerini gösterir. | DYNAMIC_COMBO | Evet | `"meshy-t2.5"`<br>`"meshy-t3-preview"` |
| `istem` | Oluşturulacak 3D modelin metin açıklaması. | STRING | Evet | 1 ile 800 karakter arası |
| `hedef_poligon_sayısı` | Oluşturulan meshdeki yaklaşık yüz sayısı. Varsayılan: 15000. | INT | Evet | 100 ile 30000 arası |
| `pose_mode` | Oluşturulan karakterin pozudur. Boş bir dize, belirli bir poz istenmediğini belirtir. Bu gelişmiş bir ayardır. Varsayılan: `""` (boş dize). | COMBO | Evet | `""`<br>`"A-pose"`<br>`"T-pose"` |
| `tohum` | Seed, düğümün yeniden çalıştırılıp çalıştırılmayacağını kontrol eder; sonuçlar seed değerinden bağımsız olarak deterministik değildir. Varsayılan: 42. | INT | Evet | 0 ile 2147483647 arası |

### meshy-t3-preview Girdileri

`model` `"meshy-t3-preview"` olarak ayarlandığında kullanılabilir.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `topology` | Oluşturulan meshin topolojisi. Dörtgenler FBX çıktısında korunur; GLB üçgenleştirilir. `"quad"` ile `target_polycount` 100 ile 15.000 arasıyla sınırlıdır. Varsayılan: `"quad"`. | COMBO | Evet | `"quad"`<br>`"triangle"` |

**Kısıtlamalar:**

* İstem 1 ile 800 karakter arasında olmalıdır.
* `target_polycount`, meshin oluşturulduğu yüz sayısıdır; üretimden sonra uygulanan bir sınır değildir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `meshy_task_id` | Meshy API görevinin benzersiz tanımlayıcısı. | MESHY_TASK_ID, STRING |
| `GLB` | GLB biçiminde oluşturulan 3D model. | FILE3DGLB |
| `FBX` | FBX biçiminde oluşturulan 3D model. | FILE3DFBX |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyTextToModelSmartTopologyNode/tr.md)

---
**Source fingerprint (SHA-256):** `3095a4eb4c4a63228dabf15d82b4aa59344e01391dc1d9646528dfe15f269698`
