# Rodin 3D 綁定

Rodin 3D Rigging 節點會使用 Rodin API，為 3D 角色或生物添加骨架與蒙皮權重，並可選擇性地加入內建動畫。它會接受 Rodin 任務 ID 或 3D 模型檔案，並傳回已綁定的模型。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `rodin_task_id` | 來自 Rodin Gen-2.5 節點的任務 ID。連結此項或 `model_3d` 其中之一。 | RODIN_TASK_ID, STRING | 否 | 不適用 |
| `model_3d` | 單一角色的 GLB、FBX、OBJ、STL 或 USDZ 檔案，角色需直立並面向前方：+Y 向上且 +Z 向前，或是 STL 的 +Z 向上且 -Y 向前。連結此項或 `rodin_task_id` 其中之一。 | FILE3DGLB, FILE3DFBX, FILE3DOBJ, FILE3DSTL, FILE3DUSDZ, FILE3DANY | 否 | 不適用 |
| `骨架` | auto 會挑選最接近的骨架。若要添加動畫，請自行選擇一個。 | DYNAMIC_COMBO | 是 | `"auto"`<br>`"human"`<br>`"quadruped"`<br>`"bird"`<br>`"dragon"`<br>`"kaiju"` |
| `skinning_method` | 表面如何跟隨骨骼。若部位拉伸或撕裂，請嘗試另一個選項。進階輸入（預設：`"core"`）。 | COMBO | 是 | `"shell"`<br>`"core"` |
| `種子` | 不會傳送給 Rodin。變更此值可用相同輸入再次執行（預設：42）。 | INT | 是 | 0 至 2147483647 |

### auto 輸入

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `export_format` | 使用 model_3d 時，fbx 會破壞具有法線、金屬度或粗糙度貼圖的模型紋理；請使用 glb，或改用 rodin_task_id 取代 model_3d（預設：`"glb"`）。 | COMBO | 是 | `"glb"`<br>`"fbx"` |

### human 輸入

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `animation` | 要在綁定上播放的內建動畫片段。`none` 不會添加動畫（預設：`"none"`）。 | COMBO | 是 | `"none"`<br>有多個選項可用（220 個人類動畫） |
| `in_place` | 讓循環動畫（例如原地行走）保持在原地，而不是向前移動（預設：False）。 | BOOLEAN | 是 | False<br>True |
| `export_format` | 使用 model_3d 時，fbx 會破壞具有法線、金屬度或粗糙度貼圖的模型紋理；請使用 glb，或改用 rodin_task_id 取代 model_3d。Unreal Engine 5、Unity 與 ActorCore 骨架需要來自 Gen-2.5 模型的 rodin_task_id；以 Fast 模式製作，或使用 polygon_count 2K-Triangle 或 20K-Triangle 的模型不受支援（預設：`"glb"`）。 | COMBO | 是 | `"glb"`<br>`"fbx"`<br>`"fbx (Unreal Engine 5)"`<br>`"fbx (Unity)"`<br>`"fbx (ActorCore)"` |

### quadruped 輸入

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `animation` | 要在綁定上播放的內建動畫片段。`none` 不會添加動畫（預設：`"none"`）。 | COMBO | 是 | `"none"`<br>有多個選項可用（187 個四足動畫） |
| `in_place` | 讓循環動畫（例如原地行走）保持在原地，而不是向前移動（預設：False）。 | BOOLEAN | 是 | False<br>True |
| `export_format` | 使用 model_3d 時，fbx 會破壞具有法線、金屬度或粗糙度貼圖的模型紋理；請使用 glb，或改用 rodin_task_id 取代 model_3d（預設：`"glb"`）。 | COMBO | 是 | `"glb"`<br>`"fbx"` |

### bird 輸入

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `animation` | 要在綁定上播放的內建動畫片段。`none` 不會添加動畫（預設：`"none"`）。 | COMBO | 是 | `"none"`<br>`"fly (bird_000001)"`<br>`"fly start (bird_000000)"`<br>`"glide (bird_000002)"`<br>`"hovering (bird_000003)"`<br>`"idle standing (bird_000004)"`<br>`"run (bird_000005)"`<br>`"walk (bird_000006)"` |
| `in_place` | 讓循環動畫（例如原地行走）保持在原地，而不是向前移動（預設：False）。 | BOOLEAN | 是 | False<br>True |
| `export_format` | 使用 model_3d 時，fbx 會破壞具有法線、金屬度或粗糙度貼圖的模型紋理；請使用 glb，或改用 rodin_task_id 取代 model_3d（預設：`"glb"`）。 | COMBO | 是 | `"glb"`<br>`"fbx"` |

### dragon 輸入

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `animation` | 要在綁定上播放的內建動畫片段。`none` 不會添加動畫（預設：`"none"`）。 | COMBO | 是 | `"none"`<br>有多個選項可用（187 個四足動畫） |
| `in_place` | 讓循環動畫（例如原地行走）保持在原地，而不是向前移動（預設：False）。 | BOOLEAN | 是 | False<br>True |
| `export_format` | 使用 model_3d 時，fbx 會破壞具有法線、金屬度或粗糙度貼圖的模型紋理；請使用 glb，或改用 rodin_task_id 取代 model_3d（預設：`"glb"`）。 | COMBO | 是 | `"glb"`<br>`"fbx"` |

### kaiju 輸入

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `animation` | 要在綁定上播放的內建動畫片段。`none` 不會添加動畫（預設：`"none"`）。 | COMBO | 是 | `"none"`<br>有多個選項可用（220 個人類動畫） |
| `in_place` | 讓循環動畫（例如原地行走）保持在原地，而不是向前移動（預設：False）。 | BOOLEAN | 是 | False<br>True |
| `export_format` | 使用 model_3d 時，fbx 會破壞具有法線、金屬度或粗糙度貼圖的模型紋理；請使用 glb，或改用 rodin_task_id 取代 model_3d（預設：`"glb"`）。 | COMBO | 是 | `"glb"`<br>`"fbx"` |

**注意：** `rodin_task_id` 與 `model_3d` 必須恰好連結其中一個；沒有檔案的載入器視為空。Unreal Engine 5、Unity 與 ActorCore 匯出格式需要來自 Rodin Gen-2.5 節點的 `rodin_task_id`，而非 `model_3d`。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `model_file` | 所選匯出格式的已綁定 3D 模型；若有設定所選動畫，則包含該動畫。 | FILE3DANY |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Rodin3D_Rigging/zh-TW.md)

---
**Source fingerprint (SHA-256):** `374ba1bce958123db385fa85848efe709eed674314b7d458a20415bbc8c5fe14`
