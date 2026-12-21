# ByteDance Seedance 2.5 參考轉影片

ByteDance Seedance 2.5 Reference to Video 節點使用 ByteDance Seedance 系列模型（Seedance 2.6、2.5、2.5 Draft、2.0、2.0 Fast 與 2.0 Mini），在有文字提示詞以及選用參考影像、視訊、音訊或先前已上傳的媒體庫資產作為引導的情況下，生成、編輯或延伸影片。此節點會上傳參考內容、提交生成任務、等待任務完成，並傳回完成的影片檔案。選用 `Seedance 2.5 Draft` 時會改為快速算繪 480p 預覽；請將產生的 `draft_task_id` 連接到 ByteDance Seedance 2.5 Draft to Final Video 節點，以算繪 1080p 或 4k 的最終版本。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `模型` | 模型選擇器。Seedance 2.6 為最新模型，支援 720p 至 4k、最長 30 秒的影片；Seedance 2.5 支援 480p 至 4k、最長 30 秒的影片；Seedance 2.5 Draft 會快速產生 480p 預覽，其 `draft_task_id` 輸出可在 ByteDance Seedance 2.5 Draft to Final Video 節點中算繪為 1080p 或 4k 的最終版本；Seedance 2.5 Flash 支援 480p 與 720p、最長 30 秒的影片；Seedance 2.0 可提供最高畫質與 4k；Fast 針對速度進行最佳化；Mini 則提供最快、成本最低的生成方式。選擇不同模型會改變下方顯示的輸入小工具。 | DYNAMIC_COMBO | 是 | "Seedance 2.6"<br>"Seedance 2.5"<br>"Seedance 2.5 Draft"<br>"Seedance 2.5 Flash"<br>"Seedance 2.0"<br>"Seedance 2.0 Fast"<br>"Seedance 2.0 Mini" |
| `種子` | 種子控制節點是否應重新執行；無論種子為何，結果都是不具確定性的。預設：0。 | INT | 是 | 0 至 2147483647 |
| `浮水印` | 是否在影片中加入浮水印。預設：False。進階設定。 | BOOLEAN | 是 | true<br>false |

### Seedance 2.6 輸入

當 `model` 設定為 "Seedance 2.6" 時會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `prompt` | 用於生成影片的文字提示詞。將要說出的台詞放在雙引號中，即可引導生成的對白。預設：空字串。 | STRING | 是 | 多行文字 |
| `resolution` | 輸出影片的解析度。預設：720p。請使用完全符合的小寫值 `"4k"` 以算繪 4k。 | COMBO | 是 | "720p"<br>"1080p"<br>"4k" |
| `ratio` | 輸出影片的長寬比。預設：16:9。 | COMBO | 是 | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | 輸出影片的長度，單位為秒（4-30）。預設：5。 | INT | 是 | 4 至 30 |
| `generate_audio` | 為輸出影片啟用音訊生成。預設：True。 | BOOLEAN | 是 | true<br>false |
| `task_type` | 如何處理參考媒體。除了 auto 之外，每個值都會在提交任務時進行驗證，因此設定不符的情況會在生成開始前就失敗。<br>auto：模型會根據提示詞與輸入推斷任務，與其判讀衝突的設定只會在生成開始後才失敗。<br>reference：依照參考影像、視訊與音訊生成新影片。<br>edit：修改已連接的參考視訊（新增、移除、替換）；輸出會保留來源片段本身的長度與長寬比，`duration` 與 `ratio` 小工具會被忽略。<br>extend：將已連接的參考視訊向前或向後延伸；提示詞應寫明「extend forward」、「extend backward」或「continue」，長寬比會跟隨來源片段，而輸出只包含你所設定長度的新生成片段，不包含來源片段。預設：auto。 | COMBO | 是 | "auto"<br>"reference"<br>"edit"<br>"extend" |
| `output_format` | 輸出影片的容器格式。預設：mp4。 | COMBO | 是 | "mp4" |

### Seedance 2.5 輸入

當 `model` 設定為 "Seedance 2.5" 時會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `prompt` | 用於生成影片的文字提示詞。將要說出的台詞放在雙引號中，即可引導生成的對白。預設：空字串。 | STRING | 是 | 多行文字 |
| `resolution` | 輸出影片的解析度。預設：720p。請使用完全符合的小寫值 `"4k"` 以算繪 4k。Seedance 2.5 Draft 模型僅能算繪 480p；若要取得 4k，請使用 ByteDance Seedance 2.5 Draft to Final Video 節點算繪草稿的最終版本，並將該節點的 `resolution` 設為 `"4k"`（其預設值為 `"1080p"`）。若你重新執行 Draft，請先將其種子控制設為固定（或將你檢視過的草稿 `draft_task_id` 貼到該節點中）；否則重新執行會產生新的草稿，最終版本將與你檢視過的版本不符。 | COMBO | 是 | "480p"<br>"720p"<br>"1080p"<br>"4k" |
| `ratio` | 輸出影片的長寬比。預設：16:9。 | COMBO | 是 | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | 輸出影片的長度，單位為秒（4-30）。預設：5。 | INT | 是 | 4 至 30 |
| `generate_audio` | 為輸出影片啟用音訊生成。預設：True。 | BOOLEAN | 是 | true<br>false |
| `task_type` | 如何處理參考媒體。除了 auto 之外，每個值都會在提交任務時進行驗證，因此設定不符的情況會在生成開始前就失敗。<br>auto：模型會根據提示詞與輸入推斷任務，與其判讀衝突的設定只會在生成開始後才失敗。<br>reference：依照參考影像、視訊與音訊生成新影片。<br>edit：修改已連接的參考視訊（新增、移除、替換）；輸出會保留來源片段本身的長度與長寬比，`duration` 與 `ratio` 小工具會被忽略。<br>extend：將已連接的參考視訊向前或向後延伸；提示詞應寫明「extend forward」、「extend backward」或「continue」，長寬比會跟隨來源片段，而輸出只包含你所設定長度的新生成片段，不包含來源片段。預設：auto。 | COMBO | 是 | "auto"<br>"reference"<br>"edit"<br>"extend" |
| `output_format` | 輸出影片的容器格式。預設：mp4。 | COMBO | 是 | "mp4" |

### Seedance 2.5 Draft 輸入

當 `model` 設定為 "Seedance 2.5 Draft" 時會顯示這些輸入。其參數組合與上述 Seedance 2.5 相同，差別在於 `resolution` 僅提供 `"480p"`（預設為 `"480p"`）。

### Seedance 2.5 Flash 輸入

當 `model` 設定為 "Seedance 2.5 Flash" 時會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `prompt` | 用於生成影片的文字提示詞。將要說出的台詞放在雙引號中，即可引導生成的對白。預設：空字串。 | STRING | 是 | 多行文字 |
| `resolution` | 輸出影片的解析度。（預設：`"720p"`） | COMBO | 是 | "480p"<br>"720p" |
| `ratio` | 輸出影片的長寬比。預設：16:9。 | COMBO | 是 | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | 輸出影片的長度，單位為秒（4-30）。預設：5。 | INT | 是 | 4 至 30 |
| `generate_audio` | 為輸出影片啟用音訊生成。預設：True。 | BOOLEAN | 是 | true<br>false |
| `task_type` | 如何處理參考媒體。除了 auto 之外，每個值都會在提交任務時進行驗證，因此設定不符的情況會在生成開始前就失敗。<br>auto：模型會根據提示詞與輸入推斷任務，與其判讀衝突的設定只會在生成開始後才失敗。<br>reference：依照參考影像、視訊與音訊生成新影片。<br>edit：修改已連接的參考視訊（新增、移除、替換）；輸出會保留來源片段本身的長度與長寬比，`duration` 與 `ratio` 小工具會被忽略。<br>extend：將已連接的參考視訊向前或向後延伸；提示詞應寫明「extend forward」、「extend backward」或「continue」，長寬比會跟隨來源片段，而輸出只包含你所設定長度的新生成片段，不包含來源片段。預設：auto。 | COMBO | 是 | "auto"<br>"reference"<br>"edit"<br>"extend" |
| `output_format` | 輸出影片的容器格式。預設：mp4。 | COMBO | 是 | "mp4" |

### Seedance 2.0 輸入

當 `model` 設定為 "Seedance 2.0" 時會顯示這些輸入。

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `prompt` | 用於生成影片的文字提示詞。預設：空字串。 | STRING | 是 | 多行文字 |
| `resolution` | 輸出影片的解析度。 | COMBO | 是 | "480p"<br>"720p"<br>"1080p"<br>"4k" |
| `ratio` | 輸出影片的長寬比。預設：adaptive。 | COMBO | 是 | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | 輸出影片的長度，單位為秒（4-15）。預設：7。 | INT | 是 | 4 至 15 |
| `generate_audio` | 為輸出影片啟用音訊生成。預設：True。 | BOOLEAN | 是 | true<br>false |

### Seedance 2.0 Fast 與 Seedance 2.0 Mini 輸入

當 `model` 設定為 "Seedance 2.0 Fast" 或 "Seedance 2.0 Mini" 時會顯示這些輸入。兩個模型共用相同的輸入組合。

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `prompt` | 用於生成影片的文字提示詞。預設：空字串。 | STRING | 是 | 多行文字 |
| `resolution` | 輸出影片的解析度。 | COMBO | 是 | "480p"<br>"720p" |
| `ratio` | 輸出影片的長寬比。預設：adaptive。 | COMBO | 是 | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | 輸出影片的長度，單位為秒（4-15）。預設：7。 | INT | 是 | 4 至 15 |
| `generate_audio` | 為輸出影片啟用音訊生成。預設：True。 | BOOLEAN | 是 | true<br>false |

### 參考輸入

這些可擴增的參考插槽適用於所有模型。各模型的最大插槽數量不同：Seedance 2.6 與 Seedance 2.5 最多支援 30 張影像、10 段視訊、10 段音訊與 30 個資產；Seedance 2.5 Flash 最多支援 10 張影像、5 段視訊、5 段音訊與 10 個資產；Seedance 2.0、2.0 Fast 與 2.0 Mini 最多支援 9 張影像、3 段視訊、3 段音訊與 9 個資產。Seedance 2.5 Draft 與 Seedance 2.5 的上限相同。

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `reference_images` | 可擴增插槽：連接 1..N 張參考影像以引導輸出。數量上限依模型而定（請參見各模型章節）。影像會驗證長寬比（0.4 至 2.5），並自動縮小至最長邊 6000 像素。 | IMAGE | 否 | 1..9 個插槽（Seedance 2.0 系列）<br>1..30 個插槽（Seedance 2.6 / 2.5 / 2.5 Draft）<br>1..10 個插槽（Seedance 2.5 Flash） |
| `reference_videos` | 可擴增插槽：連接 1..N 段參考視訊。數量上限依模型而定（請參見各模型章節）。每段視訊長度至少須為 1.8 秒，且必須符合所選模型與解析度的像素限制。 | VIDEO | 否 | 1..3 個插槽（Seedance 2.0 系列）<br>1..10 個插槽（Seedance 2.6 / 2.5 / 2.5 Draft）<br>1..5 個插槽（Seedance 2.5 Flash） |
| `reference_audios` | 可擴增插槽：連接 1..N 段參考音軌。數量上限依模型而定（請參見各模型章節）。每段音訊長度至少須為 1.8 秒。 | AUDIO | 否 | 1..3 個插槽（Seedance 2.0 系列）<br>1..10 個插槽（Seedance 2.6 / 2.5 / 2.5 Draft）<br>1..5 個插槽（Seedance 2.5 Flash） |
| `reference_assets` | 可擴增插槽：連接 1..N 個已上傳至 Seedance 虛擬媒體庫之媒體的資產 ID 字串。每個資產的狀態必須為 Active。你可以在提示詞中使用如 `asset1` 或 `asset 1` 的標記來參照資產；節點會將其替換為該資產的位置標籤（例如「Image 2」或「Video 1」）。 | STRING | 否 | 1..9 個插槽（Seedance 2.0 系列）<br>1..30 個插槽（Seedance 2.6 / 2.5 / 2.5 Draft）<br>1..10 個插槽（Seedance 2.5 Flash） |
| `auto_downscale` | 自動縮小超出所選解析度之模型像素預算的參考視訊。長寬比會保留；已在限制內的視訊不受影響。預設：True。 | BOOLEAN | 否 | true<br>false |
| `auto_upscale` | 自動放大低於所選解析度之模型最低像素數的參考視訊。長寬比會保留；已符合最低要求的視訊不受影響。注意：放大低解析度來源並不會增加真實細節，且可能產生畫質較低的生成結果。預設：False。進階設定。 | BOOLEAN | 否 | true<br>false |

**注意：** 執行此節點時至少需要一個參考影像、視訊或資產（Seedance 2.6、Seedance 2.5 與 Seedance 2.5 Flash 也接受僅有音訊的參考）。參考視訊與音訊各自長度至少須為 1.8 秒，且所有參考視訊的總時長（以及另外計算的所有參考音訊總時長）不得超過所選模型的最大總秒數。參考影像的長寬比必須介於約 2:5 至 5:2（0.4 至 2.5）之間、至少為 300x300 像素，並會自動縮小至最長邊 6000 像素。`task_type` 的 "edit" 與 "extend" 選項僅支援 Seedance 2.6、Seedance 2.5 與 Seedance 2.5 Flash，且兩者都需要至少一段參考視訊；使用 "edit" 時，輸出會保留來源片段本身的長度與長寬比，並忽略 `duration` 與 `ratio` 小工具；使用 "extend" 時，輸出只包含你所設定長度的新生成片段。參照的資產必須為 Active 狀態，否則任務會失敗。每次執行都會以 `draft_task_id` 傳回其任務 ID，但只有 `Seedance 2.5 Draft` 執行的 ID 能由 ByteDance Seedance 2.5 Draft to Final Video 節點算繪，因此使用其他模型時此輸出必須保持未連接，否則執行會失敗。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `video` | 生成的影片，會在生成任務完成後從供應商下載。啟用音訊生成時會包含音訊。 | VIDEO |
| `draft_task_id` | 該次執行傳回的任務 ID。只有 `Seedance 2.5 Draft` 執行會產生可供 ByteDance Seedance 2.5 Draft to Final Video 節點算繪的草稿；使用其他模型時此輸出必須保持未連接，否則執行會失敗。 | STRING |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDance2ReferenceNodeV2/zh-TW.md)

---
**Source fingerprint (SHA-256):** `0812d9bb723c984c3f81b2717023f94b7f8a9b79cf0ae5380903e4b3467416f4`
