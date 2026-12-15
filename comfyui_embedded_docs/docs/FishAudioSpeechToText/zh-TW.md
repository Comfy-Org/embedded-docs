# Fish Audio 語音轉文字

此節點使用 Fish Audio 的語音轉文字服務將音訊轉錄為文字。它會自動偵測音訊的語言，並可選擇以 JSON 形式回傳詞級時間戳記的片段。

## 輸入

| 參數 | 說明 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `audio` | 要轉錄的音訊。 | AUDIO | 是 | — |
| `language` | ISO 639-1 語言提示（例如 'en'、'zh'）。無論是否提供，語言都會自動偵測。預設值：""（空字串）。 | STRING | 否 | 任意 ISO 639-1 語言代碼，例如 `en`、`zh`；空字串表示自動偵測 |
| `precise_timestamps` | 回傳詞級時間戳記的片段。預設值：false。 | BOOLEAN | 否 | true 或 false |
| `model` | 用於語音轉文字的模型。（預設值："transcribe-2-pro"） | COMBO | 否 | `"transcribe-2-pro"`<br>`"transcribe-1-pro"` |

注意：`language` 參數僅為提示 — 語言一律會從音訊中自動偵測。當 `precise_timestamps` 為 false（預設值）時，不會回傳詞級時間戳記；當其為 true 時，輸出的片段會包含詞級時間戳記。`model` 控制項預設值為 `"transcribe-2-pro"`；若 API 提示中省略 `model`，則回退為 `"transcribe-1-pro"`。

## 輸出

| 輸出名稱 | 說明 | 資料類型 |
|-------------|-------------|-----------|
| `text` | 轉錄後的文字。 | STRING |
| `language_code` | 為該音訊偵測到的 ISO 639-1 語言代碼。 | STRING |
| `segments_json` | 包含轉錄片段的 JSON 字串。當啟用 `precise_timestamps` 時，會包含詞級時間戳記。 | STRING |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/FishAudioSpeechToText/zh-TW.md)

---
**Source fingerprint (SHA-256):** `669372ff29eff2f1a5237c8d9d77aa68fc46bd8abb81ca74c5d83ae42d6da52d`
