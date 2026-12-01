# Hy3D 3.6: Image(s) to Model

使用 Hunyuan3D 3.6（Hy3D 3.6）從一張或多張影像生成帶有紋理的 3D 模型。必須提供正面視圖，最多可再連接三個視圖以改善結果。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `image` | 主體的正面視圖。 | IMAGE | 是 | - |
| `image_left` | 主體的左側視圖。選用。 | IMAGE | 否 | - |
| `image_right` | 主體的右側視圖。選用。 | IMAGE | 否 | - |
| `image_back` | 主體的背面視圖。選用。 | IMAGE | 否 | - |
| `face_count` | 目標面數的近似值；實際結果可能有所差異。（預設：500000） | INT | 是 | 1000 至 2000000 |
| `generate_type` | 節點所生成的內容。`"Geometry"` 僅回傳未貼圖的網格，格式為 GLB。 | DYNAMIC_COMBO | 是 | `"Normal"`<br>`"Geometry"` |
| `seed` | 種子用於控制節點是否應重新執行；無論種子為何，結果皆不具確定性。（預設：42） | INT | 是 | 0 至 2147483647 |

### "Normal" 輸入

當 `generate_type` 設為 `"Normal"` 時，會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | 所生成紋理的解析度。（預設：`"4k"`） | COMBO | 是 | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | 生成基於物理的渲染材質貼圖。（預設：False） | BOOLEAN | 是 | True<br>False |
| `bake_lighting` | 將光照與陰影烘焙至紋理中。關閉時會保留平面的基礎顏色，在 3D 應用中可正確地重新打光。（預設：False） | BOOLEAN | 是 | True<br>False |

**限制條件：**

* 每張影像在上傳前會將長邊縮放至最多 4900 像素，且縮放後每邊仍必須至少為 128 像素。
* 連接 `image_left`、`image_right` 或 `image_back` 中任一項，會將請求切換為多視圖模式。
* `face_count` 僅為近似目標；回傳的網格面數可能有所不同。
* 當 `generate_type` 設為 `"Geometry"` 時，僅會填入 GLB 輸出；OBJ 與紋理輸出會保持空白。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `GLB` | 以 GLB 格式生成的模型。 | FILE3DGLB |
| `OBJ` | 以 OBJ 格式生成的模型，包含其紋理。僅生成幾何時為空白。 | FILE3DOBJ |
| `texture_image` | 基礎顏色紋理。 | IMAGE |
| `metallic` | 金屬度貼圖。若結果沒有此貼圖，則為 1x1 的黑色影像。 | IMAGE |
| `normal` | 法線貼圖。若結果沒有此貼圖，則為 1x1 的黑色影像。 | IMAGE |
| `roughness` | 粗糙度貼圖。若結果沒有此貼圖，則為 1x1 的黑色影像。 | IMAGE |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36ImageToModelNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `0e256e70748dd22eeae7c89c2d9b3cfaf391631301d31d011913b27a5f5f2407`
