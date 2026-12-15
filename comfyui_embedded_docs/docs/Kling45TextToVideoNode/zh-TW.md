# Kling 4.5 Text to Video

使用 Kling 4.5 模型，根據文字提示生成含音訊的影片。在 480p 下，結果為草稿：將節點的 `draft_id` 輸出連接到 Kling 4.5 Draft to Final，即可將同一部影片渲染為 1080p。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `model` | 模型選擇器。`"kling-4.5-preview"` 可渲染 480p 草稿或 1080p 最終版本，長度為 3 至 45 秒。選擇模型後，下方會顯示其輸入。 | DYNAMIC_COMBO | 是 | `"kling-4.5-preview"` |

### kling-4.5-preview 輸入

當 `model` 設為 `"kling-4.5-preview"` 時，會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `prompt` | 要生成之影片的文字描述。必須至少包含一個字元。 | STRING | 是 | 多行文字 |
| `resolution` | 輸出影片的解析度。480p 結果為草稿：Kling 4.5 Draft to Final 會將其轉為同一部 1080p 影片。預設：`"480p"`。 | COMBO | 是 | `"480p"`<br>`"1080p"` |
| `aspect_ratio` | 輸出影片的長寬比。預設：`"16:9"`。 | COMBO | 是 | `"16:9"`<br>`"9:16"`<br>`"1:1"`<br>`"21:9"`<br>`"4:3"`<br>`"3:4"` |
| `duration` | 生成影片的長度（秒）。預設：5。 | INT | 是 | 3 至 45 |
| `seed` | 種子控制節點是否應重新執行；無論種子為何，結果皆為非確定性。預設：42。 | INT | 是 | 0 至 2147483647 |

**限制與行為：**

* 僅 480p 結果為草稿。當 `resolution` 設為 `"1080p"` 時，請斷開 `draft_id` 輸出；若 `draft_id` 已連結，將會引發錯誤。
* `draft_id` 輸出會識別該任務，以便日後由 Kling 4.5 Draft to Final 將 480p 結果渲染成 1080p。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `video` | 生成的影片，會在任務完成後從供應商下載。 | VIDEO |
| `draft_id` | 480p 結果的 Kling ID。將其連接到 Kling 4.5 Draft to Final 以渲染 1080p 最終版本。 | STRING |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45TextToVideoNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `564dac82fd84aba9fc4716c8d0eb0e1256e5cd7947e644ee12e18c18731045f6`
