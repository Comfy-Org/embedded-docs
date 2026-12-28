# Anthropic Claude

從 Anthropic 的 Claude 模型產生文字回覆。提供文字提示詞，並可選擇性加入一或多張影像作為多模態上下文，節點會回傳模型產生的文字回覆。

## 輸入

輸入分為通用設定、選取模型後才顯示的模型專屬設定，以及選用的參考影像。

### 通用輸入

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `model` | 用於產生回覆的 Claude 模型。選取模型後，下方會顯示該模型專屬的設定。 | DYNAMIC_COMBO | 是 | `"Opus 5.6"`<br>`"Opus 5.5"`<br>`"Opus 5"`<br>`"Opus 4.8"`<br>`"Fable 5.2"`<br>`"Fable 5.1"`<br>`"Fable 5"`<br>`"Sonnet 5.6"`<br>`"Sonnet 5.5"`<br>`"Sonnet 5"`<br>`"Opus 4.7"`<br>`"Opus 4.6"`<br>`"Sonnet 4.6"`<br>`"Haiku 4.5"` |
| `prompt` | 輸入給模型的文字。（預設值：空字串） | STRING | 是 | 不適用 |
| `seed` | 種子控制節點是否重新執行；無論種子值為何，結果皆不具確定性。（預設值：0） | INT | 是 | 0 至 2147483647 |
| `system_prompt` | 決定模型行為的基礎指示。（預設值：空字串） | STRING | 否 | 不適用 |

### Opus 5.6、Opus 5.5、Opus 5、Fable 5.2、Fable 5.1、Fable 5 與 Sonnet 5.6 輸入

這七個模型共用相同的設定。它們不提供溫度設定，且推理功能永遠啟用。

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `max_tokens` | 可產生的最大 token 數量（啟用推理時包含推理 token）。（預設值：32768） | INT | 是 | 1024 至 64000（Opus 5.6、Opus 5.5、Sonnet 5.6）<br>8192 至 64000（Fable 5.2）<br>4096 至 64000（Opus 5、Fable 5.1、Fable 5） |
| `reasoning_effort` | 延伸思考強度。此模型的推理功能永遠啟用。（預設值："high"） | COMBO | 是 | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"`<br>`"max"` |

### Opus 4.8、Sonnet 5.5 與 Sonnet 5 輸入

這三個模型共用相同的設定。它們不提供溫度設定。

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `max_tokens` | 可產生的最大 token 數量（啟用推理時包含推理 token）。（預設值：32768） | INT | 是 | 1024 至 64000（Sonnet 5.5）<br>4096 至 64000（Opus 4.8、Sonnet 5） |
| `reasoning_effort` | 延伸思考強度。`"off"` 會停用推理。（預設值："off"） | COMBO | 是 | `"off"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"`<br>`"max"` |

### Opus 4.7、Opus 4.6 與 Sonnet 4.6 輸入

這三個模型共用相同的設定。

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `max_tokens` | 可產生的最大 token 數量（啟用推理時包含推理 token）。（預設值：32768） | INT | 是 | 4096 至 64000 |
| `temperature` | 控制隨機性。0.0 為確定性，1.0 為最隨機。對 Opus 4.7 以及任何已設定 `reasoning_effort` 的模型，此設定會被忽略。（預設值：1.0） | FLOAT | 是 | 0.0 至 1.0（步進值：0.01） |
| `reasoning_effort` | 延伸思考強度。`"off"` 會停用推理。（預設值："off"） | COMBO | 是 | `"off"`<br>`"low"`<br>`"medium"`<br>`"high"` |

`reasoning_effort` 在三個模型上都提供 `"off"`、`"low"`、`"medium"` 與 `"high"`。Opus 4.7、Opus 4.6 與 Sonnet 4.6 另外接受 `"max"`，而 Opus 4.7 也接受 `"xhigh"`。

### Haiku 4.5 輸入

此模型不提供 `reasoning_effort` 設定。

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `max_tokens` | 可產生的最大 token 數量（啟用推理時包含推理 token）。（預設值：32768） | INT | 是 | 4096 至 64000 |
| `temperature` | 控制隨機性。0.0 為確定性，1.0 為最隨機。對 Opus 4.7 以及任何已設定 `reasoning_effort` 的模型，此設定會被忽略。（預設值：1.0） | FLOAT | 是 | 0.0 至 1.0（步進值：0.01） |

### 參考輸入

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `images` | 可選用的影像，作為模型的上下文。最多 20 張影像。可擴充連接埠：連接 1 至 20 個項目（`image_1` ... `image_20`）。 | IMAGE | 否 | 0 至 20 張影像 |

### 參數限制

- **影像上限：** 每筆請求最多可提供 20 張影像。連接超過 20 張影像會引發錯誤。
- **提示詞必填：** 提示詞必須包含至少一個非空白字元。空白的提示詞會引發驗證錯誤。
- **提示詞長度：** 提示詞上限為 500,000 個字元，`system_prompt` 上限為 100,000 個字元；在 Haiku 4.5 上，上限分別為 100,000 與 20,000。
- **溫度處理：** 當思考功能啟用時，Anthropic API 要求不可設定溫度（預設為 1.0）。Opus 5.6、Opus 5.5、Opus 5、Opus 4.8、Fable 5.2、Fable 5.1、Fable 5、Sonnet 5.6、Sonnet 5.5 與 Sonnet 5 不提供溫度設定。Opus 4.7 會忽略 `temperature`，任何將 `reasoning_effort` 設為 `"off"` 以外值的模型也會忽略它。
- **推理／思考行為：** `reasoning_effort` 設定控制是否啟用思考。Opus 5.6、Opus 5.5、Opus 5、Fable 5.2、Fable 5.1、Fable 5 與 Sonnet 5.6 永遠啟用推理。Haiku 4.5 不支援推理。當思考功能啟用時，節點採用自適應思考，因此由 Anthropic 依所請求的強度決定推理預算。在 Sonnet 5.5 上，當 `reasoning_effort` 為 `"off"` 時，請求會改用 `between_tools` 思考而非停用思考，因此回覆中仍不包含推理內容。
- **max_tokens 最小值：** `max_tokens` 在 Opus 5.6、Opus 5.5、Sonnet 5.6 與 Sonnet 5.5 上接受 1024 以上的值，在 Fable 5.2 上為 8192 以上，其餘模型則為 4096 以上。
- **安全拒答：** 若 Claude 因安全理由拒絕回答請求，節點會引發錯誤，要求你改寫提示詞或嘗試其他模型。
- **輸出文字：** 思考與推理區塊不會包含在輸出中；只會回傳產生的文字。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `output` | Claude 模型產生的文字回覆。不包含思考／推理區塊。若未產生任何文字，則回傳 "Empty response from Claude model."。 | STRING |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ClaudeNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `935ff27baacfd0c12f25d6f44d50c106feeb6b2c3c84977d560f645360aea624`
