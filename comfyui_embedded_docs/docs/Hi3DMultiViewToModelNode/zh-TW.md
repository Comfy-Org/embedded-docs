# Hi3D：多視角轉模型

使用 Hi3D v3.0，從一張正視圖加上選用的背視圖、左視圖和右視圖來建構 3D 模型。額外的角度可補齊單張圖片無法呈現的表面。Quality 和 Master 等級決定最終網格的面數，結果為單一 GLB 或 STL 檔案。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `正面` | 物件的正視圖。必填。 | IMAGE | 是 | 單張圖片 |
| `背面` | 物件的選用背視圖。 | IMAGE | 否 | 單張圖片 |
| `左側` | 物件左側的選用視圖。 | IMAGE | 否 | 單張圖片 |
| `右側` | 物件右側的選用視圖。 | IMAGE | 否 | 單張圖片 |
| `模型` | 品質等級。`"Quality"` 可讓您將 `face_count` 設為最多 2,000,000 面，`"Master"` 則最多 5,000,000 面。選取等級後會顯示其 `texture`、`face_count`、`remove_background`、`format` 和 `seed` 輸入。 | DYNAMIC_COMBO | 是 | `"Quality"`<br>`"Master"` |

### Quality 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `texture` | `"geometry only"` 會略過貼圖，`"texture"` 會加入色彩貼圖，`"texture + PBR"` 會加入金屬度-粗糙度貼圖（預設：`"texture + PBR"`）。 | COMBO | 是 | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `face_count` | 生成網格的面數（預設：2000000）。 | INT | 是 | 100000 至 2000000（步進值：10000） |
| `remove_background` | 將主體從背景中裁切出來（預設：True）。關閉此選項會建構整個場景，包含背景。 | BOOLEAN | 是 | True 或 False |
| `format` | 輸出檔案格式（預設：`"GLB"`）。STL 不包含貼圖。 | COMBO | 是 | `"GLB"`<br>`"STL"` |
| `seed` | 控制節點是否重新執行的種子值；無論種子值為何，結果都是非確定性的（預設：42）。 | INT | 是 | 0 至 2147483647 |

### Master 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `texture` | `"geometry only"` 會略過貼圖，`"texture"` 會加入色彩貼圖，`"texture + PBR"` 會加入金屬度-粗糙度貼圖（預設：`"texture + PBR"`）。 | COMBO | 是 | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `face_count` | 生成網格的面數（預設：5000000）。 | INT | 是 | 100000 至 5000000（步進值：10000） |
| `remove_background` | 將主體從背景中裁切出來（預設：True）。關閉此選項會建構整個場景，包含背景。 | BOOLEAN | 是 | True 或 False |
| `format` | 輸出檔案格式（預設：`"GLB"`）。STL 不包含貼圖。 | COMBO | 是 | `"GLB"`<br>`"STL"` |
| `seed` | 控制節點是否重新執行的種子值；無論種子值為何，結果都是非確定性的（預設：42）。 | INT | 是 | 0 至 2147483647 |

**注意：** 只有 `front` 是必填的。您可以連接 `back`、`left` 和 `right` 的任意組合，或將其留空。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `model_3d` | 以所選格式生成的 3D 模型。 | FILE3D |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DMultiViewToModelNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `76ffb4b80bd3c47e7d32a3a59c10f284ed756083342115194097bae93a459cd5`
