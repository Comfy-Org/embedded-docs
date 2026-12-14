# Meshy: 画像からモデルへ（スマートトポロジー）

このノードは、参照画像から目標面数でゲーム向けメッシュを生成します。Meshy T2.5 では三角形、Meshy T3 Preview では四角形または三角形を生成します。トポロジーは要求されたポリゴン数で直接構築され、後からデシメーションされるわけではないため、別途リトポロジー処理を行わずにゲームエンジンで使用できる結果になります。四角形は FBX 出力では維持され、GLB は三角形化されます。

## 入力

| パラメータ | 説明 | データ型 | 必須 | 範囲 |
|-----------|-------------|-----------|----------|-------|
| `モデル` | モデルセレクターです。`"meshy-t2.5"` は三角形メッシュを構築し、`"meshy-t3-preview"` は四角形または三角形を構築します。モデルを選択すると、その入力が下に表示されます。 | DYNAMIC_COMBO | はい | `"meshy-t2.5"`<br>`"meshy-t3-preview"` |
| `画像` | モデルの生成元となる参照画像です。 | IMAGE | はい | - |
| `目標ポリゴン数` | 生成メッシュのおおよその面数です。デフォルト: 15000。 | INT | はい | 100～30000 |
| `テクスチャを生成` | テクスチャを生成するかどうかを決定します。`"false"` はテクスチャフェーズをスキップし、テクスチャなしのメッシュを返します。 | DYNAMIC_COMBO | はい | `"true"`<br>`"false"` |
| `enable_pbr` | ベースカラーに加えて PBR マップ（メタリック、ラフネス、ノーマル）を生成します。この入力は `should_texture` が `"true"` の場合にのみ利用できます。デフォルト: `False`。 | BOOLEAN | いいえ | - |
| `texture_prompt` | テクスチャリング処理を誘導するテキストプロンプトです。最大 800 文字です。`texture_image` と同時に使用できません。この入力は `should_texture` が `"true"` の場合にのみ利用できます。デフォルト: `""`（空文字列）。 | STRING | いいえ | 1～800 文字 |
| `texture_image` | テクスチャリング処理用の参照画像です。`texture_image` または `texture_prompt` のいずれか一方のみを同時に使用できます。この入力は `should_texture` が `"true"` の場合にのみ利用できます。 | IMAGE | いいえ | - |
| `texture_resolution` | テクスチャ解像度です。解像度が高いほど、より多くの表面ディテールを捉えます。この入力は `should_texture` が `"true"` の場合にのみ利用できます。 | COMBO | いいえ | `"2k"`<br>`"4k"`<br>`"8k"` |
| `ポーズモード` | 生成されるキャラクターのポーズです。空文字列は特定のポーズを要求しないことを意味します。これは高度な設定です。デフォルト: `""`（空文字列）。 | COMBO | はい | `""`<br>`"A-pose"`<br>`"T-pose"` |
| `シード` | シードはノードを再実行するかどうかを制御します。結果はシードに関係なく非決定的です。デフォルト: 42。 | INT | はい | 0～2147483647 |

### meshy-t3-preview 入力

`model` が `"meshy-t3-preview"` に設定されている場合に利用できます。

| パラメータ | 説明 | データ型 | 必須 | 範囲 |
|-----------|-------------|-----------|----------|-------|
| `topology` | 生成メッシュのトポロジーです。四角形は FBX 出力で維持され、GLB は三角形化されます。`"quad"` の場合、`target_polycount` は 100～15,000 に制限されます。デフォルト: `"quad"`。 | COMBO | はい | `"quad"`<br>`"triangle"` |

**注記:** `enable_pbr`、`texture_prompt`、`texture_image`、`texture_resolution` の入力は、`should_texture` が `"true"` の場合にのみ利用できます。

**制約:**

* `target_polycount` はメッシュの構築元となる面数であり、生成後に適用される上限ではありません。
* `should_texture` が `"true"` の場合、`texture_prompt` と `texture_image` を同時に使用できません。両方が指定された場合、ノードはエラーを発生させます。
* `texture_prompt` の最大長は 800 文字です。

## 出力

| 出力名 | 説明 | データ型 |
|-------------|-------------|-----------|
| `meshy タスク ID` | Meshy API タスクの一意の識別子です。 | MESHY_TASK_ID, STRING |
| `GLB` | 生成された 3D モデル（GLB 形式）です。 | FILE3DGLB |
| `FBX` | 生成された 3D モデル（FBX 形式）です。 | FILE3DFBX |

> このドキュメントは AI によって生成されました。エラーを見つけた場合や改善のご提案がある場合は、ぜひ貢献してください！ [GitHub で編集](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyImageToModelSmartTopologyNode/ja.md)

---
**Source fingerprint (SHA-256):** `531e634e3604c1eee7b869107900a7fb3ec1742b44de0311e6c827e1699ac5df`
