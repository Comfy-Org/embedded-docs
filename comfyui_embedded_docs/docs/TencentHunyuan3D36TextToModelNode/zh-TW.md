# Hy3D 3.6: Text to Model

使用 Hunyuan3D 3.6（Hy3D 3.6）從文字提示詞生成帶貼圖的 3D 模型。選擇風格與面數預算，並可選擇性地回傳僅含幾何、未帶貼圖的網格。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `提示詞` | 要生成之模型的文字描述。最多 1024 個字元。 | STRING | 是 | 1 至 1024 個字元 |
| `風格` | 所生成模型的風格。`qinghuaci` 為青花瓷。（預設：`"none"`） | COMBO | 是 | `"none"`<br>`"cartoon"`<br>`"china_style"`<br>`"cyberpunk"`<br>`"qinghuaci"`<br>`"sculpture"` |
| `面數` | 近似目標面數；實際結果可能有所不同。（預設：500000） | INT | 是 | 1000 至 2000000 |
| `generate_type` | 節點生成的內容。`"Geometry"` 僅以 GLB 形式回傳無紋理網格，OBJ 輸出也會一併攜帶同一檔案。 | DYNAMIC_COMBO | 是 | `"Normal"`<br>`"Geometry"` |
| `seed` | `seed` 控制節點是否應重新執行；無論種子值為何，結果皆為非確定性的。（預設：42） | INT | 是 | 0 至 2147483647 |

### "Normal" 輸入

當 `generate_type` 設為 `"Normal"` 時，會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | 所生成貼圖的解析度。（預設：`"4k"`） | COMBO | 是 | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | 生成基於物理的渲染材質貼圖。（預設：False） | BOOLEAN | 是 | True<br>False |
| `bake_lighting` | 將光照與陰影烘焙至貼圖中。關閉時會保留平坦的基礎色，在 3D 應用程式中可正確地重新打光。（預設：False） | BOOLEAN | 是 | True<br>False |

**限制：**

* 提示詞必須至少包含 1 個字元，最多 1024 個字元。
* `面數` 僅為近似目標；回傳的網格面數可能不同。
* 只要 API 回應中沒有 OBJ 檔案，OBJ 輸出就會攜帶相同的 GLB 檔案；`"Geometry"` 執行從不傳回 OBJ 檔案，因此 GLB 輸出包含網格，紋理輸出則保持空白。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `GLB` | 以 GLB 格式生成的模型。 | FILE3DGLB |
| `OBJ` | 以 OBJ 格式生成的模型。紋理透過獨立的紋理輸出提供。當回應中沒有 OBJ 檔案時，此輸出會攜帶與 GLB 輸出相同的 GLB 檔案。 | FILE3DOBJ |
| `texture_image` | 基礎色貼圖。 | IMAGE |
| `金屬度` | 金屬度貼圖。僅生成幾何的執行中為空白；當 OBJ 結果沒有金屬度貼圖時，為 1x1 的黑色影像。 | IMAGE |
| `法線` | 法線貼圖。僅生成幾何的執行中為空白；當 OBJ 結果沒有法線貼圖時，為 1x1 的黑色影像。 | IMAGE |
| `粗糙度` | 粗糙度貼圖。僅生成幾何的執行中為空白；當 OBJ 結果沒有粗糙度貼圖時，為 1x1 的黑色影像。 | IMAGE |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36TextToModelNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `c178bffefd97ef71e3d1ee19179d4b6fce9fbcb6080c79ac07e96f33b832d2d4`
