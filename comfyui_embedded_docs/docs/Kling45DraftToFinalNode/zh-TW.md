# Kling 4.5 Draft to Final

將 Kling 4.5 480p 草稿渲染為相同的 1080p 影片，並保留相同的鏡頭、動態與音訊。請提供 480p Kling 4.5 文字轉影片或圖片轉影片執行作業的 `draft_id` 輸出，或貼上的草稿 ID。每次執行都會依草稿長度以 1080p 費率再次計費。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `model` | 模型選擇器。`"kling-4.5-preview"` 會將草稿定稿為 1080p。選取模型後，下方會顯示其輸入。 | DYNAMIC_COMBO | 是 | `"kling-4.5-preview"` |

### kling-4.5-preview 輸入

當 `model` 設定為 `"kling-4.5-preview"` 時，會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `draft_id` | Kling 4.5 文字轉影片或圖片轉影片在 480p 執行作業的 `draft_id` 輸出，或貼上的草稿 ID。請在產生草稿前，將該文字轉影片或圖片轉影片節點的 `seed` 控制項設為固定；之後變更該控制項不會還原已檢視的 `seed`，因此下一次執行會產生新的草稿，而不是重複使用您已檢視的草稿。只有此帳戶在過去 14 天內產生的草稿才能定稿。預設：空字串。 | STRING | 是 | - |
| `resolution` | 最終渲染影片的解析度。Kling 4.5 Draft to Final 僅渲染 1080p。 | COMBO | 是 | `"1080p"` |

**限制與行為：**

* `draft_id` 必須為非空字串。
* 只有目前帳戶在過去 14 天內產生的草稿才能定稿。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `video` | 產生的影片，會在任務完成後從供應商下載。 | VIDEO |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45DraftToFinalNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `3b717e33919589b86b6da0ce1d31e932a4bca1b87c6b5c161ad786dcbac594e2`
