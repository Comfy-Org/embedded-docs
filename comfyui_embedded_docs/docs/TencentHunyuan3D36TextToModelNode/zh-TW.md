# Hy3D 3.6: Text to Model

使用 Hunyuan3D 3.6（Hy3D 3.6）從文字提示生成帶紋理的 3D 模型。選擇風格與面數預算，並可選擇回傳僅含幾何、不帶紋理的網格。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `prompt` | 要生成之模型的文字描述。最多 1024 個字元。 | STRING | 是 | 1 至 1024 個字元 |
| `style` | 生成模型的風格。`qinghuaci` 為青花瓷。（預設：`"none"`） | COMBO | 是 | `"none"`<br>`"cartoon"`<br>`"china_style"`<br>`"cyberpunk"`<br>`"qinghuaci"`<br>`"sculpture"` |
| `face_count` | 目標面數的近似值；實際結果可能不同。（預設：500000） | INT | 是 | 1000 至 2000000 |
| `generate_type` | 節點生成的內容。`"Geometry"` 僅以 GLB 格式回傳不帶紋理的網格。 | DYNAMIC_COMBO | 是 | `"Normal"`<br>`"Geometry"` |
| `seed` | `seed` 控制節點是否應重新執行；無論 `seed` 為何，結果皆不具確定性。（預設：42） | INT | 是 | 0 至 2147483647 |

### "Normal" 輸入

當 `generate_type` 設為 `"Normal"` 時，這些輸入會出現。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | 生成紋理的解析度。（預設：`"4k"`） | COMBO | 是 | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | 產生基於物理渲染的材質貼圖。（預設：False） | BOOLEAN | 是 | True<br>False |
| `bake_lighting` | 將光照與陰影烘焙到紋理中。關閉時會保留平坦的基礎顏色，在 3D 應用程式中能正確重新打光。（預設：False） | BOOLEAN | 是 | True<br>False |

**限制條件：**

* `prompt` 必須至少包含 1 個字元，最多 1024 個字元。
* `face_count` 僅為近似目標；服務可能回傳面數不同的網格。
* 當 `generate_type` 設為 `"Geometry"` 時，僅會填入 GLB 輸出；OBJ 與紋理輸出會保持空白。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `GLB` | 生成的模型，GLB 格式。 | FILE3DGLB |
| `OBJ` | 生成的模型，OBJ 格式，包含其紋理。僅生成幾何體時為空。 | FILE3DOBJ |
| `texture_image` | 基礎顏色紋理。 | IMAGE |
| `metallic` | 金屬度貼圖。 | IMAGE |
| `normal` | 法線貼圖。 | IMAGE |
| `roughness` | 粗糙度貼圖。 | IMAGE |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36TextToModelNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `491a89d621e01e1e7bbb3d3eeb68b4a92e97576878c67bebd572451c8efca081`
