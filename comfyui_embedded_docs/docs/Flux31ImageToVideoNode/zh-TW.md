# Flux 3.1 Image to Video

Flux 3.1 Image to Video 節點使用 FLUX 3.1 讓影像產生動畫：該影像會成為影片片段的開頭影格，而該片段同時包含同步音訊。提示詞會描述場景應如何移動與發聲；節點會在片段完成後回傳成品。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `start_frame` | 影片片段的開頭影格。 | IMAGE | 是 | 不適用 |
| `prompt` | 場景應如何移動與發聲；提示詞會先經過解讀與擴充，再進行生成。（預設：""） | STRING | 是 | 最多 32,768 個字元 |
| `mode` | "quality" 可產生最佳結果，尤其是在搭配參考時；"fast" 會更快回傳，且每秒成本較低。（預設："quality"） | COMBO | 是 | "fast"<br>"quality" |
| `aspect_ratio` | 輸出長寬比。"auto" 會根據提示詞與任何輸入來選擇。（預設："auto"） | COMBO | 是 | "auto"<br>"21:9"<br>"2:1"<br>"16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"9:21" |
| `duration` | 影片片段長度（秒）。（預設："5"） | COMBO | 是 | "5" 至 "20"（整數秒） |
| `resolution` | 輸出解析度。尺寸為 32 的倍數，因此 16:9 的 720p 為 1280x704。（預設："720p"） | COMBO | 是 | "720p"<br>"1080p"<br>"1440p"<br>"2160p" |
| `safety_tolerance` | 審核容許度，0 為最嚴格。（進階參數，預設：4） | INT | 是 | 0 至 4 |
| `seed` | 用於決定節點是否應重新執行的種子；FLUX 會自行選擇種子，因此無論此值為何，實際結果都是非確定性的。（預設：42） | INT | 是 | 0 至 4294967295 |

**注意：** 提示詞必須至少包含一個字元。`start_frame` 影像會在生成開始前上傳至服務。顯示的價格取決於 `mode`、`resolution` 和 `duration`。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `video` | 生成且帶有同步音訊的影片片段。 | VIDEO |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Flux31ImageToVideoNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `11de63f397eaa6b02e6a4afe443ccb04b29463be1c5bd33180ae6f54019573ab`
