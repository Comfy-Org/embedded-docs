# Empty ACE Music Flash Latent Audio

為 ACE Music v1 Flash 模型建立一個空白音訊潛在表示，大小會依請求的秒數調整。請將其連接到預期使用 latent 的位置，讓取樣器與解碼器能在與 ACE Music Flash Generate Music 所產生音樂長度相符的畫布上運作。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `seconds` | 音訊潛在表示的長度，單位為秒（預設：30）。 | FLOAT | 是 | 0.04 至 600（步進值：0.04） |
| `batch_size` | 批次中的潛在樣本數量（預設：1）。 | INT | 是 | 1 至 4096 |

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `LATENT` | 空白音訊潛在表示，具有 128 個通道，且每 1/25 秒音訊對應一個影格。 | LATENT |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/EmptyAceMusicFlashLatentAudio/zh-TW.md)

---
**Source fingerprint (SHA-256):** `4a22e55b49ddae5fd02170fb7a32fa9affa95b0a47f1dbe6a99b38bdd71bbb8d`
