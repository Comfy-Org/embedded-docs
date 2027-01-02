# Trellis2 上採樣階段

此節點會準備以目標解析度進行第二輪形狀取樣。它會根據第一輪取樣得到的形狀潛變量提高稀疏座標網格的解析度，並將該階段的中繼資料加入條件中。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `正向` | 正向條件（`positive`），用來接收上採樣階段的形狀中繼資料。 | CONDITIONING | 是 | |
| `負向` | 負向條件（`negative`），用來接收上採樣階段的形狀中繼資料。 | CONDITIONING | 是 | |
| `shape_latent` | 形狀階段第一個 `KSampler` 的 LATENT 輸出。 | LATENT | 是 | |
| `vae` | 用來將形狀潛變量解碼為稀疏座標的 TRELLIS.2 形狀 VAE。 | VAE | 是 | |
| `target_resolution` | 上採樣後形狀的體素解析度。較高的值有助於呈現更多細節，但也會占用更多顯示記憶體（VRAM）。預設值為 1024。 | INT | 是 | 1024 - 2048 （步進值：128） |

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `正向` | 已附加上採樣階段形狀中繼資料的正向條件（`positive`）。 | CONDITIONING |
| `負向` | 已附加上採樣階段形狀中繼資料的負向條件（`negative`）。 | CONDITIONING |
| `latent` | 為第二輪形狀取樣準備、初始值為零的潛變量，包含量化後的座標、每個樣本的座標數量及網格的標稱解析度。 | LATENT |

## 結構解析度為 64 時的替代做法

`VaeDecodeStructureTrellis2` 會產生解析度為 32 或 64 的體素網格。`Trellis2ShapeStage` 會使用此網格準備第一輪形狀取樣。`Trellis2UpsampleStage` 會對取樣得到的形狀潛變量套用四個上採樣區塊。每個區塊都會將解析度加倍，因此中間稀疏座標網格的解析度會從 32 提高到 512，或從 64 提高到 1024。

在 ComfyUI v0.43.1 中，此節點量化座標時會將輸入座標尺度固定為 512。對於解析度為 1024 的網格，這可能導致座標超出預期範圍，進而損壞網格模型。傳回的潛變量所記錄的網格標稱解析度為 `target_resolution // 16`（目標解析度為 1024 時，此值為 64）。

1. 略過 `Trellis2UpsampleStage` 與第二輪形狀取樣。
2. 將形狀階段第一個 `KSampler` 的 LATENT 輸出直接連接至 `VaeDecodeShapeTrellis.samples`。
3. 將同一個 TRELLIS.2 形狀 VAE 同時連接至 `VaeDecodeStructureTrellis2.vae` 和 `VaeDecodeShapeTrellis.vae`。

略過上採樣可能會改變結果。直接解碼仍可能產生非常密集的網格。執行耗用大量記憶體的操作前，請視需要減少網格的多邊形數量。

本次測試僅涵蓋幾何模型的產生。貼圖產生、UV 處理和 4K 烘焙均未經測試，執行這些操作時仍可能發生記憶體不足的情況。尚未證實座標尺度不符是所回報的記憶體不足（OOM）錯誤的唯一原因。

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Trellis2UpsampleStage/zh-TW.md)

---
**Source fingerprint (SHA-256):** `3a5f762a069731d7cc18fe60de3e65ebed3248d55b609e8767b640c1c7e203b8`
