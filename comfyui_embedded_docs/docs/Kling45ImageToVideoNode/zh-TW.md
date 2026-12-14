# Kling 4.5 Image to Video

產生一段包含音訊的影片，影片會以第一影格開始、以最後影格結束，或兩者皆符合，長度為 3 至 45 秒，使用 Kling 4.5 模型。影片會採用第一影格的長寬比；若只有最後影格，則採用最後影格的長寬比。在 480p 下結果為草稿：將節點的 `draft_id` 輸出連接到 Kling 4.5 Draft to Final，即可將同一段影片渲染為 1080p。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `model` | 模型選擇器。`"kling-4.5-preview"` 可渲染 480p 草稿或 1080p 成品，長度為 3 至 45 秒。選擇模型後，下方會顯示其對應的輸入。 | DYNAMIC_COMBO | 是 | `"kling-4.5-preview"` |

### kling-4.5-preview 輸入

當 `model` 設為 `"kling-4.5-preview"` 時會顯示這些輸入。至少必須連接其中一個影格輸入。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `first_frame` | 選填，影片開始的影格。 | IMAGE | 否 | - |
| `last_frame` | 選填，影片結束的影格。 | IMAGE | 否 | - |
| `prompt` | 選填，動作的描述。僅連接 `last_frame` 時為必填。請依序以 `@Image1` 和 `@Image2` 參照已連接的影格；單獨連接的 `last_frame` 即為 `@Image1`。預設：空字串。 | STRING | 是 | 多行文字 |
| `resolution` | 輸出影片的解析度。480p 的結果為草稿：Kling 4.5 Draft to Final 會將其轉換為相同影片的 1080p 版本。預設：`"480p"`。 | COMBO | 是 | `"480p"`<br>`"1080p"` |
| `duration` | 產生影片的長度，以秒為單位。預設：5。 | INT | 是 | 3 至 45 |
| `seed` | 種子用於控制節點是否重新執行；無論種子為何，結果皆為非確定性。預設：42。 | INT | 是 | 0 至 2147483647 |

**限制與行為：**

* 連接 `first_frame`、`last_frame` 或兩者；至少需要一個影格。
* 僅連接 `last_frame` 時，必須提供提示詞。
* 每個影格必須至少為 300x300 像素，長寬比介於 2:5 與 5:2 之間。
* 若提示詞提及 `@ImageN`，但連接的影格數少於 N，則會引發錯誤。
* 只有 480p 的結果是草稿。當 `resolution` 設為 `"1080p"` 時，請斷開 `draft_id` 輸出；若 `draft_id` 仍保持連接則會引發錯誤。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `video` | 產生的影片，會在任務完成後從供應商下載。 | VIDEO |
| `draft_id` | 480p 結果的 Kling ID。將其連接到 Kling 4.5 Draft to Final 即可渲染 1080p 成品。 | STRING |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45ImageToVideoNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `dfa325f64d7385864852f2d9d415befb884c3cd70d5bc069ce089ce4bdd43f58`
