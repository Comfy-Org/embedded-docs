# Rodin 3D Rigging

Rodin 3D Rigging düğümü, Rodin API'sini kullanarak bir 3D karaktere veya yaratığa iskelet ve deri ağırlıkları ekler; isteğe bağlı olarak hazır bir animasyon içerir. Bir Rodin görev kimliği veya 3D model dosyası alır ve riglenmiş modeli döndürür.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `rodin_görev_kimliği` | Rodin Gen-2.5 düğümünden gelen görev kimliği. Bunu veya `model_3d` değerini bağlayın. | RODIN_TASK_ID, STRING | Hayır | N/A |
| `model_3d` | Tek bir karakterin GLB, FBX, OBJ, STL veya USDZ dosyası; dik duran ve ileri bakan: +Y yukarı ve +Z ileri veya STL için +Z yukarı ve -Y ileri. Bunu veya `rodin_task_id` değerini bağlayın. | FILE3DGLB, FILE3DFBX, FILE3DOBJ, FILE3DSTL, FILE3DUSDZ, FILE3DANY | Hayır | N/A |
| `iskelet` | auto en yakın iskeleti seçer. Animasyon eklemek için kendiniz birini seçin. | DYNAMIC_COMBO | Evet | `"auto"`<br>`"human"`<br>`"quadruped"`<br>`"bird"`<br>`"dragon"`<br>`"kaiju"` |
| `kaplama_yöntemi` | Yüzeyin kemikleri takip etme biçimi. Parçalar gerilir veya yırtılırsa diğerini deneyin. Gelişmiş girdi (varsayılan: `"core"`). | COMBO | Evet | `"shell"`<br>`"core"` |
| `tohum` | Rodin'e gönderilmez. Aynı girdilerle yeniden çalıştırmak için değiştirin (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası |

### auto Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `export_format` | model_3d ile, fbx normal, metalik veya pürüzlülük haritaları olan modellerin dokularını bozar; glb kullanın veya model_3d yerine rodin_task_id kullanın (varsayılan: `"glb"`). | COMBO | Evet | `"glb"`<br>`"fbx"` |

### human Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `animation` | Rig üzerinde oynatılacak hazır animasyon klibi. `none` animasyon eklemez (varsayılan: `"none"`). | COMBO | Evet | `"none"`<br>Birden fazla seçenek mevcut (220 insan animasyonu) |
| `in_place` | Yürüme gibi döngüsel bir animasyonu ileri doğru hareket etmek yerine yerinde tutar (varsayılan: False). | BOOLEAN | Evet | False<br>True |
| `export_format` | model_3d ile, fbx normal, metalik veya pürüzlülük haritaları olan modellerin dokularını bozar; glb kullanın veya model_3d yerine rodin_task_id kullanın. Unreal Engine 5, Unity ve ActorCore iskeletleri, bir Gen-2.5 modelinden rodin_task_id gerektirir; Fast modunda veya polygon_count 2K-Triangle ya da 20K-Triangle ile oluşturulan modeller desteklenmez (varsayılan: `"glb"`). | COMBO | Evet | `"glb"`<br>`"fbx"`<br>`"fbx (Unreal Engine 5)"`<br>`"fbx (Unity)"`<br>`"fbx (ActorCore)"` |

### quadruped Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `animation` | Rig üzerinde oynatılacak hazır animasyon klibi. `none` animasyon eklemez (varsayılan: `"none"`). | COMBO | Evet | `"none"`<br>Birden fazla seçenek mevcut (187 dört ayaklı animasyon) |
| `in_place` | Yürüme gibi döngüsel bir animasyonu ileri doğru hareket etmek yerine yerinde tutar (varsayılan: False). | BOOLEAN | Evet | False<br>True |
| `export_format` | model_3d ile, fbx normal, metalik veya pürüzlülük haritaları olan modellerin dokularını bozar; glb kullanın veya model_3d yerine rodin_task_id kullanın (varsayılan: `"glb"`). | COMBO | Evet | `"glb"`<br>`"fbx"` |

### bird Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `animation` | Rig üzerinde oynatılacak hazır animasyon klibi. `none` animasyon eklemez (varsayılan: `"none"`). | COMBO | Evet | `"none"`<br>`"fly (bird_000001)"`<br>`"fly start (bird_000000)"`<br>`"glide (bird_000002)"`<br>`"hovering (bird_000003)"`<br>`"idle standing (bird_000004)"`<br>`"run (bird_000005)"`<br>`"walk (bird_000006)"` |
| `in_place` | Yürüme gibi döngüsel bir animasyonu ileri doğru hareket etmek yerine yerinde tutar (varsayılan: False). | BOOLEAN | Evet | False<br>True |
| `export_format` | model_3d ile, fbx normal, metalik veya pürüzlülük haritaları olan modellerin dokularını bozar; glb kullanın veya model_3d yerine rodin_task_id kullanın (varsayılan: `"glb"`). | COMBO | Evet | `"glb"`<br>`"fbx"` |

### dragon Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `animation` | Rig üzerinde oynatılacak hazır animasyon klibi. `none` animasyon eklemez (varsayılan: `"none"`). | COMBO | Evet | `"none"`<br>Birden fazla seçenek mevcut (187 dört ayaklı animasyon) |
| `in_place` | Yürüme gibi döngüsel bir animasyonu ileri doğru hareket etmek yerine yerinde tutar (varsayılan: False). | BOOLEAN | Evet | False<br>True |
| `export_format` | model_3d ile, fbx normal, metalik veya pürüzlülük haritaları olan modellerin dokularını bozar; glb kullanın veya model_3d yerine rodin_task_id kullanın (varsayılan: `"glb"`). | COMBO | Evet | `"glb"`<br>`"fbx"` |

### kaiju Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `animation` | Rig üzerinde oynatılacak hazır animasyon klibi. `none` animasyon eklemez (varsayılan: `"none"`). | COMBO | Evet | `"none"`<br>Birden fazla seçenek mevcut (220 insan animasyonu) |
| `in_place` | Yürüme gibi döngüsel bir animasyonu ileri doğru hareket etmek yerine yerinde tutar (varsayılan: False). | BOOLEAN | Evet | False<br>True |
| `export_format` | model_3d ile, fbx normal, metalik veya pürüzlülük haritaları olan modellerin dokularını bozar; glb kullanın veya model_3d yerine rodin_task_id kullanın (varsayılan: `"glb"`). | COMBO | Evet | `"glb"`<br>`"fbx"` |

**Not:** `rodin_task_id` ve `model_3d` değerlerinden tam olarak birini bağlayın; dosyası olmayan bir yükleyici boş sayılır. Unreal Engine 5, Unity ve ActorCore dışa aktarma biçimleri, `model_3d` yerine bir Rodin Gen-2.5 düğümünden gelen `rodin_task_id` değerini gerektirir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `model_dosyası` | Seçilen dışa aktarma biçiminde, bir animasyon seçildiyse seçilen animasyonla birlikte riglenmiş 3D model. | FILE3DANY |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Rodin3D_Rigging/tr.md)

---
**Source fingerprint (SHA-256):** `374ba1bce958123db385fa85848efe709eed674314b7d458a20415bbc8c5fe14`
