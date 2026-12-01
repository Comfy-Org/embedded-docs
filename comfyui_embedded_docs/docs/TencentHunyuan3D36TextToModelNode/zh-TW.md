# Hy3D 3.6: Text to Model

使用 Hunyuan3D 3.6（Hy3D 3.6）從文字提示生成帶有紋理的 3D 模型。選擇風格與面數預算，並可選擇僅回傳未經貼圖的純幾何網格。

## 輸入

### 通用輸入

| 參數 | 說明 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `prompt` | 要生成之模型的文字描述。最多 1024 個字元。 | STRING | 是 | 1 至 1024 個字元 |
| `style` | 生成模型的風格。`qinghuaci` 為青花瓷。（預設：`"none"`） | COMBO | 是 | `"none"`<br>`"cartoon"`<br>`"china_style"`<br>`"cyberpunk"`<br>`"qinghuaci"`<br>`"sculpture"` |
| `face_count` | 近似目標面數；實際結果可能有所不同。（預設：500000） | INT | 是 | 1000 至 2000000 |
| `generate_type` | 節點生成的內容。`"Geometry"` 僅回傳未貼圖的 GLB 網格。 | DYNAMIC_COMBO | 是 | `"Normal"`<br>`"Geometry"` |
| `seed` | 種子用於控制節點是否應重新執行；無論種子為何，結果皆不具確定性。（預設：42） | INT | 是 | 0 至 2147483647 |

### `"Normal"` 輸入

當 `generate_type` 設為 `"Normal"` 時，會顯示這些輸入。

| 參數 | 說明 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | 生成紋理的解析度。（預設：`"4k"`） | COMBO | 是 | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | 生成基於物理的渲染材質貼圖。（預設：False） | BOOLEAN | 是 | True<br>False |
| `bake_lighting` | 將光照與陰影烘焙至紋理中。關閉時會保留平坦的基礎顏色，在 3D 應用中能正確地重新打光。（預設：False） | BOOLEAN | 是 | True<br>False |

**限制條件：**

* 提示必須包含至少 1 個字元，且最多 1024 個字元。
* `face_count` 僅為近似目標；回傳的網格面數可能不同。
* 當 `generate_type` 設為 `"Geometry"` 時，僅會填入 GLB 輸出；OBJ 與紋理輸出則保持空白。

## 輸出

| 輸出名 | 說明 | 資料類型 |
|-------------|-------------|-----------|
| `GLB` | 以 GLB 格式生成的模型。 | FILE3DGLB |
| `OBJ` | 以 OBJ 格式生成的模型。紋理會透過獨立的紋理輸出提供，而僅生成幾何時該輸出為空。 | FILE3DOBJ |
| `texture_image` | 基礎顏色紋理。 | IMAGE |
| `metallic` | 金屬度貼圖。若結果沒有此貼圖，則為 1x1 的黑色影像。 | IMAGE |
| `normal` | 法線貼圖。若結果沒有此貼圖，則為 1x1 的黑色影像。 | IMAGE |
| `roughness` | 粗糙度貼圖。若結果沒有此貼圖，則為 1x1 的黑色影像。 | IMAGE |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36TextToModelNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `491a89d621e01e1e7bbb3d3eeb68b4a92e97576878c67bebd572451c8efca081`
