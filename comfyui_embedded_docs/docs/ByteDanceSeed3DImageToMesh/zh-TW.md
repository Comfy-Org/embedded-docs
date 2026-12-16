# ByteDance Seed3D 3.0: Image(s) to Mesh

將單一物件的照片轉換為無貼圖的 3D 網格，使用 ByteDance Seed3D 3.0，可用於 3D 列印或作為基礎模型。必須提供前視圖；後視圖可補足前視圖無法顯示的一側。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `image_front` | 物件的前視圖。必填。 | IMAGE | 是 | — |
| `image_back` | 選填的物件後視圖。後視圖可補足前視圖無法顯示的一側。 | IMAGE | 否 | — |
| `image_left` | 選填的物件左視圖。 | IMAGE | 否 | — |
| `image_right` | 選填的物件右視圖。 | IMAGE | 否 | — |
| `image_top` | 選填的物件頂視圖。 | IMAGE | 否 | — |
| `image_bottom` | 選填的物件底視圖。 | IMAGE | 否 | — |
| `geometry_quality` | 網格細節等級。精細表面起伏從 `high` 開始；`low` 與 `medium` 模型寬度約 2 個單位，`high` 及以上約 1 個單位。選擇級別後會顯示 `face_count`，若為 `high` 及以上則還會顯示 `geometry_detail`。（預設：`"low"`） | DYNAMIC_COMBO | 是 | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"`<br>`"ultra"` |
| `file_format` | 輸出網格格式。`glb` 會傳回 GLB 網格；`stl` 與 `3mf` 會傳回可列印的檔案，並依 `size_mm` 縮放。（預設：`"glb"`） | DYNAMIC_COMBO | 是 | `"glb"`<br>`"stl"`<br>`"3mf"` |
| `seed` | 種子決定節點是否應重新執行；無論種子為何，結果都是非確定性的。（預設：42） | INT | 是 | 0 至 2147483647 |

### 幾何品質輸入

這些輸入會顯示在 `geometry_quality` 下方；`geometry_detail` 僅在 `high`、`xhigh` 與 `ultra` 時顯示。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `face_count` | 要產生的面數。限制取決於 `geometry_quality`：low 為 10,000 至 500,000（預設 300,000），medium 為 30,000 至 1,000,000（預設 500,000），high 為 30,000 至 2,000,000（預設 1,500,000），xhigh 為 1,500,000 至 2,500,000（預設 2,000,000），ultra 為 2,000,000 至 3,500,000（預設 2,500,000）。步進值 1000。 | INT | 是 | 取決於 `geometry_quality` |
| `geometry_detail` | `micro` 保留精細表面細節；`smooth` 偏好較平滑的表面。（預設：`"micro"`） | COMBO | 是 | `"micro"`<br>`"smooth"` |

### 檔案格式輸入

當 `file_format` 設為 `stl` 或 `3mf` 時，會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `size_mm` | 模型最長邊的長度，單位為毫米。（預設：100） | INT | 是 | 1 至 1000 |

**注意：** 上傳前，每張影像會以白色填補至長寬比最多 2.5:1，且若短邊小於 300 像素則會放大。一批影像會以其第一張影像計算。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `model_3d` | 以所選檔案格式產生的 3D 網格。 | FILE3DANY |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeed3DImageToMesh/zh-TW.md)

---
**Source fingerprint (SHA-256):** `a712e922acbb26b117e690864d947995ad7a4e9750194223d77591a1917fb4c1`
