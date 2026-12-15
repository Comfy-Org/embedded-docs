# ByteDance Seed TTS 3.0

ByteDance Seed TTS 3.0 節點透過 ByteDance Seed TTS 3.0 服務將文字轉換為語音。它提供 538 種語音，可朗讀 119 種語言和方言，並回傳生成的語音以及 SRT 字幕。以方括號撰寫的方向標籤（例如 [laughs] 或 [whispering]）會改變其後文字的朗讀方式。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `文字` | 要朗讀的文字，最多 10,000 個字元。方括號中的方向標籤，例如 `[excited]`、`[whispering]`、`[laughs]` 或 `[sighs]`，會從其出現位置起改變朗讀方式，且永遠不會被朗讀出來。（預設："[happy] Welcome to ComfyUI! [laughs] Let's make something amazing together today."） | STRING | 是 | 最多 10,000 個字元 |
| `聲音` | 朗讀文字的語音。每種語音都能朗讀每種語言。（預設："Ryan (Male, English, American)"） | COMBO | 是 | 538 種內建語音 |
| `語言` | 設定語音的口音或方言；不會翻譯文字。"auto" 會從文字偵測語言。（預設："auto"） | COMBO | 是 | "auto"<br>119 種語言和方言 |
| `速度` | 說話速率倍率。（預設：1.0） | FLOAT | 是 | 0.5 至 2.0（步進值：0.05） |
| `音量` | 輸出音量倍率。（預設：1.0） | FLOAT | 是 | 0.5 至 2.0（步進值：0.05） |
| `音調` | 以半音為單位的音高位移。（預設：0） | INT | 是 | -12 至 12 |
| `Markdown 篩選` | 移除 Markdown 語法（例如 # 和 **），使其不會被朗讀出來。（預設：true） | BOOLEAN | 是 | True<br>False |
| `種子` | `seed` 控制節點是否應重新執行；無論種子值為何，結果都不具決定性。（預設：42） | INT | 是 | 0 至 2147483647 |

**注意：** 文字必須包含標籤以外的可朗讀內容。僅由標籤組成的文字會發生錯誤；超過 10,000 個字元的文字會在送出請求前被拒絕。語音會以 24 kHz MP3 音訊回傳。字幕使用 SRT，每句一個提示；對於服務不提供字幕的語言，字幕會是空字串；若回傳的時間軸在音訊結束前超過五秒就結束，字幕會被整段捨棄，間隔較短時則只回傳涵蓋已計時部分的 SRT。若服務在文字結束前停止，節點會引發錯誤，要求您將文字拆分成較短的部分。顯示的價格取決於 `text` 中的字元數。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `audio` | 生成的語音。 | AUDIO |
| `subtitles` | SRT 字幕，每句一個提示；若無可用字幕則為空字串。 | STRING |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedTTS3/zh-TW.md)

---
**Source fingerprint (SHA-256):** `3b06d701ffcf0f93ef329773c57713a7e5827e687fa88861549314e492db8ecf`
