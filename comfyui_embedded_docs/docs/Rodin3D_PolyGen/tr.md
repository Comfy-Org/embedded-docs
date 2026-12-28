# Rodin 3D Akıllı Düşük Poligon

Rodin 3D Smart Low-Poly düğümü, Rodin API'sini kullanarak görsellerden, bir metin isteminden, bir Rodin görevinden veya mevcut bir 3D modelden temiz bir düşük poligonlu model oluşturur. Yüz sayısını ve mesh modunu seçersiniz; sonuç aynı çağrıda dokulandırılabilir.

## Girdiler

### Ortak Girdiler

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `kaynak` | Düşük poligonlu modelin neyden oluşturulacağı. | DYNAMIC_COMBO | Evet | `"images"`<br>`"text"`<br>`"Rodin task"`<br>`"3D model"` |
| `tohum` | Rodin'e gönderilmez. Aynı girdilerle yeniden çalıştırmak için değiştirin (varsayılan: 42). | INT | Evet | 0 ile 2147483647 arası |

Her kaynak seçeneği, kendi kaynak girdilerinin yanı sıra o kaynağa ait aşağıda listelenen düşük poligon ayarlarını gösterir.

### images Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `images` | Aynı nesnenin 1-5 görünümü. Genişletilebilir yuva: görselleri `image_1` ile `image_5` arasına bağlayın. | AUTOGROW | Evet | 1 ile 5 görsel arası |
| `face_count` | Yaklaşık üçgen sayısı; bir dörtgen iki olarak sayılır. NGon genellikle daha az döndürür (varsayılan: 4000). | INT | Evet | 200 ile 10000 arası |
| `mesh_mode` | glb ve stl dosyaları her zaman üçgenleri saklar; dörtgenleri ve n-genleri korumak için fbx veya obj kullanın (varsayılan: `"Quad"`). | COMBO | Evet | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj ve stl dokular olmadan gelir (varsayılan: `"glb"`). | COMBO | Evet | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `material` | None yalnızca geometriyi döndürür ve doku ayarlarını yok sayar (varsayılan: `"PBR"`). | COMBO | Evet | `"PBR"`<br>`"Shaded"`<br>`"None"` |
| `texture_mode` | Doku ayrıntı düzeyi (varsayılan: `"medium"`). | COMBO | Evet | `"extreme-low"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"extreme-high"` |
| `resolution` | Doku boyutu: Basic için 2K ve High için 4K veya `texture_mode` extreme-high ile 6K ve 12K (varsayılan: `"Basic"`). | COMBO | Evet | `"Basic"`<br>`"High"` |
| `uhd_texture` | İnce doku ayrıntısını keskinleştirir ve temel renk dokusunun boyutunu iki katına çıkarır; `texture_mode` extreme-high hariç. Sonuç artefaktlar gösteriyorsa kapalı bırakın (varsayılan: False). | BOOLEAN | Evet | False<br>True |

### text Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Modelin metin açıklaması (varsayılan: boş). | STRING | Evet | 1 ile 1024 karakter arası |
| `face_count` | Yaklaşık üçgen sayısı; bir dörtgen iki olarak sayılır. NGon genellikle daha az döndürür (varsayılan: 4000). | INT | Evet | 200 ile 10000 arası |
| `mesh_mode` | glb ve stl dosyaları her zaman üçgenleri saklar; dörtgenleri ve n-genleri korumak için fbx veya obj kullanın (varsayılan: `"Quad"`). | COMBO | Evet | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj ve stl dokular olmadan gelir (varsayılan: `"glb"`). | COMBO | Evet | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `material` | None yalnızca geometriyi döndürür ve doku ayarlarını yok sayar (varsayılan: `"PBR"`). | COMBO | Evet | `"PBR"`<br>`"Shaded"`<br>`"None"` |
| `texture_mode` | Doku ayrıntı düzeyi (varsayılan: `"medium"`). | COMBO | Evet | `"extreme-low"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"extreme-high"` |
| `resolution` | Doku boyutu: Basic için 2K ve High için 4K veya `texture_mode` extreme-high ile 6K ve 12K (varsayılan: `"Basic"`). | COMBO | Evet | `"Basic"`<br>`"High"` |
| `uhd_texture` | İnce doku ayrıntısını keskinleştirir ve temel renk dokusunun boyutunu iki katına çıkarır; `texture_mode` extreme-high hariç. Sonuç artefaktlar gösteriyorsa kapalı bırakın (varsayılan: False). | BOOLEAN | Evet | False<br>True |

### Rodin task Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `rodin_task_id` | Bir Rodin Gen-2.5 düğümünden görev kimliği. Dokular o görevin görsellerinden veya metin isteminden yeniden oluşturulur. | RODIN_TASK_ID, STRING | Evet | N/A |
| `face_count` | Yaklaşık üçgen sayısı; bir dörtgen iki olarak sayılır. NGon genellikle daha az döndürür (varsayılan: 4000). | INT | Evet | 200 ile 10000 arası |
| `mesh_mode` | glb ve stl dosyaları her zaman üçgenleri saklar; dörtgenleri ve n-genleri korumak için fbx veya obj kullanın (varsayılan: `"Quad"`). | COMBO | Evet | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj ve stl dokular olmadan gelir (varsayılan: `"glb"`). | COMBO | Evet | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `material` | None yalnızca geometriyi döndürür ve doku ayarlarını yok sayar (varsayılan: `"PBR"`). | COMBO | Evet | `"PBR"`<br>`"Shaded"`<br>`"None"` |
| `texture_mode` | Doku ayrıntı düzeyi (varsayılan: `"medium"`). | COMBO | Evet | `"extreme-low"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"extreme-high"` |
| `resolution` | Doku boyutu: Basic için 2K ve High için 4K veya `texture_mode` extreme-high ile 6K ve 12K (varsayılan: `"Basic"`). | COMBO | Evet | `"Basic"`<br>`"High"` |
| `uhd_texture` | İnce doku ayrıntısını keskinleştirir ve temel renk dokusunun boyutunu iki katına çıkarır; `texture_mode` extreme-high hariç. Sonuç artefaktlar gösteriyorsa kapalı bırakın (varsayılan: False). | BOOLEAN | Evet | False<br>True |

### 3D model Girdileri

| Parametre | Açıklama | Veri Türü | Gerekli | Aralık |
|-----------|-------------|-----------|----------|-------|
| `model_3d` | Bir GLB, FBX, OBJ, STL veya USDZ dosyası; +Y yukarı veya STL için +Z yukarı. | FILE3DGLB, FILE3DFBX, FILE3DOBJ, FILE3DSTL, FILE3DUSDZ, FILE3DANY | Evet | N/A |
| `face_count` | Yaklaşık üçgen sayısı; bir dörtgen iki olarak sayılır. NGon genellikle daha az döndürür (varsayılan: 4000). | INT | Evet | 200 ile 10000 arası |
| `mesh_mode` | glb ve stl dosyaları her zaman üçgenleri saklar; dörtgenleri ve n-genleri korumak için fbx veya obj kullanın (varsayılan: `"Quad"`). | COMBO | Evet | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj ve stl dokular olmadan gelir (varsayılan: `"glb"`). | COMBO | Evet | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `transfer_texture` | Modelin kendi dokularını düşük poligonlu mesh'e aktarır. Shaded malzemesiyle oluşturulmuş bir model siyah çıkar; bunun için kaynak olarak Rodin task kullanın (varsayılan: True). | BOOLEAN | Evet | False<br>True |
| `resolution` | Doku boyutu: Basic için 2K, High için 4K (varsayılan: `"Basic"`). | COMBO | Evet | `"Basic"`<br>`"High"` |

**Not:** images seçeneği en fazla 5 görsel kabul eder; toplu bir görsel her kare için bir kez sayılır. Metin istemi 1 ile 1024 karakter arasında olmalıdır. `uhd_texture` gelişmiş bir girdidir.

## Çıktılar

| Çıktı Adı | Açıklama | Veri Türü |
|-------------|-------------|-----------|
| `model_dosyası` | Seçilen dosya biçimindeki oluşturulan düşük poligonlu 3D model. | FILE3DANY |

> Bu belge yapay zeka tarafından oluşturulmuştur. Herhangi bir hata bulursanız veya iyileştirme önerileriniz varsa, katkıda bulunmaktan çekinmeyin! [GitHub'da Düzenle](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Rodin3D_PolyGen/tr.md)

---
**Source fingerprint (SHA-256):** `0b1e11a35fc2ba7cb390d9280c362ad54b2761ae4e51cab782544e76a7c1e9f0`
