# YuE2 編碼 ACE Music Flash 音訊碼

YuE2 Encode ACE Music Flash Audio Codes 節點會使用 YuE2 文字編碼器，對 ACE Music Flash Generate Music 產生的音訊代碼進行編碼。它會將風格、歌詞與這些音訊代碼一併進行標記化，並回傳 YuE2 條件資訊以及持續秒數，後者可連接到 Empty YuE2 Latent Audio。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `clip` | 來自 YuE2 檢查點的 CLIP。 | CLIP | 是 | 不適用 |
| `條件控制` | 來自 ACE Music Flash Generate Music 的條件資訊。 | CONDITIONING | 是 | 不適用 |
| `風格` | 音樂風格的文字描述。支援多行與動態提示。 | STRING | 是 | 多行文字 |
| `歌詞` | 要編碼的歌詞。支援多行與動態提示。 | STRING | 是 | 多行文字 |

**注意：** `conditioning` 輸入必須恰好包含來自 ACE Music Flash Generate Music 的一組音訊代碼序列，且 CLIP 必須來自 YuE2 檢查點；否則節點會引發錯誤。

## 輸出

| 輸出名 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `CONDITIONING` | 由風格、歌詞與輸入音訊代碼建構的 YuE2 條件資訊。 | CONDITIONING |
| `秒數` | 編碼後音樂的持續時間（秒）。將其連接到 Empty YuE2 Latent Audio。 | FLOAT |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/YuE2EncodeAceMusicFlashAudioCodes/zh-TW.md)

---
**Source fingerprint (SHA-256):** `cc0eef8a124e1c62db156bdc9a1434763b034de77e1671e909615aa12d82d8a8`
