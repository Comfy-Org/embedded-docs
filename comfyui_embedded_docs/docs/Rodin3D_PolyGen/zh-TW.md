# Rodin 3D 智慧低多邊形

Rodin 3D Smart Low-Poly 節點會使用 Rodin API，從影像、文字提示、Rodin 任務或現有 3D 模型建立乾淨的低多邊形模型。您可以選擇面數與網格模式，並可在同一次呼叫中為結果加上紋理。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `來源` | 要用來建立低多邊形模型的來源。 | DYNAMIC_COMBO | 是 | `"images"`<br>`"text"`<br>`"Rodin task"`<br>`"3D model"` |
| `種子` | 不會傳送給 Rodin。變更此值可讓相同的輸入再次執行（預設：42）。 | INT | 是 | 0 至 2147483647 |

每個來源選項都會顯示其自身的來源輸入，以及該來源的低多邊形設定，如下所列。

### images 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `images` | 同一物件的 1 至 5 個視圖。可擴充插槽：將影像連接到 `image_1` 至 `image_5`。 | AUTOGROW | 是 | 1 至 5 張影像 |
| `face_count` | 三角形的大約數量；一個四邊形計為兩個。NGon 通常會回傳較少（預設：4000）。 | INT | 是 | 200 至 10000 |
| `mesh_mode` | glb 與 stl 檔案一律儲存三角形；若要保留四邊形與 n 邊形，請使用 fbx 或 obj（預設：`"Quad"`）。 | COMBO | 是 | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj 與 stl 不包含紋理（預設：`"glb"`）。 | COMBO | 是 | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `material` | None 僅回傳幾何並忽略紋理設定（預設：`"PBR"`）。 | COMBO | 是 | `"PBR"`<br>`"Shaded"`<br>`"None"` |
| `texture_mode` | 紋理細節等級（預設：`"medium"`）。 | COMBO | 是 | `"extreme-low"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"extreme-high"` |
| `resolution` | 紋理尺寸：Basic 為 2K、High 為 4K；若 `texture_mode` 為 extreme-high，則為 6K 與 12K（預設：`"Basic"`）。 | COMBO | 是 | `"Basic"`<br>`"High"` |
| `uhd_texture` | 銳化細微紋理細節，並將基礎色彩紋理的尺寸加倍，但 `texture_mode` 為 extreme-high 時除外。若結果出現偽影，請將其關閉（預設：False）。 | BOOLEAN | 是 | False<br>True |

### text 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `prompt` | 模型的文字描述（預設：空白）。 | STRING | 是 | 1 至 1024 個字元 |
| `face_count` | 三角形的大約數量；一個四邊形計為兩個。NGon 通常會回傳較少（預設：4000）。 | INT | 是 | 200 至 10000 |
| `mesh_mode` | glb 與 stl 檔案一律儲存三角形；若要保留四邊形與 n 邊形，請使用 fbx 或 obj（預設：`"Quad"`）。 | COMBO | 是 | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj 與 stl 不包含紋理（預設：`"glb"`）。 | COMBO | 是 | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `material` | None 僅回傳幾何並忽略紋理設定（預設：`"PBR"`）。 | COMBO | 是 | `"PBR"`<br>`"Shaded"`<br>`"None"` |
| `texture_mode` | 紋理細節等級（預設：`"medium"`）。 | COMBO | 是 | `"extreme-low"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"extreme-high"` |
| `resolution` | 紋理尺寸：Basic 為 2K、High 為 4K；若 `texture_mode` 為 extreme-high，則為 6K 與 12K（預設：`"Basic"`）。 | COMBO | 是 | `"Basic"`<br>`"High"` |
| `uhd_texture` | 銳化細微紋理細節，並將基礎色彩紋理的尺寸加倍，但 `texture_mode` 為 extreme-high 時除外。若結果出現偽影，請將其關閉（預設：False）。 | BOOLEAN | 是 | False<br>True |

### Rodin task 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `rodin_task_id` | 來自 Rodin Gen-2.5 節點的任務 ID。會依據該任務的影像或提示重新製作紋理。 | RODIN_TASK_ID, STRING | 是 | 不適用 |
| `face_count` | 三角形的大約數量；一個四邊形計為兩個。NGon 通常會回傳較少（預設：4000）。 | INT | 是 | 200 至 10000 |
| `mesh_mode` | glb 與 stl 檔案一律儲存三角形；若要保留四邊形與 n 邊形，請使用 fbx 或 obj（預設：`"Quad"`）。 | COMBO | 是 | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj 與 stl 不包含紋理（預設：`"glb"`）。 | COMBO | 是 | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `material` | None 僅回傳幾何並忽略紋理設定（預設：`"PBR"`）。 | COMBO | 是 | `"PBR"`<br>`"Shaded"`<br>`"None"` |
| `texture_mode` | 紋理細節等級（預設：`"medium"`）。 | COMBO | 是 | `"extreme-low"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"extreme-high"` |
| `resolution` | 紋理尺寸：Basic 為 2K、High 為 4K；若 `texture_mode` 為 extreme-high，則為 6K 與 12K（預設：`"Basic"`）。 | COMBO | 是 | `"Basic"`<br>`"High"` |
| `uhd_texture` | 銳化細微紋理細節，並將基礎色彩紋理的尺寸加倍，但 `texture_mode` 為 extreme-high 時除外。若結果出現偽影，請將其關閉（預設：False）。 | BOOLEAN | 是 | False<br>True |

### 3D model 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `model_3d` | GLB、FBX、OBJ、STL 或 USDZ 檔案，+Y 朝上，或 STL 使用 +Z 朝上。 | FILE3DGLB, FILE3DFBX, FILE3DOBJ, FILE3DSTL, FILE3DUSDZ, FILE3DANY | 是 | 不適用 |
| `face_count` | 三角形的大約數量；一個四邊形計為兩個。NGon 通常會回傳較少（預設：4000）。 | INT | 是 | 200 至 10000 |
| `mesh_mode` | glb 與 stl 檔案一律儲存三角形；若要保留四邊形與 n 邊形，請使用 fbx 或 obj（預設：`"Quad"`）。 | COMBO | 是 | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj 與 stl 不包含紋理（預設：`"glb"`）。 | COMBO | 是 | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `transfer_texture` | 將模型自身的紋理轉移到低多邊形網格。使用 `material` 為 Shaded 製作的模型會變成黑色；請改用來源 Rodin task 來處理（預設：True）。 | BOOLEAN | 是 | False<br>True |
| `resolution` | 紋理尺寸：Basic 為 2K、High 為 4K（預設：`"Basic"`）。 | COMBO | 是 | `"Basic"`<br>`"High"` |

**注意：** images 選項最多接受 5 張影像；批次影像會依每個影格計為一張。文字提示必須為 1 至 1024 個字元。`uhd_texture` 是進階輸入。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `model_file` | 所選檔案格式的已生成低多邊形 3D 模型。 | FILE3DANY |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Rodin3D_PolyGen/zh-TW.md)

---
**Source fingerprint (SHA-256):** `0b1e11a35fc2ba7cb390d9280c362ad54b2761ae4e51cab782544e76a7c1e9f0`
