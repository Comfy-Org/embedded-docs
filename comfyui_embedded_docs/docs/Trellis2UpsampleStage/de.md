# Trellis2-Upsample-Stufe

Dieser Knoten bereitet den zweiten Sampling-Durchlauf der Shape-Stufe in der Zielauflösung vor. Dazu erhöht er die Auflösung der Sparse-Koordinaten aus dem ersten Shape-Latent und ergänzt das Conditioning um die Metadaten der Stufe.

## Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `positiv` | Das positive Conditioning (`positive`), an das die Shape-Metadaten der Upsampling-Stufe angehängt werden. | CONDITIONING | Ja | |
| `negativ` | Das negative Conditioning (`negative`), an das die Shape-Metadaten der Upsampling-Stufe angehängt werden. | CONDITIONING | Ja | |
| `shape_latent` | Der LATENT-Ausgang des ersten `KSampler`-Knotens der Shape-Stufe. | LATENT | Ja | |
| `vae` | Der Shape-VAE von TRELLIS.2, der das Shape-Latent in Sparse-Koordinaten dekodiert. | VAE | Ja | |
| `target_resolution` | Voxelauflösung der hochskalierten Form. Höhere Werte können mehr Details liefern und benötigen mehr VRAM. Der Standardwert ist 1024. | INT | Ja | 1024 - 2048 (Schritt: 128) |

## Ausgaben

| Ausgabename | Beschreibung | Datentyp |
|-------------|-------------|-----------|
| `positiv` | Positives Conditioning (`positive`) mit angehängten Shape-Metadaten der Upsampling-Stufe. | CONDITIONING |
| `negativ` | Negatives Conditioning (`negative`) mit angehängten Shape-Metadaten der Upsampling-Stufe. | CONDITIONING |
| `latent` | Mit Nullen gefülltes Latent für den zweiten Sampling-Durchlauf der Shape-Stufe. Es enthält die quantisierten Koordinaten, deren Anzahl pro Sample und die nominelle Rasterauflösung. | LATENT |

## Workaround für eine Strukturauflösung von 64

`VaeDecodeStructureTrellis2` erzeugt ein Voxelraster mit einer Auflösung von 32 oder 64. `Trellis2ShapeStage` bereitet damit den ersten Sampling-Durchlauf der Shape-Stufe vor. `Trellis2UpsampleStage` wendet vier Upsampling-Blöcke auf das daraus entstandene Shape-Latent an. Jeder Block verdoppelt die Auflösung. So wächst das Zwischenraster der Sparse-Koordinaten von 32 auf 512 oder von 64 auf 1024.

In ComfyUI v0.43.1 verwendet der Knoten beim Quantisieren der Koordinaten einen festen Eingangsmaßstab von 512. Beim 1024er-Raster können dadurch Koordinaten außerhalb des vorgesehenen Bereichs liegen und das Mesh beschädigen. Im ausgegebenen Latent ist `target_resolution // 16` als nominelle Rasterauflösung hinterlegt (64 bei einer Zielauflösung von 1024).

1. Überspringen Sie `Trellis2UpsampleStage` und den zweiten Sampling-Durchlauf der Shape-Stufe.
2. Verbinden Sie den LATENT-Ausgang des ersten `KSampler`-Knotens der Shape-Stufe direkt mit `VaeDecodeShapeTrellis.samples`.
3. Schließen Sie denselben Shape-VAE von TRELLIS.2 an `VaeDecodeStructureTrellis2.vae` und `VaeDecodeShapeTrellis.vae` an.

Ohne Upsampling kann das Ergebnis anders ausfallen. Auch beim direkten Dekodieren kann ein sehr dichtes Mesh entstehen. Reduzieren Sie bei Bedarf die Polygonzahl vor speicherintensiven Arbeitsschritten.

Der Test umfasste nur die Geometrie. Texturerzeugung, UV-Verarbeitung und Baking in 4K wurden nicht getestet. Bei diesen Schritten kann der Speicher weiterhin knapp werden. Es ist nicht nachgewiesen, dass allein die abweichende Koordinatenskala den gemeldeten Speichermangel (OOM) verursacht hat.

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Trellis2UpsampleStage/de.md)

---
**Source fingerprint (SHA-256):** `3a5f762a069731d7cc18fe60de3e65ebed3248d55b609e8767b640c1c7e203b8`
