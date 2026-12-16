# Meshy：文字轉模型（智慧拓撲）

此節點會依據文字提示詞產生可直接用於遊戲的網格，並以目標面數為準：使用 Meshy T2.5 時產生三角形，使用 Meshy T3 Preview 時則產生四邊形或三角形。拓撲結構會直接依要求的面數建立，而非事後再進行減面，因此無需另行重拓撲即可用於遊戲引擎。FBX 輸出會保留四邊形；GLB 則會三角化。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `模型` | 模型選擇器。`"meshy-t2.5"` 會建立三角形網格；`"meshy-t3-preview"` 會建立四邊形或三角形。選取模型後，會在下方顯示其輸入。 | DYNAMIC_COMBO | 是 | `"meshy-t2.5"`<br>`"meshy-t3-preview"` |
| `提示詞` | 要產生之 3D 模型的文字描述。 | STRING | 是 | 1 至 800 個字元 |
| `目標多邊形數` | 產生網格中的近似面數；使用 `"meshy-t3-preview"` 與 `"quad"` 時，會以四邊形數量為目標，因此結果以四邊形為主。預設：15000。 | INT | 是 | 100 至 30000（三角形）<br>100 至 15000（四邊形） |
| `姿勢模式` | 產生角色的姿勢。空字串表示不要求特定姿勢。這是進階設定。預設：`""`（空字串）。 | COMBO | 是 | `""`<br>`"A-pose"`<br>`"T-pose"` |
| `種子` | `seed` 控制節點是否應重新執行；無論 `seed` 為何，結果都是非確定性的。預設：42。 | INT | 是 | 0 至 2147483647 |

### meshy-t3-preview 輸入

當 `model` 設為 `"meshy-t3-preview"` 時可用。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|-----------|-------------|-----------|----------|-------|
| `topology` | 產生網格的拓撲。FBX 輸出會保留四邊形；GLB 則會三角化。使用 `"quad"` 時，`target_polycount` 會計算四邊形數量，且限制為 100 至 15,000；使用 `"triangle"` 時，則會計算三角形數量，最高可達 30,000。預設：`"quad"`。 | COMBO | 是 | `"quad"`<br>`"triangle"` |

**限制條件：**

* `prompt` 必須包含 1 至 800 個字元。
* `target_polycount` 設定建立網格時的面數，而非產生後套用的限制。在 `"meshy-t3-preview"` 的四邊形模式下，它會計算四邊形數量（100 至 15,000），且結果以四邊形為主。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|-------------|-------------|-----------|
| `Meshy 任務 ID` | Meshy API 任務的唯一識別碼。 | MESHY_TASK_ID, STRING |
| `GLB` | 以 GLB 格式產生的 3D 模型。 | FILE3DGLB |
| `FBX` | 以 FBX 格式產生的 3D 模型。 | FILE3DFBX |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyTextToModelSmartTopologyNode/zh-TW.md)

---
**Source fingerprint (SHA-256):** `3095a4eb4c4a63228dabf15d82b4aa59344e01391dc1d9646528dfe15f269698`
