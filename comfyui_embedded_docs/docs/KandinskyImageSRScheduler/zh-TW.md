# Kandinsky ImageSR 排程器

Kandinsky ImageSR Scheduler 節點會為 Kandinsky ImageSR 建立 sigma 排程，該排程透過單一 Euler 步驟細化放大後的影像。使用雙三次（bicubic）依 `scale` 放大影像，將其分割為 1024x1024 或更大的圖塊，重疊 25%，使用 FLUX.1 VAE 編碼這些圖塊，執行單一步驟取樣，並以相同重疊合併解碼後的圖塊。較大的圖塊評分略高，但會使用更多 VRAM。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `倍率` | 影像放大時使用的倍率；若大於 4 則用 4。介於 1、2 與 4 之間的值會在參考層級之間插值（預設：2.0）。 | FLOAT | 是 | 1.0 至 4.0（步進值：0.01） |
| `創意度` | 數值越高會產生更多新細節。小數值會在參考層級之間插值（預設：4.0）。 | FLOAT | 是 | 0.0 至 8.0（步進值：0.1） |

**注意：** `creativity` 設定單一步驟的起始 sigma。輸出是結束於零的雙值排程。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `SIGMAS` | 用於 Kandinsky ImageSR 單一 Euler 步驟的雙值 sigma 排程。 | SIGMAS |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/KandinskyImageSRScheduler/zh-TW.md)

---
**Source fingerprint (SHA-256):** `586cab5f56865ad4282f4f5aefc34e00318bfdd6f350889b4012172391c32ba9`
