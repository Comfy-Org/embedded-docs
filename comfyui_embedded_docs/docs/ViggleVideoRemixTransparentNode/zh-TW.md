# Viggle 影片混搭（透明）

Viggle Video Remix (Transparent) 節點會使用 Viggle 將影片中的主要人物替換為圖片中的角色，並回傳影格以及角色的遮罩。使用 Join Image with Alpha 和 Save WEBM 來輸出透明影片：編解碼器選擇 vp9（av1 會丟棄 Alpha 通道），並將 fps 設為 25（預設為 24）。成本會隨輸出時長增加。

## 輸入

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `影像` | 用來替換影片中主要人物的角色。單張影像。 | IMAGE | 是 | 不適用 |
| `影片` | 動作來源。只會替換主要（前方、中央）人物；其他人保持不變。0.5 至 60 秒，最大 100 MB。 | VIDEO | 是 | 0.5 至 60 秒 |
| `模型` | V4 會保留角色的比例與細節；V3 會將角色修飾得更接近人類比例（預設：`"V4"`）。 | COMBO | 是 | `"V3"`<br>`"V4"` |
| `種子` | `seed` 控制節點是否應重新執行；無論種子值為何，結果都是不確定的（預設：42）。 | INT | 是 | 0 至 2147483647 |

**注意：** `image` 輸入必須剛好包含一張影像；批次會被拒絕。影片在上傳前會轉換為 MP4（H.264），奇數尺寸會裁切為偶數，超過 100 MB 的影片會被拒絕。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `影像` | 25 fps 的影格。請將 Save WEBM 的 fps 設為 25；其預設為 24。 | IMAGE |
| `遮罩` | 背景處為 1。使用 Join Image with Alpha 和 Save WEBM（僅限 vp9 編解碼器）製作透明影片；在 Image Composite Masked 之前加入 Invert Mask。 | MASK |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ViggleVideoRemixTransparentNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `cb2985704f258f2f755abc152d230da166720a155ea2d8e85704b5da55190b05`
