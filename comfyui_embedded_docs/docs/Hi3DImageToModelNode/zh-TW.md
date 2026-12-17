# Hi3D：影像轉模型

使用 Hi3D v3.0 從單張圖片生成 3D 模型。選擇等級：Flash 最快，會自行決定面數；Quality 與 Master 可讓你為最終網格設定面數上限。此節點會回傳一個檔案，可為帶貼圖的 GLB，或用於列印的純 STL。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `影像` | 要轉換為 3D 模型的物件圖片。 | IMAGE | 是 | 單張圖片 |
| `模型` | 品質等級。`"Flash"` 最快，會自行決定面數；`"Quality"` 與 `"Master"` 可讓你設定 `face_count`，最高分別為 2,000,000 與 5,000,000 個面。選擇等級後會顯示其 `texture`、`remove_background`、`format` 與 `seed` 輸入。 | DYNAMIC_COMBO | 是 | `"Flash"`<br>`"Quality"`<br>`"Master"` |

### Flash 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `texture` | `"geometry only"` 會略過貼圖，`"texture"` 會加入色彩貼圖，`"texture + PBR"` 會加入金屬度-粗糙度貼圖（預設：`"texture + PBR"`）。 | COMBO | 是 | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `remove_background` | 將主體從背景中裁切出來（預設：True）。關閉此選項則會建立包含背景的完整場景。 | BOOLEAN | 是 | True 或 False |
| `format` | 輸出檔案格式（預設：`"GLB"`）。STL 沒有貼圖。 | COMBO | 是 | `"GLB"`<br>`"STL"` |
| `seed` | 控制節點是否重新執行的種子；無論種子為何，結果都是非確定性的（預設：42）。 | INT | 是 | 0 至 2147483647 |

### Quality 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `texture` | `"geometry only"` 會略過貼圖，`"texture"` 會加入色彩貼圖，`"texture + PBR"` 會加入金屬度-粗糙度貼圖（預設：`"texture + PBR"`）。 | COMBO | 是 | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `face_count` | 生成網格中的面數（預設：2000000）。 | INT | 是 | 100000 至 2000000（步進值：10000） |
| `remove_background` | 將主體從背景中裁切出來（預設：True）。關閉此選項則會建立包含背景的完整場景。 | BOOLEAN | 是 | True 或 False |
| `format` | 輸出檔案格式（預設：`"GLB"`）。STL 沒有貼圖。 | COMBO | 是 | `"GLB"`<br>`"STL"` |
| `seed` | 控制節點是否重新執行的種子；無論種子為何，結果都是非確定性的（預設：42）。 | INT | 是 | 0 至 2147483647 |

### Master 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `texture` | `"geometry only"` 會略過貼圖，`"texture"` 會加入色彩貼圖，`"texture + PBR"` 會加入金屬度-粗糙度貼圖（預設：`"texture + PBR"`）。 | COMBO | 是 | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `face_count` | 生成網格中的面數（預設：5000000）。 | INT | 是 | 100000 至 5000000（步進值：10000） |
| `remove_background` | 將主體從背景中裁切出來（預設：True）。關閉此選項則會建立包含背景的完整場景。 | BOOLEAN | 是 | True 或 False |
| `format` | 輸出檔案格式（預設：`"GLB"`）。STL 沒有貼圖。 | COMBO | 是 | `"GLB"`<br>`"STL"` |
| `seed` | 控制節點是否重新執行的種子；無論種子為何，結果都是非確定性的（預設：42）。 | INT | 是 | 0 至 2147483647 |

**注意：**`"Flash"` 沒有 `face_count` 輸入；它會自行選擇面數。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `model_3d` | 以所選格式生成的 3D 模型。 | FILE3D |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DImageToModelNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `df3a70b35d8d4d98ab0a7460e9aa7da697eca0a369b3fea9fc0762b92369e043`
