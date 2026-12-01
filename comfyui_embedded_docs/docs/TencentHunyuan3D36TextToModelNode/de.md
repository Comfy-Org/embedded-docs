# Hy3D 3.6: Text to Model

Erzeugen Sie ein texturiertes 3D-Modell aus einer Textaufforderung mit Hunyuan3D 3.6 (Hy3D 3.6). Wählen Sie einen Stil und ein Flächenbudget und geben Sie optional ein untexturiertes, rein geometrisches Mesh zurück.

## Eingaben

### Gemeinsame Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Textbeschreibung des zu generierenden Modells. Bis zu 1024 Zeichen. | STRING | Ja | 1 bis 1024 Zeichen |
| `style` | Stil des generierten Modells. `qinghuaci` ist Blau-Weiß-Porzellan. (Standard: `"none"`) | COMBO | Ja | `"none"`<br>`"cartoon"`<br>`"china_style"`<br>`"cyberpunk"`<br>`"qinghuaci"`<br>`"sculpture"` |
| `face_count` | Ungefähre Ziel-Flächenanzahl; das Ergebnis kann abweichen. (Standard: 500000) | INT | Ja | 1000 bis 2000000 |
| `generate_type` | Was der Node generiert. `"Geometry"` gibt nur ein untexturiertes Mesh als GLB zurück. | DYNAMIC_COMBO | Ja | `"Normal"`<br>`"Geometry"` |
| `seed` | Der Seed steuert, ob der Node erneut ausgeführt werden soll; die Ergebnisse sind unabhängig vom Seed nicht deterministisch. (Standard: 42) | INT | Ja | 0 bis 2147483647 |

### "Normal" Eingaben

Diese Eingaben erscheinen, wenn `generate_type` auf `"Normal"` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | Auflösung der generierten Texturen. (Standard: `"4k"`) | COMBO | Ja | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Physikalisch basierte Rendering-Materialkarten generieren. (Standard: False) | BOOLEAN | Ja | True<br>False |
| `bake_lighting` | Beleuchtung und Schatten in die Textur einbacken. Aus behält flache Grundfarben bei, die in 3D-Apps korrekt neu beleuchtet werden. (Standard: False) | BOOLEAN | Ja | True<br>False |

**Einschränkungen:**

* Der Prompt muss mindestens 1 Zeichen und höchstens 1024 Zeichen enthalten.
* `face_count` ist nur ein ungefähres Ziel; der Dienst kann ein Mesh mit einer abweichenden Anzahl zurückgeben.
* Bei `generate_type` auf `"Geometry"` wird nur die GLB-Ausgabe befüllt; die OBJ- und Textur-Ausgaben bleiben leer.

## Ausgaben

| Ausgabenname | Beschreibung | Datentyp |
|-------------|-------------|-----------|
| `GLB` | Das generierte Modell im GLB-Format. | FILE3DGLB |
| `OBJ` | Das generierte Modell im OBJ-Format mit seinen Texturen. Leer bei rein geometrischen Läufen. | FILE3DOBJ |
| `texture_image` | Die Grundfarbtextur. | IMAGE |
| `metallic` | Die Metallic-Map. | IMAGE |
| `normal` | Die Normal-Map. | IMAGE |
| `roughness` | Die Roughness-Map. | IMAGE |

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36TextToModelNode/de.md)

---
**Source fingerprint (SHA-256):** `491a89d621e01e1e7bbb3d3eeb68b4a92e97576878c67bebd572451c8efca081`
