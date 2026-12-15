# Trellis2 上採樣階段

此節點會將形狀 latent 上採樣為高解析度稀疏座標，並在目標解析度下準備第二個形狀階段取樣作業。它會將各階段的中繼資料附加到條件中，讓模型可在生成期間使用。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `正向` | 要附加放大階段形狀中繼資料的正向條件。 | CONDITIONING | 是 | |
| `負向` | 要附加放大階段形狀中繼資料的負向條件。 | CONDITIONING | 是 | |
| `shape_latent` | 來自第一個形狀階段 KSampler 的形狀 latent 輸出。 | LATENT | 是 | |
| `vae` | 用於將形狀 latent 解碼為高解析度稀疏座標的 Trellis2 VAE。 | VAE | 是 | |
| `target_resolution` | 上採樣後形狀的體素解析度。越高 = 更多細節、更多 VRAM。預設：1024。 | INT | 是 | 1024 - 2048 （步進值：128） |

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `正向` | 已附加放大階段形狀中繼資料的正向條件。 | CONDITIONING |
| `負向` | 已附加放大階段形狀中繼資料的負向條件。 | CONDITIONING |
| `latent` | 為目標解析度下的第二個形狀階段取樣作業所準備的零填充 latent，帶有上採樣後的座標、每個樣本的座標計數，以及座標解析度中繼資料。 | LATENT |

## 使用解析度為 64 的形狀潛變量

結構解碼器提供解析度為 32 或 64 的體素網格。`Trellis2ShapeStage` 使用該網格準備第一輪形狀採樣。`Trellis2UpsampleStage` 對第一輪採樣器產生的形狀潛變量套用四個上採樣區塊：從解析度 32 得到 512 的網格，從解析度 64 得到 1024 的網格。該節點的座標尺度固定為 512，套用至 1024 網格時可能量化錯誤，並使網格模型損壞。512 和 1024 是中間稀疏座標網格的大小，不是傳回的潛變量的網格大小。在 ComfyUI v0.43.1 中，傳回的潛變量會將座標網格的標稱解析度記錄為 `target_resolution // 16`（例如，1024 → 64）。

在解析度為 64 的工作流程中，略過 `Trellis2UpsampleStage` 與第二輪形狀採樣。將第一階段形狀採樣器的 LATENT 輸出連接至 `VaeDecodeShapeTrellis.samples`，並將適用的 TRELLIS.2 VAE 連接至 `VaeDecodeShapeTrellis.vae`。略過上採樣可能改變輸出。直接解碼仍可能產生非常密集的網格，請視需要在執行耗用大量記憶體的操作前減少多邊形數量。只測試幾何無法證實貼圖生成、UV 處理或 4K 烘焙成功。尚未證實座標尺度不符是所回報的記憶體不足 (OOM) 的唯一原因。

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Trellis2UpsampleStage/zh-TW.md)

---
**Source fingerprint (SHA-256):** `0582579bfab487718d69789de508a5ec243d98a0e06ad7165c406154a64677d6`
