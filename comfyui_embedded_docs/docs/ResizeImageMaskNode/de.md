# Bild/Maske skalieren

Der Knoten „Resize Image/Mask“ bietet mehrere Methoden, um die Abmessungen eines Eingabebilds oder einer Eingabemaske zu ändern. Er kann per Multiplikator skalieren, bestimmte Abmessungen festlegen, die Größe einer anderen Eingabe übernehmen oder die Größe anhand der Pixelanzahl anpassen und dabei verschiedene Interpolationsmethoden für die Qualität verwenden.

## Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
| --- | --- | --- | --- | --- |
| `input` | Das zu skalierende Bild oder die zu skalierende Maske. | IMAGE oder MASK | Ja | Nicht zutreffend |
| `resize_type` | Die Methode zur Bestimmung der neuen Größe. Die erforderlichen Parameter ändern sich je nach ausgewähltem Typ. | COMBO | Ja | `SCALE_BY`<br>`SCALE_DIMENSIONS`<br>`SCALE_LONGER_DIMENSION`<br>`SCALE_SHORTER_DIMENSION`<br>`SCALE_WIDTH`<br>`SCALE_HEIGHT`<br>`SCALE_TOTAL_PIXELS`<br>`MATCH_SIZE`<br>`SCALE_TO_MULTIPLE`<br>`STRETCH_TO_MULTIPLE` |
| `multiplier` | Der Skalierungsfaktor. Erforderlich, wenn `resize_type` `SCALE_BY` ist (Standard: 1.00). | FLOAT | Nein | 0.01 bis 8.0 |
| `width` | Die Zielbreite in Pixeln. Erforderlich, wenn `resize_type` `SCALE_DIMENSIONS` oder `SCALE_WIDTH` ist (Standard: 512). | INT | Nein | 0 bis 8192 |
| `height` | Die Zielhöhe in Pixeln. Erforderlich, wenn `resize_type` `SCALE_DIMENSIONS` oder `SCALE_HEIGHT` ist (Standard: 512). | INT | Nein | 0 bis 8192 |
| `crop` | Die Zuschneidemethode, die angewendet wird, wenn die Abmessungen nicht dem Seitenverhältnis entsprechen. Nur verfügbar, wenn `resize_type` `SCALE_DIMENSIONS` oder `MATCH_SIZE` ist (Standard: "center"). | COMBO | Nein | `"disabled"`<br>`"center"` |
| `longer_size` | Die Zielgröße für die längere Seite des Bildes. Erforderlich, wenn `resize_type` `SCALE_LONGER_DIMENSION` ist (Standard: 512). | INT | Nein | 0 bis 8192 |
| `shorter_size` | Die Zielgröße für die kürzere Seite des Bildes. Erforderlich, wenn `resize_type` `SCALE_SHORTER_DIMENSION` ist (Standard: 512). | INT | Nein | 0 bis 8192 |
| `megapixels` | Die angestrebte Gesamtzahl an Megapixeln. Erforderlich, wenn `resize_type` `SCALE_TOTAL_PIXELS` ist (Standard: 1.0). | FLOAT | Nein | 0.01 bis 16.0 |
| `match` | Ein Bild oder eine Maske, deren Abmessungen als Zielgröße für die Skalierung der Eingabe dienen. Erforderlich, wenn `resize_type` `MATCH_SIZE` ist. | IMAGE oder MASK | Nein | Nicht zutreffend |
| `multiple` | Die Zahl, durch die Breite und Höhe teilbar gemacht werden; nützlich für die Latent-Ausrichtung (z. B. 8 oder 64). Erforderlich, wenn `resize_type` `SCALE_TO_MULTIPLE` oder `STRETCH_TO_MULTIPLE` ist (Standard: 8). `SCALE_TO_MULTIPLE` skaliert hoch, um die Zielgröße abzudecken, und schneidet dann mittig auf diese zurück, wobei das Seitenverhältnis beibehalten wird; `STRETCH_TO_MULTIPLE` skaliert auf das nächstkleinere Vielfache ohne Zuschneiden. | INT | Nein | 1 bis 8192 |
| `scale_method` | Der für die Skalierung verwendete Interpolationsalgorithmus (Standard: "area"). | COMBO | Ja | `"nearest-exact"`<br>`"bilinear"`<br>`"area"`<br>`"bicubic"`<br>`"lanczos"` |

**Hinweis:** Der Parameter `crop` ist nur verfügbar und relevant, wenn `resize_type` auf `SCALE_DIMENSIONS` oder `MATCH_SIZE` gesetzt ist. Bei Verwendung von `SCALE_WIDTH` oder `SCALE_HEIGHT` wird die jeweils andere Dimension automatisch skaliert, um das ursprüngliche Seitenverhältnis beizubehalten.

## Ausgaben

| Ausgabenname | Beschreibung | Datentyp |
| --- | --- | --- |
| `resized` | Das skalierte Bild oder die skalierte Maske, entsprechend dem Datentyp der Eingabe. | IMAGE oder MASK |

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ResizeImageMaskNode/de.md)

---
**Source fingerprint (SHA-256):** `0f6b000be5f521addefd0eb2b0bbb2852c3b11627ebd8a8279ebc3d31b2017c8`
