# Hy3D 3.6: Image(s) to Model

Erzeugen Sie ein texturiertes 3D-Modell aus einem oder mehreren Bildern mit Hunyuan3D 3.6 (Hy3D 3.6). Eine Vorderansicht ist erforderlich, und bis zu drei weitere Ansichten können verbunden werden, um das Ergebnis zu verbessern.

## Eingaben

### Gemeinsame Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `image` | Vorderansicht des Motivs. | IMAGE | Ja | - |
| `image_left` | Linke Ansicht des Motivs. Optional. | IMAGE | Nein | - |
| `image_right` | Rechte Ansicht des Motivs. Optional. | IMAGE | Nein | - |
| `image_back` | Rückansicht des Motivs. Optional. | IMAGE | Nein | - |
| `face_count` | Ungefähre Zielanzahl der Flächen; das Ergebnis kann abweichen. (Standard: 500000) | INT | Ja | 1000 bis 2000000 |
| `generate_type` | Was der Node generiert. `"Geometry"` gibt ausschließlich ein untexturiertes Mesh als GLB zurück. | DYNAMIC_COMBO | Ja | `"Normal"`<br>`"Geometry"` |
| `seed` | Seed steuert, ob der Node erneut ausgeführt werden soll; die Ergebnisse sind unabhängig vom Seed nicht deterministisch. (Standard: 42) | INT | Ja | 0 bis 2147483647 |

### "Normal" Eingaben

Diese Eingaben erscheinen, wenn `generate_type` auf `"Normal"` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | Auflösung der generierten Texturen. (Standard: `"4k"`) | COMBO | Ja | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Generiert Material-Maps für physikalisch basiertes Rendering. (Standard: False) | BOOLEAN | Ja | True<br>False |
| `bake_lighting` | Beleuchtung und Schatten in die Textur backen. Aus behält flache Grundfarben bei, die in 3D-Anwendungen korrekt neu beleuchtet werden. (Standard: False) | BOOLEAN | Ja | True<br>False |

**Einschränkungen:**

* Jedes verbundene Bild muss an jeder Seite mindestens 128 Pixel groß sein.
* Bilder werden vor dem Hochladen auf höchstens 4900 Pixel an der langen Seite herunterskaliert.
* Das Verbinden eines der Parameter `image_left`, `image_right` oder `image_back` schaltet die Anfrage in den Multi-View-Modus.
* `face_count` ist nur ein ungefähres Ziel; der Dienst kann ein Mesh mit einer abweichenden Anzahl zurückgeben.
* Wenn `generate_type` auf `"Geometry"` gesetzt ist, wird nur die Ausgabe GLB befüllt; die OBJ- und Texturausgaben bleiben leer.

## Ausgaben

| Ausgabenname | Beschreibung | Datentyp |
|-------------|-------------|-----------|
| `GLB` | Das generierte Modell im GLB-Format. | FILE3DGLB |
| `OBJ` | Das generierte Modell im OBJ-Format mit seinen Texturen. Leer bei reinen Geometrieläufen. | FILE3DOBJ |
| `texture_image` | Die Grundfarbtextur. | IMAGE |
| `metallic` | Die Metallic-Map. | IMAGE |
| `normal` | Die Normal-Map. | IMAGE |
| `roughness` | Die Rauheits-Map. | IMAGE |

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36ImageToModelNode/de.md)

---
**Source fingerprint (SHA-256):** `0e256e70748dd22eeae7c89c2d9b3cfaf391631301d31d011913b27a5f5f2407`
