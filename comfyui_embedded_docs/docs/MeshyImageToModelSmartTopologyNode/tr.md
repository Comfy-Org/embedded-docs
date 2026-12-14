# Meshy: Görüntüden Modele (Akıllı Topoloji)

Bu düğüm, bir referans görüntüden hedef yüz sayısında oyuna hazır bir mesh oluşturur: Meshy T2.5 ile üçgenler, Meshy T3 Preview ile dörtgenler veya üçgenler. Topoloji, sonradan azaltılmak yerine istenen poligon sayısında oluşturulur; böylece sonuç, ayrı bir yeniden topolojilendirme geçişi olmadan bir oyun motoru için hazırdır. Dörtgenler FBX çıktısında korunur; GLB üçgenleştirilir.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model` | Model seçici. `"meshy-t2.5"` bir üçgen mesh oluşturur; `"meshy-t3-preview"` dörtgen veya üçgen oluşturur. Bir model seçmek, girdilerini aşağıda gösterir. | DYNAMIC_COMBO | Evet | `"meshy-t2.5"`<br>`"meshy-t3-preview"` |
| `görüntü` | Modelin oluşturulduğu referans görüntü. | IMAGE | Evet | - |
| `hedef_poligon_sayısı` | Oluşturulan mesh'teki yaklaşık yüz sayısı. Varsayılan: 15000. | INT | Evet | 100 ile 30000 arası |
| `doku_uygula` | Dokuların oluşturulup oluşturulmayacağını belirler. `"false"` doku aşamasını atlar ve dokusuz bir mesh döndürür. | DYNAMIC_COMBO | Evet | `"true"`<br>`"false"` |
| `enable_pbr` | Temel renge ek olarak PBR Haritaları (metalik, pürüzlülük, normal) oluşturur. Bu girdi yalnızca `should_texture` `"true"` olarak ayarlandığında kullanılabilir. Varsayılan: `False`. | BOOLEAN | Hayır | - |
| `texture_prompt` | Doku oluşturma sürecine yön vermek için metin istemi. En fazla 800 karakter. `texture_image` ile aynı anda kullanılamaz. Bu girdi yalnızca `should_texture` `"true"` olarak ayarlandığında kullanılabilir. Varsayılan: `""` (boş dize). | STRING | Hayır | 1 ile 800 karakter arası |
| `texture_image` | Doku oluşturma süreci için referans görüntü. Aynı anda `texture_image` veya `texture_prompt`'tan yalnızca biri kullanılabilir. Bu girdi yalnızca `should_texture` `"true"` olarak ayarlandığında kullanılabilir. | IMAGE | Hayır | - |
| `texture_resolution` | Doku çözünürlüğü. Daha yüksek çözünürlükler daha fazla yüzey ayrıntısı yakalar. Bu girdi yalnızca `should_texture` `"true"` olarak ayarlandığında kullanılabilir. | COMBO | Hayır | `"2k"`<br>`"4k"`<br>`"8k"` |
| `poz_modu` | Oluşturulan karakterin pozu. Boş bir dize belirli bir poz istemez. Bu gelişmiş bir ayardır. Varsayılan: `""` (boş dize). | COMBO | Evet | `""`<br>`"A-pose"`<br>`"T-pose"` |
| `tohum` | Seed, düğümün yeniden çalışıp çalışmayacağını kontrol eder; sonuçlar seed'den bağımsız olarak deterministik değildir. Varsayılan: 42. | INT | Evet | 0 ile 2147483647 arası |

### meshy-t3-preview Girdileri

`model` `"meshy-t3-preview"` olarak ayarlandığında kullanılabilir.

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `topology` | Oluşturulan mesh'in topolojisi. Dörtgenler FBX çıktısında korunur; GLB üçgenleştirilir. `"quad"` ile `target_polycount` 100 ile 15.000 arası ile sınırlıdır. Varsayılan: `"quad"`. | COMBO | Evet | `"quad"`<br>`"triangle"` |

**Not:** `enable_pbr`, `texture_prompt`, `texture_image` ve `texture_resolution` girdileri yalnızca `should_texture` `"true"` olarak ayarlandığında kullanılabilir.

**Kısıtlamalar:**

* `target_polycount`, mesh'in oluşturulduğu yüz sayısıdır; oluşturmadan sonra uygulanan bir sınır değildir.
* `should_texture` `"true"` olarak ayarlandığında, `texture_prompt` ve `texture_image` aynı anda kullanılamaz. İkisi de sağlanırsa düğüm bir hata verir.
* `texture_prompt` en fazla 800 karakter uzunluğundadır.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `meshy_görev_kimliği` | Meshy API görevinin benzersiz tanımlayıcısı. | MESHY_TASK_ID, STRING |
| `GLB` | GLB biçiminde oluşturulan 3B model. | FILE3DGLB |
| `FBX` | FBX biçiminde oluşturulan 3B model. | FILE3DFBX |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyImageToModelSmartTopologyNode/tr.md)

---
**Source fingerprint (SHA-256):** `531e634e3604c1eee7b869107900a7fb3ec1742b44de0311e6c827e1699ac5df`
