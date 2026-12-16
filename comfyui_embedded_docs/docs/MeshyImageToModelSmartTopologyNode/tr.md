# Meshy: Görüntüden Modele (Akıllı Topoloji)

Bu düğüm, bir referans görüntüden hedef yüz sayısında oyuna hazır bir mesh üretir: Meshy T2.5 ile üçgenler, Meshy T3 Preview ile dörtgenler veya üçgenler. Topoloji, sonradan decimate edilmek yerine istenen poligon sayısında oluşturulur; böylece sonuç, ayrı bir retopoloji geçişine gerek kalmadan oyun motoruna hazır olur. Dörtgenler FBX çıktısında korunur; GLB ise üçgenleştirilir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model` | Model seçici. `"meshy-t2.5"` bir üçgen mesh oluşturur; `"meshy-t3-preview"` dörtgen veya üçgen oluşturur. Bir model seçildiğinde, ilgili girdileri aşağıda görünür. | DYNAMIC_COMBO | Evet | `"meshy-t2.5"`<br>`"meshy-t3-preview"` |
| `görüntü` | Modelin üretildiği referans görüntü. | IMAGE | Evet | - |
| `hedef_poligon_sayısı` | Oluşturulan mesh'teki yaklaşık yüz sayısı; `"meshy-t3-preview"` ve `"quad"` ile dörtgen sayısını hedefler, dolayısıyla sonuç dörtgen ağırlıklıdır. Varsayılan: 15000. | INT | Evet | 100 ile 30000 arası (üçgen)<br>100 ile 15000 arası (dörtgen) |
| `doku_uygula` | Doku üretilip üretilmeyeceğini belirler. `"false"` doku aşamasını atlar ve dokusuz bir mesh döndürür. | DYNAMIC_COMBO | Evet | `"true"`<br>`"false"` |
| `enable_pbr` | Temel renge ek olarak PBR Haritaları (metalik, pürüzlülük, normal) üretir. Bu girdi yalnızca `should_texture` `"true"` olarak ayarlandığında kullanılabilir. Varsayılan: `False`. | BOOLEAN | Hayır | - |
| `texture_prompt` | Dokulandırma sürecine yön vermek için metin istemi. En fazla 800 karakter. `texture_image` ile aynı anda kullanılamaz. Bu girdi yalnızca `should_texture` `"true"` olarak ayarlandığında kullanılabilir. Varsayılan: `""` (boş dize). | STRING | Hayır | 1 ile 800 karakter arası |
| `texture_image` | Dokulandırma süreci için referans görüntü. `texture_image` veya `texture_prompt` değerlerinden yalnızca biri aynı anda kullanılabilir. Bu girdi yalnızca `should_texture` `"true"` olarak ayarlandığında kullanılabilir. | IMAGE | Hayır | - |
| `texture_resolution` | Doku çözünürlüğü. Daha yüksek çözünürlükler daha fazla yüzey ayrıntısı yakalar. Bu girdi yalnızca `should_texture` `"true"` olarak ayarlandığında kullanılabilir. | COMBO | Hayır | `"2k"`<br>`"4k"`<br>`"8k"` |
| `poz_modu` | Oluşturulan karakterin duruşu. Boş bir dize belirli bir duruş istenmediğini belirtir. Bu gelişmiş bir ayardır. Varsayılan: `""` (boş dize). | COMBO | Evet | `""`<br>`"A-pose"`<br>`"T-pose"` |
| `tohum` | Seed, düğümün yeniden çalışıp çalışmayacağını denetler; sonuçlar seed değerinden bağımsız olarak deterministik değildir. Varsayılan: 42. | INT | Evet | 0 ile 2147483647 arası |

### meshy-t3-preview Girdileri

`model` `"meshy-t3-preview"` olarak ayarlandığında kullanılabilir.

| Parametre | Açıklama | Veri Türü | Zorunlu | Aralık |
|-----------|-------------|-----------|----------|-------|
| `topology` | Oluşturulan mesh'in topolojisi. Dörtgenler FBX çıktısında korunur; GLB ise üçgenleştirilir. `"quad"` ile `target_polycount` dörtgenleri sayar ve 100 ile 15.000 arasıyla sınırlıdır; `"triangle"` ile üçgenleri sayar ve 30.000'e kadar çıkar. Varsayılan: `"quad"`. | COMBO | Evet | `"quad"`<br>`"triangle"` |

**Not:** `enable_pbr`, `texture_prompt`, `texture_image` ve `texture_resolution` girdileri yalnızca `should_texture` `"true"` olarak ayarlandığında kullanılabilir.

**Kısıtlamalar:**

* `target_polycount`, mesh'in oluşturulduğu yüz sayısını belirler; üretimden sonra uygulanan bir sınır değildir. `"meshy-t3-preview"` dörtgen modunda dörtgenleri sayar (100 ile 15.000 arası) ve sonuç dörtgen ağırlıklıdır.
* `should_texture` `"true"` olarak ayarlandığında `texture_prompt` ve `texture_image` aynı anda kullanılamaz. İkisi de sağlanırsa düğüm bir hata verir.
* `texture_prompt` en fazla 800 karakter uzunluğunda olabilir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `meshy_görev_kimliği` | Meshy API görevinin benzersiz tanımlayıcısı. | MESHY_TASK_ID, STRING |
| `GLB` | Oluşturulan 3B model, GLB biçiminde. | FILE3DGLB |
| `FBX` | Oluşturulan 3B model, FBX biçiminde. | FILE3DFBX |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyImageToModelSmartTopologyNode/tr.md)

---
**Source fingerprint (SHA-256):** `531e634e3604c1eee7b869107900a7fb3ec1742b44de0311e6c827e1699ac5df`
