# 建立環繞相機

建立一個圍繞第一台相機目標的相機組：預設為轉盤式，設定 `pitch` 時為傾斜掃掠，並可選擇正對下方與上方的視圖。連接網格而非相機，即可環繞一台將該網格構圖入鏡的前方相機。Render Mesh 會為每台相機渲染一張影像，而 Bake Texture From Views 會將這些影像投影回網格。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
| --- | --- | --- | --- | --- |
| `相機資訊` | 軌道的第一台相機。相機清單會環繞其中的每台相機。網格則會從一台將其構圖入鏡的前方相機開始。 | LOAD3D_CAMERA / MESH | 是 | - |
| `數量` | 沿掃掠均勻間隔排列的相機數量。預設：4。 | INT | 是 | 1 至 64 |
| `偏航` | 繞目標的總旋轉角度，依 Create Camera Info 的 yaw 方向。整圈旋轉會停在第一台相機的前一步；其他掃掠則結束於最後一台相機。預設：360.0。 | FLOAT | 是 | -720.0 至 720.0（步進值：1.0） |
| `俯仰` | 繞目標的總傾斜角度，正值如同 Create Camera Info 的 pitch 般上升；超過 90 時，相機會經過頂部上方。整圈旋轉會像 `yaw` 一樣循環。預設：0.0。 | FLOAT | 是 | -720.0 至 720.0（步進值：1.0） |
| `極點` | 正對目標向下和/或向上的視圖，會加在軌道之後。其影像頂端會背離輸入相機。預設：`"none"`。 | DYNAMIC_COMBO | 是 | `"none"`<br>`"top"`<br>`"bottom"`<br>`"top and bottom"`<br>`"tilted top and bottom"` |
| `start_yaw` | 從輸入相機轉向軌道第一台相機的旋轉角度，依 Create Camera Info 的 yaw 方向。預設：0.0。 | FLOAT | 否 | -360.0 至 360.0（步進值：1.0） |
| `start_pitch` | 從輸入相機轉向軌道第一台相機的傾斜角度，正值如同 Create Camera Info 的 pitch 般上升。預設：0.0。 | FLOAT | 否 | -360.0 至 360.0（步進值：1.0） |

### tilted top and bottom 輸入

當 `poles` 設為 `"tilted top and bottom"` 時可用。

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
| --- | --- | --- | --- | --- |
| `tilt` | 這對視圖從正下與正上方向傾斜的角度：正值時，上方視圖偏向輸入相機，下方視圖背離輸入相機；負值則反轉方向。預設：45.0。 | FLOAT | 是 | -90.0 至 90.0（步進值：1.0） |

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
| --- | --- | --- |
| `相機資訊` | 此相機組的相機清單：每個輸入相機先列出其軌道相機，接著是該相機的極點視圖。 | LOAD3D_CAMERA |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/CreateCameraOrbit/zh-TW.md)

---
**Source fingerprint (SHA-256):** `dd0b8c0fc325665a32b6e13371aabc18f4225c6ce488a84442798fc99c3ba62d`
