# Meshy: Bild zu Modell (Intelligente Topologie)

Dieser Node erzeugt aus einem Referenzbild ein spielfertiges Mesh mit einer Zielanzahl an Flächen: Dreiecke mit Meshy T2.5 sowie Quads oder Dreiecke mit Meshy T3 Preview. Die Topologie wird direkt mit der angeforderten Polygonanzahl aufgebaut, anstatt sie im Nachhinein zu dezimieren, sodass das Ergebnis ohne einen separaten Retopology-Durchgang für eine Game-Engine bereit ist. Quads bleiben in der FBX-Ausgabe erhalten; das GLB wird trianguliert.

## Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `Modell` | Modellauswahl. `"meshy-t2.5"` erstellt ein Dreiecks-Mesh; `"meshy-t3-preview"` erstellt Quads oder Dreiecke. Bei Auswahl eines Modells werden die zugehörigen Eingaben unten angezeigt. | DYNAMIC_COMBO | Ja | `"meshy-t2.5"`<br>`"meshy-t3-preview"` |
| `Bild` | Das Referenzbild, aus dem das Modell generiert wird. | IMAGE | Ja | - |
| `Ziel-Polycount` | Ungefähre Anzahl der Flächen im generierten Mesh. Standard: 15000. | INT | Ja | 100 bis 30000 |
| `Textur anwenden` | Legt fest, ob Texturen generiert werden. `"false"` überspringt die Texturierungsphase und liefert ein untexturiertes Mesh. | DYNAMIC_COMBO | Ja | `"true"`<br>`"false"` |
| `enable_pbr` | Generiert PBR-Maps (Metallic, Roughness, Normal) zusätzlich zur Basisfarbe. Diese Eingabe ist nur verfügbar, wenn `should_texture` auf `"true"` gesetzt ist. Standard: `False`. | BOOLEAN | Nein | - |
| `texture_prompt` | Text-Prompt zur Steuerung des Texturierungsprozesses. Maximal 800 Zeichen. Kann nicht gleichzeitig mit `texture_image` verwendet werden. Diese Eingabe ist nur verfügbar, wenn `should_texture` auf `"true"` gesetzt ist. Standard: `""` (leerer String). | STRING | Nein | 1 bis 800 Zeichen |
| `texture_image` | Referenzbild für den Texturierungsprozess. Es darf nur eine der beiden Eingaben `texture_image` oder `texture_prompt` gleichzeitig verwendet werden. Diese Eingabe ist nur verfügbar, wenn `should_texture` auf `"true"` gesetzt ist. | IMAGE | Nein | - |
| `texture_resolution` | Texturauflösung. Höhere Auflösungen erfassen mehr Oberflächendetails. Diese Eingabe ist nur verfügbar, wenn `should_texture` auf `"true"` gesetzt ist. | COMBO | Nein | `"2k"`<br>`"4k"`<br>`"8k"` |
| `Pose-Modus` | Die Pose des generierten Charakters. Ein leerer String fordert keine bestimmte Pose an. Dies ist eine erweiterte Einstellung. Standard: `""` (leerer String). | COMBO | Ja | `""`<br>`"A-pose"`<br>`"T-pose"` |
| `Seed` | Der Seed steuert, ob der Node erneut ausgeführt werden soll; die Ergebnisse sind unabhängig vom Seed nicht deterministisch. Standard: 42. | INT | Ja | 0 bis 2147483647 |

### meshy-t3-preview Eingaben

Verfügbar, wenn `model` auf `"meshy-t3-preview"` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `topology` | Topologie des generierten Meshes. Quads bleiben in der FBX-Ausgabe erhalten; die GLB wird trianguliert. Bei `"quad"` ist `target_polycount` auf 100 bis 15.000 begrenzt. Standard: `"quad"`. | COMBO | Ja | `"quad"`<br>`"triangle"` |

**Hinweis:** Die Eingaben `enable_pbr`, `texture_prompt`, `texture_image` und `texture_resolution` sind nur verfügbar, wenn `should_texture` auf `"true"` gesetzt ist.

**Einschränkungen:**

* `target_polycount` ist die Anzahl der Flächen, aus denen das Mesh aufgebaut wird, und kein Limit, das nach der Generierung angewendet wird.
* Wenn `should_texture` auf `"true"` gesetzt ist, können `texture_prompt` und `texture_image` nicht gleichzeitig verwendet werden. Werden beide angegeben, löst der Node einen Fehler aus.
* `texture_prompt` hat eine maximale Länge von 800 Zeichen.

## Ausgaben

| Ausgabenname | Beschreibung | Datentyp |
|-------------|-------------|-----------|
| `meshy_task_id` | Die eindeutige Kennung der Meshy-API-Aufgabe. | MESHY_TASK_ID, STRING |
| `GLB` | Das generierte 3D-Modell im GLB-Format. | FILE3DGLB |
| `FBX` | Das generierte 3D-Modell im FBX-Format. | FILE3DFBX |

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyImageToModelSmartTopologyNode/de.md)

---
**Source fingerprint (SHA-256):** `531e634e3604c1eee7b869107900a7fb3ec1742b44de0311e6c827e1699ac5df`
