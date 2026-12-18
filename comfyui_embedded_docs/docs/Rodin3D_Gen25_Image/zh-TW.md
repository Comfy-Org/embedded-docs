# Rodin 3D Gen-2.5 - 圖像轉 3D

## 概覽

此節點使用 Rodin Gen-2.5 API，從一至五張參考影像生成 3D 模型。您可以選擇 Fast、Regular 或 Extreme-High 品質模式，以在生成速度與成本之間取得平衡。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `images` | 1 至 5 張輸入影像。當提供多張影像時，第一張影像用於材質。 | IMAGE | 是 | 1 至 5 張影像 |
| `mode` | 生成品質模式。較高品質模式會產生更好的結果，但成本更高。 | COMBO | 是 | `"Fast"`<br>`"Regular"`<br>`"Extreme-High"` |
| `material` | 生成之 3D 模型的材質類型。 | COMBO | 是 | `"PBR"`<br>`"Matte"` |
| `geometry_file_format` | 3D 模型幾何的輸出檔案格式。 | COMBO | 是 | `"glb"`<br>`"obj"`<br>`"stl"`<br>`"usdz"` |
| `texture_mode` | 紋理生成模式。「Original」會保留輸入紋理，「Clean」會移除紋理，「Style」會套用風格化紋理。 | COMBO | 是 | `"Original"`<br>`"Clean"`<br>`"Style"` |
| `seed` | 用於重現結果的隨機種子。使用相同的種子可獲得相同的輸出。 | INT | 是 | 0 至 2147483647 |
| `TAPose` | 是否對生成的模型套用 T-pose。 | BOOLEAN | 是 | True 或 False |
| `hd_texture` | 是否生成高解析度紋理貼圖。 | BOOLEAN | 是 | True 或 False |
| `texture_delight` | 是否在生成紋理前移除輸入影像中的光照。 | BOOLEAN | 是 | True 或 False |
| `use_original_alpha` | 是否使用輸入影像中的原始 alpha 通道。 | BOOLEAN | 是 | True 或 False |
| `addon_highpack` | 是否除了標準版本外，還生成模型的高多邊形版本。 | BOOLEAN | 是 | True 或 False |
| `bbox_width` | 生成模型邊界框的寬度，單位為公分。 | INT | 是 | 1 至 1000 |
| `bbox_height` | 生成模型邊界框的高度，單位為公分。 | INT | 是 | 1 至 1000 |
| `bbox_length` | 生成模型邊界框的長度，單位為公分。 | INT | 是 | 1 至 1000 |
| `height_cm` | 生成模型的高度，單位為公分。 | INT | 是 | 1 至 300 |

**影像數量注意事項：** 此節點接受 1 至 5 張影像。若提供一批影像（例如 4 張影像的批次），批次中的每張影像都會被視為獨立的輸入影像。提供超過 5 張影像會導致錯誤。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `model_file` | 以所選幾何格式生成的 3D 模型檔案。 | FILE3D |
| `rodin_task_id` | 此次生成的任務 ID。將其傳遞給後續可接受 `rodin_task_id` 的 Rodin 節點，而不必再次上傳模型檔案。 | RODIN_TASK_ID, STRING |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Rodin3D_Gen25_Image/zh-TW.md)

---
**Source fingerprint (SHA-256):** `0b61e4282c24ac517661af110137ffeadd874b06069672e8c8f46c2a79fa9c63`
