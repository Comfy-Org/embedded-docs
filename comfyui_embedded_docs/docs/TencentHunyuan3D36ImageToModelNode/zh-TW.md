# Hy3D 3.6: Image(s) to Model

使用 Hunyuan3D 3.6（Hy3D 3.6）從一張或多張影像產生帶有貼圖的 3D 模型。必須提供前視圖，且最多可再連接三個視圖以改善結果。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `image` | 主體的前視圖。 | IMAGE | 是 | - |
| `image_left` | 主體的左視圖。選填。 | IMAGE | 否 | - |
| `image_right` | 主體的右視圖。選填。 | IMAGE | 否 | - |
| `image_back` | 主體的後視圖。選填。 | IMAGE | 否 | - |
| `face_count` | 近似目標面數；結果可能不同。（預設：500000） | INT | 是 | 1000 至 2000000 |
| `generate_type` | 節點產生的內容。`"Geometry"` 僅傳回未貼圖的網格，格式為 GLB。 | DYNAMIC_COMBO | 是 | `"Normal"`<br>`"Geometry"` |
| `seed` | `seed` 控制節點是否應重新執行；無論 `seed` 為何，結果皆不具決定性。（預設：42） | INT | 是 | 0 至 2147483647 |

### "Normal" 輸入

當 `generate_type` 設為 `"Normal"` 時，會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | 產生之貼圖的解析度。（預設：`"4k"`） | COMBO | 是 | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | 產生基於物理的渲染材質貼圖。（預設：False） | BOOLEAN | 是 | True<br>False |
| `bake_lighting` | 將光照與陰影烘焙至貼圖中。關閉時會保留平面底色，以便在 3D 應用程式中正確重新打光。（預設：False） | BOOLEAN | 是 | True<br>False |

**限制：**

* 每張影像在上傳前會將長邊縮放至最多 4900 像素，縮放後每邊仍須至少 128 像素。
* 連接 `image_left`、`image_right` 或 `image_back` 任一項，會將請求切換為多視圖模式。
* `face_count` 僅為近似目標；傳回的網格可能具有不同的面數。
* 當 `generate_type` 設為 `"Geometry"` 時，僅會填入 GLB 輸出；OBJ 與貼圖輸出會保持空白。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `GLB` | 產生的模型，格式為 GLB。 | FILE3DGLB |
| `OBJ` | 產生的模型，格式為 OBJ，並包含其貼圖。僅產生幾何時為空白。 | FILE3DOBJ |
| `texture_image` | 基礎顏色貼圖。 | IMAGE |
| `metallic` | 金屬度貼圖。僅產生幾何時為空白；若 OBJ 結果沒有金屬度貼圖，則為黑色 1x1 影像。 | IMAGE |
| `normal` | 法線貼圖。僅產生幾何時為空白；若 OBJ 結果沒有法線貼圖，則為黑色 1x1 影像。 | IMAGE |
| `roughness` | 粗糙度貼圖。僅產生幾何時為空白；若 OBJ 結果沒有粗糙度貼圖，則為黑色 1x1 影像。 | IMAGE |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36ImageToModelNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `0e256e70748dd22eeae7c89c2d9b3cfaf391631301d31d011913b27a5f5f2407`
