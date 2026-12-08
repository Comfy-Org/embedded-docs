# ByteDance Seed Audio 1.5 Stem Separation

使用 ByteDance Seed Audio 1.5 將音訊拆分為人聲軌、音效軌和音樂軌。它在對話、電影和影片上效果最佳；歌曲通常會被 ByteDance 的內容篩選器拒絕。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `audio` | 要分離的音訊，長度為 2 秒至 6 分鐘。多聲道輸入僅使用第一個聲道。 | AUDIO | 是 | 2 秒至 6 分鐘 |
| `seed` | `seed` 控制節點是否應重新執行；無論 `seed` 為何，結果都是非確定性的。（預設：42） | INT | 是 | 0 至 2147483647 |

**限制條件：**

* 音訊長度必須介於 2 秒至 6 分鐘之間。
* 多聲道音訊在上傳前會縮減為第一個聲道；其他聲道會被忽略。
* 當服務傳回的軌道少於三個時，此節點會停止並顯示錯誤；這種情況會在內容篩選器拒絕輸入時發生，例如許多歌曲。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `vocals` | 分離出的人聲（語音或歌唱）軌。 | AUDIO |
| `effects` | 分離出的音效軌。 | AUDIO |
| `music` | 分離出的背景音樂軌。 | AUDIO |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15StemSeparation/zh-TW.md)

---
**Source fingerprint (SHA-256):** `c07d4f3e6331bc6ae3ed6eaf1f34c9dba83031bda979ddf3b9f9cef40372fb26`
