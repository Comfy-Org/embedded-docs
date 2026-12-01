# Hy3D 3.6: Image(s) to Model

使用 Hunyuan3D 3.6（Hy3D 3.6）從一張或多張影像生成帶有紋理的 3D 模型。必須提供正面視圖，並且最多可再連接三個視圖以改善結果。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `image` | 主體的正面視圖。 | IMAGE | 是 | - |
| `image_left` | 主體的左側視圖。選填。 | IMAGE | 否 | - |
| `image_right` | 主體的右側視圖。選填。 | IMAGE | 否 | - |
| `image_back` | 主體的背面視圖。選填。 | IMAGE | 否 | - |
| `face_count` | 近似目標面數；實際結果可能有所不同。（預設：500000） | INT | 是 | 1000 至 2000000 |
| `generate_type` | 此節點生成的內容。`"Geometry"` 僅以 GLB 形式回傳未貼圖的網格。 | DYNAMIC_COMBO | 是 | `"Normal"`<br>`"Geometry"` |
| `seed` | 種子決定節點是否應重新執行；無論種子為何，結果皆不具確定性。（預設：42） | INT | 是 | 0 至 2147483647 |

### "Normal" 輸入

當 `generate_type` 設為 `"Normal"` 時，會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | 生成紋理的解析度。（預設：`"4k"`） | COMBO | 是 | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | 生成基於物理的渲染材質貼圖。（預設：False） | BOOLEAN | 是 | True<br>False |
| `bake_lighting` | 將光照與陰影烘焙至紋理中。關閉時會保留平坦的基礎顏色，在 3D 應用中可正確地重新打光。（預設：False） | BOOLEAN | 是 | True<br>False |

**限制：**

* 每張已連接的影像，其每一邊必須至少為 128 像素。
* 影像在上傳前會將長邊縮小至最多 4900 像素。
* 連接 `image_left`、`image_right` 或 `image_back` 中任一項，會將請求切換為多視圖模式。
* `face_count` 僅為近似目標；服務可能回傳面數不同的網格。
* 當 `generate_type` 設為 `"Geometry"` 時，僅會填入 GLB 輸出；OBJ 與紋理輸出會保持為空。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `GLB` | 以 GLB 格式生成的模型。 | FILE3DGLB |
| `OBJ` | 以 OBJ 格式生成的模型及其紋理。僅幾何模式下為空。 | FILE3DOBJ |
| `texture_image` | 基礎顏色紋理。 | IMAGE |
| `metallic` | 金屬度貼圖。 | IMAGE |
| `normal` | 法線貼圖。 | IMAGE |
| `roughness` | 粗糙度貼圖。 | IMAGE |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36ImageToModelNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `0e256e70748dd22eeae7c89c2d9b3cfaf391631301d31d011913b27a5f5f2407`
