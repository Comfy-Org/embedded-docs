# Trellis2-Upsample-Stufe

Dieser Node skaliert ein Shape-Latent in hochauflösende Sparse-Koordinaten hoch und bereitet den zweiten Sampling-Durchlauf der Shape-Stufe bei der Zielauflösung vor. Er hängt Metadaten pro Stufe an das Conditioning an, damit das Modell sie während der Generierung nutzen kann.

## Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `positiv` | Das positive Conditioning, an das die Shape-Metadaten der Upsampling-Stufe angehängt werden. | CONDITIONING | Ja | |
| `negativ` | Das negative Conditioning, an das die Shape-Metadaten der Upsampling-Stufe angehängt werden. | CONDITIONING | Ja | |
| `shape_latent` | Das Shape-Latent aus dem ersten KSampler der Shape-Stufe. | LATENT | Ja | |
| `vae` | Der Trellis2-VAE, der verwendet wird, um das Shape-Latent in hochauflösende Sparse-Koordinaten zu dekodieren. | VAE | Ja | |
| `target_resolution` | Voxel-Auflösung der hochskalierten Shape. Höher = mehr Details, mehr VRAM. Standard: 1024. | INT | Ja | 1024 - 2048 (Schritt: 128) |

## Ausgaben

| Ausgabename | Beschreibung | Datentyp |
|-------------|-------------|-----------|
| `positiv` | Positives Conditioning mit angehängten Shape-Metadaten der Upsampling-Stufe. | CONDITIONING |
| `negativ` | Negatives Conditioning mit angehängten Shape-Metadaten der Upsampling-Stufe. | CONDITIONING |
| `latent` | Mit Nullen gefülltes Latent, das für den zweiten Sampling-Durchlauf der Shape-Stufe bei der Zielauflösung vorbereitet wurde und die hochskalierten Koordinaten, Koordinatenanzahlen pro Sample sowie Metadaten zur Koordinatenauflösung enthält. | LATENT |

## Verwendung eines Form-Latents mit Auflösung 64

Der Strukturdecoder liefert ein Voxelraster mit Auflösung 32 oder 64. `Trellis2ShapeStage` verwendet dieses Raster, um den ersten Form-Sampling-Durchlauf vorzubereiten. `Trellis2UpsampleStage` wendet vier Upsampling-Blöcke auf das Form-Latent aus diesem ersten Sampler an. So entsteht bei Auflösung 32 ein 512er-Raster und bei Auflösung 64 ein 1024er-Raster. Der Knoten verwendet eine feste Koordinatenskala von 512. Beim 1024er-Raster kann dies die Koordinaten falsch quantisieren und das Mesh beschädigen. 512 und 1024 sind die Größen des intermediären Rasters für die Sparse-Koordinaten, nicht die Rastergrößen des ausgegebenen Latents. In ComfyUI v0.43.1 verzeichnet das ausgegebene Latent als nominelle Auflösung des Koordinatenrasters `target_resolution // 16` (z. B. 1024 → 64).

Überspringen Sie bei einem Workflow mit Auflösung 64 `Trellis2UpsampleStage` und den zweiten Form-Sampling-Durchlauf. Verbinden Sie den LATENT-Ausgang des ersten Form-Samplers mit `VaeDecodeShapeTrellis.samples` und den passenden TRELLIS.2-VAE mit `VaeDecodeShapeTrellis.vae`. Das Überspringen des Upsamplings kann das Ergebnis verändern. Direktes Dekodieren kann weiterhin ein sehr dichtes Mesh erzeugen. Reduzieren Sie es bei Bedarf vor speicherintensiven Operationen. Reine Geometrietests belegen weder Texturerzeugung noch UV-Verarbeitung oder 4K-Baking. Die abweichenden Koordinatenskalen sind nicht als alleinige Ursache des gemeldeten Speichermangels (OOM) nachgewiesen.

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Trellis2UpsampleStage/de.md)

---
**Source fingerprint (SHA-256):** `0582579bfab487718d69789de508a5ec243d98a0e06ad7165c406154a64677d6`
