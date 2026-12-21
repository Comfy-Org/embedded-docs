# ByteDance Seedance 2.0 文字轉影片

此節點使用 ByteDance 的 Seedance 2.6、2.5 或 2.0 模型，從文字提示生成影片。它會將提示傳送給所選模型，等待影片處理完成，並回傳產生的影片檔案。選用 `Seedance 2.5 Draft` 模型會改為渲染快速的 480p 預覽；將產生的 `draft_task_id` 連接到 ByteDance Seedance 2.5 Draft to Final Video 節點，即可渲染 1080p 或 4k 的最終成品。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `模型` | 用於影片生成的 Seedance 模型。Seedance 2.6 是最新模型，支援 720p 至 4k 影片、最長 30 秒，輸出格式為 mp4；Seedance 2.5 支援 480p 至 4k 影片、最長 30 秒，輸出格式為 mp4；Seedance 2.5 Draft 會渲染快速的 480p 預覽，其 `draft_task_id` 輸出可在 ByteDance Seedance 2.5 Draft to Final Video 節點中渲染 1080p 或 4k 的最終成品；Seedance 2.5 Flash 用於 480p 與 720p 影片、最長 30 秒；Seedance 2.0 用於最高品質與 4k；Seedance 2.0 Fast 用於速度最佳化；Seedance 2.0 Mini 用於最快、成本最低的生成。選用模型後會顯示提示、解析度、長寬比、時長與音訊生成的額外輸入。 | DYNAMIC_COMBO | 是 | `"Seedance 2.6"`<br>`"Seedance 2.5"`<br>`"Seedance 2.5 Draft"`<br>`"Seedance 2.5 Flash"`<br>`"Seedance 2.0"`<br>`"Seedance 2.0 Fast"`<br>`"Seedance 2.0 Mini"` |
| `種子` | 控制節點是否應重新執行；無論 seed 為何，結果都是非確定性的。（預設：0） | INT | 否 | 0 至 2147483647 |
| `浮水印` | 是否為影片加上浮水印。（預設：False）此為進階設定。 | BOOLEAN | 否 | True / False |

### Seedance 2.6 輸入

當選用 `Seedance 2.6` 時會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `prompt` | 用於影片生成的文字提示。將對白台詞放在雙引號中，可引導生成的對話。 | STRING | 是 | — |
| `resolution` | 輸出影片的解析度。使用完全符合的小寫值 `"4k"` 以 4k 渲染。（預設：`"720p"`） | COMBO | 是 | `"720p"`<br>`"1080p"`<br>`"4k"` |
| `ratio` | 輸出影片的長寬比。（預設：`"16:9"`） | COMBO | 是 | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | 輸出影片的時長，以秒為單位。（預設：5） | INT | 是 | 4 至 30 |
| `generate_audio` | 啟用輸出影片的音訊生成。（預設：True） | BOOLEAN | 是 | True / False |
| `output_format` | 輸出影片的容器格式。（預設：`"mp4"`） | COMBO | 是 | `"mp4"` |

### Seedance 2.5 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `prompt` | 用於影片生成的文字提示。將對白台詞放在雙引號中，可引導生成的對話。 | STRING | 是 | — |
| `resolution` | 輸出影片的解析度。使用完全符合的小寫值 `"4k"` 以 4k 渲染。Seedance 2.5 Draft 模型僅渲染 480p；若要取得 4k，請使用 ByteDance Seedance 2.5 Draft to Final Video 節點渲染草稿的最終成品，並將該節點的 `resolution` 設為 `"4k"`（其預設值為 `"1080p"`）。如果您重新執行 Draft，請先將其 seed 控制設為固定（或將您檢視過的草稿的 `draft_task_id` 貼到該節點中）；否則重新執行會產生新草稿，最終成品將與您檢視的草稿不符。（預設：`"720p"`） | COMBO | 是 | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"4k"` |
| `ratio` | 輸出影片的長寬比。（預設：`"16:9"`） | COMBO | 是 | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | 輸出影片的時長，以秒為單位。（預設：5） | INT | 是 | 4 至 30 |
| `generate_audio` | 啟用輸出影片的音訊生成。（預設：True） | BOOLEAN | 是 | True / False |
| `output_format` | 輸出影片的容器格式。（預設：`"mp4"`） | COMBO | 是 | `"mp4"` |

### Seedance 2.5 Draft 輸入

當選用 `Seedance 2.5 Draft` 時會顯示這些輸入。參數集與上方的 Seedance 2.5 相同，差別在於 `resolution` 僅提供 `"480p"`（預設 `"480p"`）。

### Seedance 2.5 Flash 輸入

當選用 `Seedance 2.5 Flash` 時會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `prompt` | 用於影片生成的文字提示。將對白台詞放在雙引號中，可引導生成的對話。 | STRING | 是 | — |
| `resolution` | 輸出影片的解析度。（預設：`"720p"`） | COMBO | 是 | `"480p"`<br>`"720p"` |
| `ratio` | 輸出影片的長寬比。（預設：`"16:9"`） | COMBO | 是 | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | 輸出影片的時長，以秒為單位。（預設：5） | INT | 是 | 4 至 30 |
| `generate_audio` | 啟用輸出影片的音訊生成。（預設：True） | BOOLEAN | 是 | True / False |
| `output_format` | 輸出影片的容器格式。（預設：`"mp4"`） | COMBO | 是 | `"mp4"` |

### Seedance 2.0 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `prompt` | 用於影片生成的文字提示。 | STRING | 是 | — |
| `resolution` | 輸出影片的解析度。 | COMBO | 是 | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"4k"` |
| `ratio` | 輸出影片的長寬比。（預設：`"16:9"`） | COMBO | 是 | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | 輸出影片的時長，以秒為單位。（預設：7） | INT | 是 | 4 至 15 |
| `generate_audio` | 啟用輸出影片的音訊生成。（預設：True） | BOOLEAN | 是 | True / False |

### Seedance 2.0 Fast 與 Seedance 2.0 Mini 輸入

由 Seedance 2.0 Fast 與 Seedance 2.0 Mini 共用；兩個模型提供相同的參數。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `prompt` | 用於影片生成的文字提示。 | STRING | 是 | — |
| `resolution` | 輸出影片的解析度。 | COMBO | 是 | `"480p"`<br>`"720p"` |
| `ratio` | 輸出影片的長寬比。（預設：`"16:9"`） | COMBO | 是 | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | 輸出影片的時長，以秒為單位。（預設：7） | INT | 是 | 4 至 15 |
| `generate_audio` | 啟用輸出影片的音訊生成。（預設：True） | BOOLEAN | 是 | True / False |

**注意：** `model` 選擇器是動態的；每個模型區段下顯示的輸入會在選用該模型時出現。移除空白字元後，提示長度必須至少為 1 個字元。解析度與時長限制取決於所選模型：Seedance 2.5 支援 480p/720p/1080p/4k 與 4 至 30 秒，Seedance 2.0 支援 480p/720p/1080p/4k 與 4 至 15 秒，而 Seedance 2.0 Fast 與 Seedance 2.0 Mini 僅支援 480p/720p 與 4 至 15 秒；Seedance 2.5 Draft 僅支援 480p 與 4 至 30 秒。Seedance 2.5 Flash 支援 480p/720p 與 4 至 30 秒。Seedance 2.6 支援 720p/1080p/4k 與 4 至 30 秒。每次執行都會將其任務 ID 回傳為 `draft_task_id`，但只有 `Seedance 2.5 Draft` 執行的 ID 可由 ByteDance Seedance 2.5 Draft to Final Video 節點渲染，因此使用其他模型時，該輸出必須保持未連接，否則執行會失敗。`seed` 值僅控制節點是否重新執行；它不會讓結果變成確定性的。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `video` | 產生的影片檔案。 | VIDEO |
| `draft_task_id` | 執行時回傳的任務 ID。只有 `Seedance 2.5 Draft` 執行會產生可供 ByteDance Seedance 2.5 Draft to Final Video 節點渲染的草稿；使用其他模型時，該輸出必須保持未連接，否則執行會失敗。 | STRING |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDance2TextToVideoNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `9087d700dbff89899e6cbf1eb3905d9687ec415636da8d11b1f4a2051be7e44b`
