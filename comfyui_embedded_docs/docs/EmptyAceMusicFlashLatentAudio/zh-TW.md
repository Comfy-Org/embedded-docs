# Empty ACE Music Flash Latent Audio

為 ACE Music v1 Flash 模型建立一個空的音訊 latent，大小為所要求的秒數。將 latent 連接到預期需要 latent 的輸入端，並將 ACE Music Flash Generate Music 的 `seconds` 輸出連接到此節點的 `seconds` 輸入，以便當歌曲在最大時長之前結束時，latent 仍能與歌曲相符。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `seconds` | 音訊 latent 的長度（秒，預設：30）。 | FLOAT | 是 | 0.04 至 600（步進值：0.04） |
| `batch_size` | 批次中的 latent 樣本數量（預設：1）。 | INT | 是 | 1 至 4096 |

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `LATENT` | 空的音訊 latent，具有 128 個通道，且每 1/25 秒音訊有一幀。 | LATENT |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/EmptyAceMusicFlashLatentAudio/zh-TW.md)

---
**Source fingerprint (SHA-256):** `4a22e55b49ddae5fd02170fb7a32fa9affa95b0a47f1dbe6a99b38bdd71bbb8d`
