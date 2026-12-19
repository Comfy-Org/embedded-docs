# Hi3D：分割模型

使用 Hi3D 將模型切割成可列印的部件。每個部件都會以獨立網格的形式包含在單一 GLB 檔案中，因此在 3D 檢視器或切片器中會以套件形式開啟。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `3D 模型` | 要分割的模型。GLB、STL 或 OBJ，最大 200 MB。 | FILE3D | 是 | GLB<br>STL<br>OBJ |
| `模式` | `"character"` 會依部件配置分割人物模型，`"general"` 會依形狀將任何模型分割成部件。選取模式後會顯示該模式專屬的輸入。 | DYNAMIC_COMBO | 是 | `"character"`<br>`"general"` |
| `種子` | 控制節點是否重新執行的種子；無論種子為何，結果都是非確定性的（預設：42）。 | INT | 是 | 0 至 2147483647 |

### 角色輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `template` | 用於切割人物模型的部件配置（預設：`"6 parts: head, torso, 2 arms, 2 legs"`）。 | COMBO | 是 | `"2 parts: head, body"`<br>`"3 parts: head, torso with arms, legs"`<br>`"4 parts: head, torso with arms, 2 legs"`<br>`"4 parts: head with torso, 2 arms, legs"`<br>`"5 parts: head with torso, 2 arms, 2 legs"`<br>`"6 parts: head, torso, 2 arms, 2 legs"` |
| `joint` | 部件之間的連接樣式（預設：`"ball"`）。 | COMBO | 是 | `"none"`<br>`"ball"`<br>`"dovetail"`<br>`"pin"` |
| `merge_joints` | 將接合件附加到部件上，而非製作成獨立零件（預設：True）。當 `joint` 為 `"none"` 時忽略此參數。 | BOOLEAN | 是 | True 或 False |

### 一般輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `detail` | 模型分割的精細程度（預設：`"medium"`）。 | COMBO | 是 | `"low"`<br>`"medium"`<br>`"high"` |

**注意：** 輸入必須是 GLB、STL 或 OBJ。節點會在上傳前檢查格式，並拒絕其他格式。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `GLB` | 一個 GLB 檔案，其中每個部件都是獨立網格。 | FILE3DGLB |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DSplitModelNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `d1f50abfffe008c836d4d58146494d8cdd42ba89c130f51b62305032b6851e20`
