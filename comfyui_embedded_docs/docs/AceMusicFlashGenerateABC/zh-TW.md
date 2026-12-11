# ACE Music Flash Generate ABC

從提示說明與歌詞建立 ABC 記譜法的歌曲樂譜，並附上一份描述編曲的 YAML 計畫。樂譜與計畫都會以可編輯文字回傳，因此您可以在實際渲染前先閱讀、修正或改寫它們，而且兩者都能連接到 ACE Music Flash Generate Music 節點。ACE Music v1 Flash 語言模型會撰寫這兩者，除非您自行提供計畫，此時只會生成樂譜。

## 輸入

選擇 `plan_mode` 可決定計畫是由此處的模型撰寫，或取自您提供的文字。

### 通用輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `plan_mode` | YAML 計畫的產生方式：`generate` 要求語言模型撰寫計畫，`use supplied plan` 則改用您撰寫或連接的計畫。 | DYNAMIC_COMBO | 否 | `"generate"`<br>`"use supplied plan"` |
| `clip` | 用於將提示說明與歌詞分詞，並解碼所生成樂譜與計畫的 ACE Music Flash CLIP 模型。 | CLIP | 是 | N/A |
| `caption` | 要撰寫的音樂描述，例如曲風、情緒、樂器與節奏。支援多行輸入與動態提示。 | STRING | 是 | 任意文字 |
| `lyrics` | 要譜成音樂的歌詞。支援多行輸入與動態提示。 | STRING | 是 | 任意文字 |
| `duration` | 歌曲長度，以秒為單位（預設：30）。 | FLOAT | 是 | 0.08 至 600（步進值：0.04） |
| `seed` | 控制生成的隨機種子（預設：0）。 | INT | 是 | 0 至 18446744073709551615 |
| `max_abc_tokens` | 生成的 ABC 樂譜中最大權杖數量（預設：8192）。進階設定。 | INT | 是 | 1 至 8192 |
| `abc_temperature` | 樂譜階段的取樣溫度。數值越低，樂譜越可預測（預設：0.7）。選用進階設定。 | FLOAT | 否 | 0.05 至 2.0（步進值：0.05） |
| `abc_top_k` | 樂譜階段保留的最高機率權杖數量（預設：30）。選用進階設定。 | INT | 否 | 1 至 1000 |
| `abc_top_p` | 樂譜階段的核取樣機率（預設：0.9）。選用進階設定。 | FLOAT | 否 | 0.01 至 1.0（步進值：0.01） |
| `abc_repetition_penalty` | 樂譜階段套用的重複懲罰（預設：1.005）。選用進階設定。 | FLOAT | 否 | 1.0 至 2.0（步進值：0.005） |
| `abc_penalty_window` | 樂譜階段檢查重複的最近權杖數量（預設：100）。設為 0 即停用懲罰。選用進階設定。 | INT | 否 | 0 至 100 |
| `loop_depth` | 每個生成權杖通過語言模型共享層的次數（預設：2）。選用進階設定。 | INT | 否 | 1 至 20 |

### 生成計畫輸入

當 `plan_mode` 設為 `generate` 時，會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `plan_temperature` | 計畫階段的取樣溫度（預設：1.0）。 | FLOAT | 否 | 0.05 至 2.0（步進值：0.05） |
| `plan_top_k` | 計畫階段保留的最高機率權杖數量（預設：30）。 | INT | 否 | 1 至 1000 |
| `plan_top_p` | 計畫階段的核取樣機率（預設：0.9）。 | FLOAT | 否 | 0.01 至 1.0（步進值：0.01） |
| `plan_repetition_penalty` | 計畫階段套用的重複懲罰（預設：1.0）。 | FLOAT | 否 | 1.0 至 2.0（步進值：0.005） |
| `plan_penalty_window` | 計畫階段檢查重複的最近權杖數量（預設：0）。設為 0 即停用懲罰。 | INT | 否 | 0 至 100 |

### 使用提供的計畫輸入

當 `plan_mode` 設為 `use supplied plan` 時，會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `plan` | 要使用的 YAML 計畫。請以區塊式 YAML 撰寫，因為一旦加入 `duration:` 行，單行的流程式映射就會失效；或者連接另一個 ACE Music Flash Generate ABC 節點的 `plan` 輸出，因為連接此節點自身的輸出會造成相依循環。留空則由模型改為撰寫計畫。`duration` 輸入會取代計畫中的任何 `duration:` 行（預設：空）。 | STRING | 否 | 多行文字 |

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `abc` | 以 ABC 記譜法生成的樂譜。可加以編輯，或連接到 ACE Music Flash Generate Music 的 `abc` 輸入。 | STRING |
| `plan` | 用於該歌曲的計畫，其 `duration:` 行會設為此節點的 `duration`。在 `generate` 模式下，或提供的計畫為空時，由語言模型撰寫；否則即為您提供的計畫。 | STRING |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/AceMusicFlashGenerateABC/zh-TW.md)

---
**Source fingerprint (SHA-256):** `e52c05757240d38b2947657c345bb151a6a2b29c421aca04d5150792c7ad64ea`
