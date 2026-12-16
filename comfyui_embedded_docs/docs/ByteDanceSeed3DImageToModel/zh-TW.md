# ByteDance Seed3D 3.0: Image(s) to Model

使用 ByteDance Seed3D 3.0 將單一物體的照片轉換為帶貼圖的 3D 模型。正面視圖為必填；背面視圖可補足正面視圖無法呈現的那一側。此節點也會回傳所生成貼圖的基礎色、金屬度與粗糙度貼圖。

## 輸入

### 通用輸入

| Parameter | Description | Data Type | Required | Range |
|-----------|-------------|-----------|----------|-------|
| `image_front` | 物體的正面視圖。必填。 | IMAGE | 是 | — |
| `image_back` | 物體背面視圖（選填）。背面視圖可補足正面視圖無法呈現的那一側。 | IMAGE | 否 | — |
| `image_left` | 物體左側視圖（選填）。 | IMAGE | 否 | — |
| `image_right` | 物體右側視圖（選填）。 | IMAGE | 否 | — |
| `image_top` | 物體頂部視圖（選填）。 | IMAGE | 否 | — |
| `image_bottom` | 物體底部視圖（選填）。 | IMAGE | 否 | — |
| `geometry_quality` | 網格細節等級。細緻的表面起伏從 `high` 開始支援；`low` 與 `medium` 的模型寬度約為 2 個單位，`high` 及以上約為 1 個單位。選擇某個等級後會顯示 `face_count`，而 `high` 及以上還會顯示 `geometry_detail`。（預設：`"low"`） | DYNAMIC_COMBO | 是 | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"`<br>`"ultra"` |
| `texture_resolution` | 所生成貼圖的解析度。（預設：`"4k"`） | COMBO | 是 | `"4k"`<br>`"8k"` |
| `file_format` | 3D 模型檔案的格式。（預設：`"glb"`） | COMBO | 是 | `"glb"`<br>`"usdz"` |
| `seed` | `seed` 決定節點是否應重新執行；無論種子為何，結果皆為非決定性的。（預設：42） | INT | 是 | 0 至 2147483647 |

### 幾何品質輸入

這些輸入會顯示在 `geometry_quality` 下方；`geometry_detail` 僅於 `high`、`xhigh` 與 `ultra` 時顯示。

| Parameter | Description | Data Type | Required | Range |
|-----------|-------------|-----------|----------|-------|
| `face_count` | 要生成的面數。限制取決於 `geometry_quality`：low 為 10,000 至 500,000（預設 300,000）、medium 為 30,000 至 1,000,000（預設 500,000）、high 為 30,000 至 2,000,000（預設 1,500,000）、xhigh 為 1,500,000 至 2,500,000（預設 2,000,000）、ultra 為 2,000,000 至 3,500,000（預設 2,500,000）。步進值為 1000。 | INT | 是 | 取決於 `geometry_quality` |
| `geometry_detail` | `micro` 保留細緻的表面細節；`smooth` 偏好較平滑的表面。（預設：`"micro"`） | COMBO | 是 | `"micro"`<br>`"smooth"` |

**注意：** 上傳前，每張影像會以白色填補至長寬比最多 2.5:1，且當其短邊低於 300 像素時會進行放大。一批影像僅以其第一張影像計。

## 輸出

| Output Name | Description | Data Type |
|-------------|-------------|-----------|
| `model_3d` | 以所選檔案格式生成的帶貼圖 3D 模型。 | FILE3DANY |
| `base_color` | 所生成貼圖的基礎色貼圖。 | IMAGE |
| `metallic` | 金屬度貼圖，取自金屬度-粗糙度貼圖。 | IMAGE |
| `roughness` | 粗糙度貼圖，取自金屬度-粗糙度貼圖。 | IMAGE |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeed3DImageToModel/zh-TW.md)

---
**Source fingerprint (SHA-256):** `6df8810b9a8e84b3a9c9b596bbdebb3ec027add1d2db5b45d7add2b556513077`
