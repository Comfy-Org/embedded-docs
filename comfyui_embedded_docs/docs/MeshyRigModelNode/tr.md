# Meshy: Modeli Rigle

Meshy: Rig Model düğümü, önceki bir Meshy görevinden bir 3D model alır ve bunun için otomatik olarak bir iskelet oluşturur; böylece poz verilebilen ve canlandırılabilen riglenmiş bir karakter üretir. Düğüm, riglenmiş modeli hem GLB hem de FBX dosya biçimlerinde çıkarır.

## Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `meshy_task_id` | Riglenmek üzere modeli üreten önceki bir Meshy işleminden (örn. metinden 3D'ye veya görüntüden 3D'ye) alınan benzersiz görev kimliği. | MESHY_TASK_ID, STRING | Evet | N/A |
| `height_meters` | Karakter modelinin metre cinsinden yaklaşık yüksekliği. Bu, ölçekleme ve rigleme doğruluğuna yardımcı olur (varsayılan: 1.7). | FLOAT | Evet | 0.1 ile 15.0 |
| `texture_image` | Geriye dönük uyumluluk için korunmuştur: bu giriş Meshy API'sine gönderilmez ve rigleme işlemini etkilemez. | IMAGE | Hayır | N/A |
| `animation_type` | İskelet türünü belirler: `biped` insansı karakterler, `quadruped` dört ayaklı hayvanlar içindir. Hangisinin uygun olduğunu Meshy: Rigging Check düğümü söyler. (varsayılan: "biped") | COMBO | Hayır | `"biped"`<br>`"quadruped"` |

**Not:** Hizmet, otomatik riglemenin şu anda dokusuz mesh'ler, insansı olmayan varlıklar veya uzuv ve gövde yapısı belirsiz insansı varlıklar için uygun olmadığını belirtir. `animation_type`, model için istenen iskeleti seçer: insansı karakter için `biped`, dört ayaklı hayvan için `quadruped`; hangisinin belirli bir modele uyduğunu Meshy: Rigging Check düğümü söyler.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `model_file` | Yalnızca geriye dönük uyumluluk için tutulan eski bir çıktı; GLB modelinin dosya adını içerir. | STRING |
| `rig_task_id` | Bu rigleme işlemi için benzersiz görev kimliği; sonraki Meshy düğümlerinde sonuca başvurmak için kullanılabilir. | MESHY_RIGGED_TASK_ID, STRING |
| `GLB` | GLB dosya biçiminde kaydedilen riglenmiş 3D karakter modeli. | FILE3DGLB |
| `FBX` | FBX dosya biçiminde kaydedilen riglenmiş 3D karakter modeli. | FILE3DFBX |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyRigModelNode/tr.md)

---
**Source fingerprint (SHA-256):** `94c7a0095bcb9fd7710619abba497e31b60e8c56b24fb9dd00c071d2015212fe`
