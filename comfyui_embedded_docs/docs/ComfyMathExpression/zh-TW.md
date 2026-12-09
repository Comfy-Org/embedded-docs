# 數學運算式

ComfyMathExpression 節點會評估您以文字撰寫的數學公式。公式可使用 `a`、`b`、`c` 等字母名稱來引用節點的輸入值，且您可透過可擴充的 `values` 群組新增任意數量的輸入值。計算結果會同時以浮點數、整數與布林值傳回。

## 輸入

| 參數 | 描述 | 資料類型 | 必填 | 範圍 |
|------|------|----------|------|------|
| `運算式` | 要評估的數學公式，以文字撰寫（例如 `a + b`），並使用輸入值的字母名稱作為變數。多行文字輸入。（預設："a + b"） | STRING | 是 | N/A |
| `數值` | 可擴充的輸入值群組，用於提供運算式的變數。新增至群組的每個值會自動取得從 `a` 開始的下一個小寫字母名稱（`a`、`b`、`c`、...），該名稱隨後可在 `expression` 內使用。每個項目可接受數字（INT 或 FLOAT）或布林值（TRUE/FALSE）。不需要連接任何值：群組預設顯示一個插槽，且運算式也可只使用常數。 | FLOAT, INT, BOOLEAN | 否 | 0 至 26 個值，命名為 `a` 至 `z` |

### 注意事項與限制

- `expression` 不能為空，也不能只包含空白字元。
- 運算式的評估結果必須是數值結果（INT 或 FLOAT）或布林結果（TRUE/FALSE）。布林結果會將 TRUE 視為 1、FALSE 視為 0。若結果為其他類型（例如文字），節點會引發錯誤。
- 數值結果必須是有限值且可轉換為浮點數。結果過大或非有限值會導致錯誤。
- 整組輸入值也可在運算式內以變數名稱 `values`（作為清單）使用，因此可撰寫 `sum(values)` 這類運算式。
- 運算式內可使用下列數學函式：`sum`、`min`、`max`、`abs`、`round`、`pow`、`sqrt`、`ceil`、`floor`、`log`、`log2`、`log10`、`sin`、`cos`、`tan`、`int`、`float`。

## 輸出

| 輸出名稱 | 描述 | 資料類型 |
|----------|------|----------|
| `FLOAT` | 運算式結果作為浮點數。 | FLOAT |
| `INT` | 運算式結果轉換為整數，並截斷小數部分。 | INT |
| `BOOL` | 結果轉換為布林值：數值結果不為零時為 TRUE，為零時為 FALSE。 | BOOLEAN |

> 本文檔由 AI 生成。如果您發現任何錯誤或有改進建議，歡迎貢獻！ [在 GitHub 上編輯](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ComfyMathExpression/zh-TW.md)

---
**Source fingerprint (SHA-256):** `d4990b34d636aed487ed8de1e2d6a2b853c320fc7ae13deb97081e1a6d9b81e4`
