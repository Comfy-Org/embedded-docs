# 建立環繞相機

建立一組圍繞第一台攝影機目標的攝影機裝置：預設為轉盤式，設定 `pitch` 時為傾斜掃掠，並可選擇正向下與正向上的視圖。改為連接網格而非攝影機，即可環繞一台能將該網格納入畫面的前方攝影機。Render Mesh 會為每台攝影機渲染一張影像，而 Bake Texture From Views 會將這些影像投影回網格。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
| --- | --- | --- | --- | --- |
| `相機資訊` | 環繞軌道的第一台攝影機。攝影機清單會環繞清單中的每一台攝影機。網格則會從一台能將其納入畫面的前方攝影機開始。 | LOAD3D_CAMERA / MESH | 是 | - |
| `數量` | 沿掃掠範圍均勻間隔的攝影機數量。預設：4。 | INT | 是 | 1 至 64 |
| `偏航` | 圍繞目標的總轉向角度，方向依 Create Camera Info 的 yaw 方向。整圈旋轉會停在第一台攝影機前一步；其他掃掠則會結束於最後一台攝影機。預設：360.0。 | FLOAT | 是 | -720.0 至 720.0（步進值：1.0） |
| `俯仰` | 越過目標的總傾斜角度，正值像 Create Camera Info 的 pitch 一樣向上；超過 90 時，攝影機會越過頂部。整圈旋轉會像 `yaw` 一樣循環。預設：0.0。 | FLOAT | 是 | -720.0 至 720.0（步進值：1.0） |
| `極點` | 對目標正向下及／或正向上的視圖，會附加在軌道之後。其影像頂部會背向輸入攝影機。預設：`"none"`。 | DYNAMIC_COMBO | 是 | `"none"`<br>`"top"`<br>`"bottom"`<br>`"top and bottom"`<br>`"tilted top and bottom"` |
| `start_yaw` | 從輸入攝影機轉向軌道第一台攝影機的角度，方向依 Create Camera Info 的 yaw 方向。預設：0.0。 | FLOAT | 否 | -360.0 至 360.0（步進值：1.0） |
| `start_pitch` | 從輸入攝影機傾斜至軌道第一台攝影機的角度，正值像 Create Camera Info 的 pitch 一樣向上。預設：0.0。 | FLOAT | 否 | -360.0 至 360.0（步進值：1.0） |

### tilted top and bottom 輸入

當 `poles` 設為 `"tilted top and bottom"` 時可用。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
| --- | --- | --- | --- | --- |
| `tilt` | 這對視圖從正下與正上方向傾斜的角度：上方視圖朝輸入攝影機傾斜，下方視圖則背離輸入攝影機。預設：45.0。 | FLOAT | 是 | -90.0 至 90.0（步進值：1.0） |

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
| --- | --- | --- |
| `相機資訊` | 此裝置的攝影機清單，依軌道順序排列，之後接續極點視圖。 | LOAD3D_CAMERA |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/CreateCameraOrbit/zh-TW.md)

---
**Source fingerprint (SHA-256):** `dd0b8c0fc325665a32b6e13371aabc18f4225c6ce488a84442798fc99c3ba62d`
