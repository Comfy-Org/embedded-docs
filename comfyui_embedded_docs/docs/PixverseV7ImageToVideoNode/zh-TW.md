# PixVerse V7 Image to Video

使用 PixVerse V7 將影像製作成最長 60 秒的影片，可選擇是否包含原生音訊。輸出會維持輸入影像的長寬比。選擇品質、時長與音訊設定；此節點會等待 PixVerse 完成後回傳完成的影片。

## 輸入

### 通用輸入

| 參數 | 說明 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `image` | 要製作動畫的影像。其長寬比會保留在輸出中。 | IMAGE | 是 | - |
| `model` | 模型與生成設定。 | DYNAMIC_COMBO | 是 | `"PixVerse V7"` |

### PixVerse V7 輸入

當 `model` 設為 `"PixVerse V7"` 時，會顯示這些輸入。

| 參數 | 說明 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `prompt` | 選用的提示詞，用來描述要添加到影像中的動作。預設：空字串。 | STRING | 是 | 0 至 20000 個字元 |
| `quality` | 輸出解析度。實際畫面尺寸取決於長寬比，例如 480p 在 16:9 時為 854x480，在 1:1 時為 640x640。預設：`"720p"`。 | COMBO | 是 | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"2k"` |
| `duration_seconds` | 生成影片的長度（秒）。預設：5。 | INT | 是 | 3 至 60 |
| `generate_audio` | 與影片一起生成原生音軌。預設：True。 | BOOLEAN | 是 | True<br>False |
| `seed` | `seed` 控制節點是否應重新執行；無論 `seed` 為何，結果皆不具確定性。預設：42。 | INT | 是 | 0 至 2147483647 |

**限制與行為：**

* 輸入影像的長寬比必須介於 1:4 與 4:1 之間。
* `prompt` 限制為 20000 個字元，且可以留空。
* 此節點會等待 PixVerse 完成影片生成，然後下載影片。當 PixVerse 已達到同時生成數上限、供應商帳戶的額度已用完，或內容審核拒絕該請求時，請求會失敗並回傳錯誤。

## 輸出

| 輸出名稱 | 說明 | 資料類型 |
|-------------|-------------|-----------|
| `VIDEO` | 生成的影片。當啟用 `generate_audio` 時，會包含原生音軌。 | VIDEO |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/PixverseV7ImageToVideoNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `52ee7152bf644af717a892a6264740ec4737b8ae06f31b8832b6f63cdb1a166f`
