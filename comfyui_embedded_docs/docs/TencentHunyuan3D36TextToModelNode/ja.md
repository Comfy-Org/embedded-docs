# Hy3D 3.6: Text to Model

Hunyuan3D 3.6（Hy3D 3.6）を使用して、テキストプロンプトからテクスチャ付きの3Dモデルを生成します。スタイルと面数の目標を選択でき、任意でテクスチャなしのジオメトリのみのメッシュを返すこともできます。

## 入力

### 共通入力

| パラメータ | 説明 | データ型 | 必須 | 範囲 |
|-----------|-------------|-----------|----------|-------|
| `prompt` | 生成するモデルのテキスト説明です。最大1024文字です。 | STRING | はい | 1～1024 文字 |
| `style` | 生成されるモデルのスタイルです。`qinghuaci` は青花瓷（ブルーアンドホワイト磁器）です。（デフォルト: `"none"`） | COMBO | はい | `"none"`<br>`"cartoon"`<br>`"china_style"`<br>`"cyberpunk"`<br>`"qinghuaci"`<br>`"sculpture"` |
| `face_count` | おおよその目標面数です。結果は異なる場合があります。（デフォルト: 500000） | INT | はい | 1000～2000000 |
| `generate_type` | ノードが生成する内容です。`"Geometry"` は、テクスチャなしのメッシュを GLB のみで返します。 | DYNAMIC_COMBO | はい | `"Normal"`<br>`"Geometry"` |
| `seed` | シードはノードを再実行すべきかどうかを制御します。シードに関係なく、結果は非決定的です。（デフォルト: 42） | INT | はい | 0～2147483647 |

### 「Normal」入力

これらの入力は、`generate_type` が `"Normal"` に設定されている場合に表示されます。

| パラメータ | 説明 | データ型 | 必須 | 範囲 |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | 生成されるテクスチャの解像度です。（デフォルト: `"4k"`） | COMBO | はい | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | 物理ベースレンダリング（PBR）のマテリアルマップを生成します。（デフォルト: False） | BOOLEAN | はい | True<br>False |
| `bake_lighting` | ライティングと影をテクスチャにベイクします。オフにするとフラットなベースカラーが維持され、3Dアプリで正しく再ライティングされます。（デフォルト: False） | BOOLEAN | はい | True<br>False |

**制約:**

* プロンプトは1文字以上、最大1024文字である必要があります。
* `face_count` はおおよその目標にすぎません。サービスは異なる面数のメッシュを返す場合があります。
* `generate_type` が `"Geometry"` に設定されている場合、GLB 出力のみが格納され、OBJ とテクスチャの出力は空のままです。

## 出力

| 出力名 | 説明 | データ型 |
|-------------|-------------|-----------|
| `GLB` | 生成されたモデル（GLB形式）です。 | FILE3DGLB |
| `OBJ` | 生成されたモデルとそのテクスチャ（OBJ形式）です。ジオメトリのみの実行では空になります。 | FILE3DOBJ |
| `texture_image` | ベースカラーテクスチャです。 | IMAGE |
| `metallic` | メタリックマップです。 | IMAGE |
| `normal` | ノーマルマップです。 | IMAGE |
| `roughness` | ラフネスマップです。 | IMAGE |

> このドキュメントは AI によって生成されました。エラーを見つけた場合や改善のご提案がある場合は、ぜひ貢献してください！ [GitHub で編集](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36TextToModelNode/ja.md)

---
**Source fingerprint (SHA-256):** `491a89d621e01e1e7bbb3d3eeb68b4a92e97576878c67bebd572451c8efca081`
