# Topaz Hyperion Video HDR & Bit Depth

Topaz Hyperion Video HDR & Bit Depth 節點會使用 Topaz Hyperion 將 SDR 影片轉換為 10-bit HDR，或將 8-bit 影片轉換為 10-bit。解析度與影格率維持不變。

## 輸入

### 通用輸入

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `video` | 要轉換的輸入影片。最多 9000 幀。 | VIDEO | 是 | - |
| `model` | Hyperion 轉換模式。`"Hyperion 3 HDR"` 會將 SDR 影片轉換為 10-bit HDR（PQ、BT.2020）；`"Hyperion 3 Bit-Depth"` 會將 8-bit 影片轉換為 10-bit，並使其維持 SDR。 | DYNAMIC_COMBO | 是 | `"Hyperion 3 HDR"`<br>`"Hyperion 3 Bit-Depth"` |

### Hyperion 3 Bit-Depth 輸入

| 參數 | 描述 | 資料類型 | 必要 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `banding_removal` | 色帶移除強度（預設：0.5）。 | FLOAT | 是 | 0.0 至 1.0（步進值：0.01） |
| `noise_removal` | 雜訊移除強度（預設：0.0）。 | FLOAT | 是 | 0.0 至 1.0（步進值：0.01） |
| `compression_removal` | 壓縮偽影移除強度（預設：0.5）。 | FLOAT | 是 | 0.0 至 1.0（步進值：0.01） |

**重要限制：**

- `"Hyperion 3 HDR"` 需要 SDR 輸入：HDR 或 HDR PQ 影片會引發錯誤。它也要求至少 10 幀。
- 輸入影片最多可有 9000 幀。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `video` | 轉換後的影片。 | VIDEO |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TopazVideoHyperion/zh-TW.md)

---
**Source fingerprint (SHA-256):** `463929747a4821c1f120181949abba798d03c9fdffeb2c3b5b310f9831a7dd29`
