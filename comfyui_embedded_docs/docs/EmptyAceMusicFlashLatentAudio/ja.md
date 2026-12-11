# Empty ACE Music Flash Latent Audio

ACE Music v1 Flash モデル用に、指定された秒数に合わせたサイズの空のオーディオ latent を作成します。latent が想定される入力に接続してください。これにより、サンプラーとデコーダーは、ACE Music Flash Generate Music が生成する音楽の長さに一致するキャンバス上で動作します。

## 入力

| パラメータ | 説明 | データ型 | 必須 | 範囲 |
|-----------|-------------|-----------|----------|-------|
| `seconds` | オーディオ latent の長さ（秒）（デフォルト: 30）。 | FLOAT | はい | 0.04～600（ステップ 0.04） |
| `batch_size` | バッチ内の latent サンプル数（デフォルト: 1）。 | INT | はい | 1～4096 |

## 出力

| 出力名 | 説明 | データ型 |
|-------------|-------------|-----------|
| `LATENT` | 空のオーディオ latent。128 チャンネルを持ち、オーディオ 1/25 秒ごとに 1 フレームです。 | LATENT |

> このドキュメントは AI によって生成されました。エラーを見つけた場合や改善のご提案がある場合は、ぜひ貢献してください！ [GitHub で編集](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/EmptyAceMusicFlashLatentAudio/ja.md)

---
**Source fingerprint (SHA-256):** `4a22e55b49ddae5fd02170fb7a32fa9affa95b0a47f1dbe6a99b38bdd71bbb8d`
