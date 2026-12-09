# 画像/マスクのリサイズ

Resize Image/Mask ノードは、入力画像またはマスクの寸法を変更するための複数の方法を提供します。倍率による拡大縮小、特定の寸法の設定、別の入力のサイズへの一致、またはピクセル数に基づく調整を、品質のためのさまざまな補間方法を用いて行えます。

## 入力

| パラメータ | 説明 | データ型 | 必須 | 範囲 |
| --- | --- | --- | --- | --- |
| `input` | サイズを変更する画像またはマスク。 | IMAGE または MASK | はい | 該当なし |
| `resize_type` | 新しいサイズを決定する方法。選択したタイプに応じて必要なパラメータが変わります。 | COMBO | はい | `SCALE_BY`<br>`SCALE_DIMENSIONS`<br>`SCALE_LONGER_DIMENSION`<br>`SCALE_SHORTER_DIMENSION`<br>`SCALE_WIDTH`<br>`SCALE_HEIGHT`<br>`SCALE_TOTAL_PIXELS`<br>`MATCH_SIZE`<br>`SCALE_TO_MULTIPLE`<br>`STRETCH_TO_MULTIPLE` |
| `multiplier` | 拡大縮小の倍率。`resize_type` が `SCALE_BY` の場合に必要です（デフォルト: 1.00）。 | FLOAT | いいえ | 0.01～8.0 |
| `width` | 目標の幅（ピクセル単位）。`resize_type` が `SCALE_DIMENSIONS` または `SCALE_WIDTH` の場合に必要です（デフォルト: 512）。 | INT | いいえ | 0～8192 |
| `height` | 目標の高さ（ピクセル単位）。`resize_type` が `SCALE_DIMENSIONS` または `SCALE_HEIGHT` の場合に必要です（デフォルト: 512）。 | INT | いいえ | 0～8192 |
| `crop` | 寸法がアスペクト比と一致しない場合に適用するクロップ方法。`resize_type` が `SCALE_DIMENSIONS` または `MATCH_SIZE` の場合にのみ使用できます（デフォルト: "center"）。 | COMBO | いいえ | `"disabled"`<br>`"center"` |
| `longer_size` | 画像の長い辺の目標サイズ。`resize_type` が `SCALE_LONGER_DIMENSION` の場合に必要です（デフォルト: 512）。 | INT | いいえ | 0～8192 |
| `shorter_size` | 画像の短い辺の目標サイズ。`resize_type` が `SCALE_SHORTER_DIMENSION` の場合に必要です（デフォルト: 512）。 | INT | いいえ | 0～8192 |
| `megapixels` | 目標の総メガピクセル数。`resize_type` が `SCALE_TOTAL_PIXELS` の場合に必要です（デフォルト: 1.0）。 | FLOAT | いいえ | 0.01～16.0 |
| `match` | 入力のサイズを一致させる対象となる画像またはマスク。`resize_type` が `MATCH_SIZE` の場合に必要です。 | IMAGE または MASK | いいえ | 該当なし |
| `multiple` | 幅と高さをその数値で割り切れるようにする値。潜在空間のアライメントに便利です（例: 8 または 64）。`resize_type` が `SCALE_TO_MULTIPLE` または `STRETCH_TO_MULTIPLE` の場合に必要です（デフォルト: 8）。`SCALE_TO_MULTIPLE` はアスペクト比を維持したまま、目標サイズを覆うように拡大し、中央で目標サイズにクロップします。`STRETCH_TO_MULTIPLE` はクロップせずに、最も近い小さい倍数にリサイズします。 | INT | いいえ | 1～8192 |
| `scale_method` | 拡大縮小に使用する補間アルゴリズム（デフォルト: "area"）。 | COMBO | はい | `"nearest-exact"`<br>`"bilinear"`<br>`"area"`<br>`"bicubic"`<br>`"lanczos"` |

**注記:** `crop` パラメータは、`resize_type` が `SCALE_DIMENSIONS` または `MATCH_SIZE` に設定されている場合にのみ使用でき、関連します。`SCALE_WIDTH` または `SCALE_HEIGHT` を使用する場合、もう一方の寸法は元のアスペクト比を維持するように自動的に拡大縮小されます。

## 出力

| 出力名 | 説明 | データ型 |
| --- | --- | --- |
| `resized` | サイズ変更された画像またはマスク。入力のデータ型と一致します。 | IMAGE または MASK |

> このドキュメントは AI によって生成されました。エラーを見つけた場合や改善のご提案がある場合は、ぜひ貢献してください！ [GitHub で編集](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ResizeImageMaskNode/ja.md)

---
**Source fingerprint (SHA-256):** `0f6b000be5f521addefd0eb2b0bbb2852c3b11627ebd8a8279ebc3d31b2017c8`
