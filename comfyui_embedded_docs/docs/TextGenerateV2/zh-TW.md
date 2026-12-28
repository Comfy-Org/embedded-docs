# 生成文字

Generate Text 節點使用 CLIP 模型從提示詞產生文字。與較舊的單一附件節點不同，它接受可增長的影像、影片和音訊檔案堆疊作為額外上下文，因此您可以在單一節點中饋入一整組參考資料。您可以控制輸出長度、是否使用取樣，以及是否套用模型自有的聊天範本和思考模式。連接的模型狀態可跨多輪攜帶對話。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
| --- | --- | --- | --- | --- |
| `clip` | 用於將提示詞斷詞並產生文字的 CLIP 模型。 | CLIP | 是 | - |
| `提示詞` | 引導產生的提示詞。支援多行文字和動態提示詞（預設：空字串）。 | STRING | 是 | - |
| `圖片` | 可增長的群組，最多 50 張影像，`image1` 至 `image50`，用作模型的視覺上下文。 | AUTOGROW | 否 | 0 至 50 張影像 |
| `影片` | 可增長的群組，最多 100 個影片輸入，`video1` 至 `video100`。每個影片是一批假設為 24 FPS 的影格，並在內部子取樣至模型的影格率。 | AUTOGROW | 否 | 0 至 100 部影片 |
| `音訊` | 可增長的群組，最多 100 個音訊輸入，`audio1` 至 `audio100`，用作模型的音訊上下文。 | AUTOGROW | 否 | 0 至 100 個音訊檔案 |
| `max_length` | 要產生的最大 token 數量（預設：512）。 | INT | 是 | 1 至 32768 |
| `sampling_mode` | `on` 對輸出進行取樣並顯示下方的取樣參數。`off` 以貪婪方式產生，不使用隨機取樣。 | DYNAMIC_COMBO | 是 | `"on"`<br>`"off"` |
| `思考` | 若模型支援，則以思考模式運作（預設：False）。 | BOOLEAN | 否 | True 或 False |
| `use_default_template` | 若模型有內建的系統提示詞或聊天範本，則使用它（預設：True）。進階參數。 | BOOLEAN | 否 | True 或 False |
| `mtp` | 推測解碼。`"auto"` 在可用時使用自適應原生 MTP，否則在存在內建的 DFlash 草稿模型時改用該模型，並根據觀察到的 token 匹配和執行成本調整草稿深度與廣度，`"2"` 至 `"5"` 固定常數草稿深度，而 `tree` 模式同時固定廣度和深度。`"dflash8"` 和 `"dflash16"` 固定內建的 DFlash 驗證寬度，`"dflash auto"` 在兩者之間自適應。`"off"` 使用一般產生方式。原生 MTP 模式在沒有 MTP 權重的檢查點上無效。`"dflash8"`、`"dflash16"` 和 `"dflash auto"` 需要帶有 DFlash 草稿模型（drafter）的檢查點，沒有時會報錯（即使沒有原生 MTP 頭，DFlash 草稿模型也能運作）；`"dflash16"` 還需要支援 16 行驗證的後端。對於相同的種子，取樣輸出與一般產生不同（預設：`"auto"`）。 | COMBO | 否 | `"auto"`<br>`"off"`<br>`"dflash8"`<br>`"dflash16"`<br>`"dflash auto"`<br>`"2"`<br>`"3"`<br>`"4"`<br>`"5"`<br>`"tree2s1"`<br>`"tree2s2"`<br>`"tree3s1"`<br>`"tree4s1m8"` |
| `system_prompt` | 替換模型聊天範本中的系統提示詞。未使用預設範本時忽略。請連接 STRING 輸入而非在節點中輸入（預設：空）。 | STRING | 否 | - |
| `model_state` | 延續此模型狀態所持有的對話，並以此輪延伸。提示詞應為單一文字輪次。 | MODEL_STATE | 否 | - |

### 取樣參數（當 `sampling_mode` 為 `"on"` 時）

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
| --- | --- | --- | --- | --- |
| `temperature` | 控制輸出的隨機性。較低的值使輸出更可預測，較高的值使其更具創造性（預設：0.7）。 | FLOAT | 是 | 0.01 至 2.0 |
| `top_k` | 將取樣池限制為最可能的下一個 token 中的前 K 個。值為 0 時停用篩選（預設：64）。 | INT | 是 | 0 至 1000 |
| `top_p` | 核心取樣：保留累積機率達到此值的最小一組最可能 token（預設：0.95）。 | FLOAT | 是 | 0.0 至 1.0 |
| `min_p` | token 必須達到才能留在池中的最低機率（預設：0.05）。 | FLOAT | 是 | 0.0 至 1.0 |
| `repetition_penalty` | 對已產生的 token 施加懲罰以減少重複。值為 1.0 時不施加懲罰（預設：1.05）。 | FLOAT | 是 | 0.0 至 5.0 |
| `presence_penalty` | 根據新 token 是否已在目前文字中出現來施加懲罰，鼓勵模型轉向新主題（預設：0.0）。 | FLOAT | 是 | 0.0 至 5.0 |
| `seed` | 用於初始化隨機數產生器以獲得可重現結果的數字（預設：0）。 | INT | 是 | 0 至 18446744073709551615 |

**注意：** 連接由先前輪次或 Save Model State 回傳的 `model_state` 以延續對話：該輪次會附加到該狀態並回傳一份副本，因此同一狀態可以重複使用。當狀態已持有對話時，`system_prompt` 不會再次傳送。

**注意：** 上述取樣參數僅在 `sampling_mode` 為 `"on"` 時存在。使用 `"off"` 時，節點在不進行隨機取樣的情況下產生文字，且這些參數會被隱藏。

**注意：** 當模型的輸出以 `<think>` 開啟推理區塊時，節點會將其分割：`generated_text` 攜帶答案，`thinking` 攜帶已移除開啟標籤的推理內容。否則 `generated_text` 攜帶模型產生的所有內容，而 `thinking` 為空。被 `max_length` 截斷的推理內容會留在 `generated_text` 中。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
| --- | --- | --- |
| `生成文字` | 模型產生的文字，任何推理區塊會分離到 `thinking` 輸出中。 | STRING |
| `思考` | 模型產生的推理區塊，已移除開頭的 `<think>` 標籤。當模型未產生推理區塊時為空。 | STRING |
| `model_state` | 由此輪延伸的輸入狀態副本；輸入保持原樣。 | MODEL_STATE |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextGenerateV2/zh-TW.md)

---
**Source fingerprint (SHA-256):** `714f5044d4b47be63287151e9e2fe1f0986d69d1e92aaef0e47333e823aad287`
