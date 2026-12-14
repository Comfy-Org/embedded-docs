# Meshy: Text zu Modell (Intelligente Topologie)

Dieser Node erzeugt aus einem Text-Prompt ein spielbereites Mesh mit einer Zielanzahl an Flächen: Dreiecke mit Meshy T2.5 sowie Quads oder Dreiecke mit Meshy T3 Preview. Die Topologie wird mit der angeforderten Polygonanzahl aufgebaut, anstatt nachträglich dezimiert zu werden, sodass das Ergebnis ohne einen separaten Retopologie-Durchgang für eine Game-Engine bereit ist. Quads bleiben in der FBX-Ausgabe erhalten; das GLB wird trianguliert.

## Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `Modell` | Modellauswahl. `"meshy-t2.5"` erstellt ein Dreiecks-Mesh; `"meshy-t3-preview"` erstellt Quads oder Dreiecke. Die Auswahl eines Modells blendet dessen Eingaben unten ein. | DYNAMIC_COMBO | Ja | `"meshy-t2.5"`<br>`"meshy-t3-preview"` |
| `Prompt` | Die Textbeschreibung des zu generierenden 3D-Modells. | STRING | Ja | 1 bis 800 Zeichen |
| `Ziel-Polycount` | Ungefähre Anzahl der Flächen im generierten Mesh. Standard: 15000. | INT | Ja | 100 bis 30000 |
| `Pose-Modus` | Die Pose des generierten Charakters. Ein leerer String bedeutet, dass keine bestimmte Pose angefordert wird. Dies ist eine erweiterte Einstellung. Standard: `""` (leerer String). | COMBO | Ja | `""`<br>`"A-pose"`<br>`"T-pose"` |
| `Seed` | Der Seed steuert, ob der Node erneut ausgeführt werden soll; die Ergebnisse sind unabhängig vom Seed nicht deterministisch. Standard: 42. | INT | Ja | 0 bis 2147483647 |

### meshy-t3-preview Eingaben

Verfügbar, wenn `model` auf `"meshy-t3-preview"` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `topology` | Topologie des generierten Meshes. Quads bleiben in der FBX-Ausgabe erhalten; das GLB wird trianguliert. Bei `"quad"` ist `target_polycount` auf 100 bis 15.000 begrenzt. Standard: `"quad"`. | COMBO | Ja | `"quad"`<br>`"triangle"` |

**Einschränkungen:**

* Der Prompt muss zwischen 1 und 800 Zeichen lang sein.
* `target_polycount` ist die Anzahl der Flächen, aus denen das Mesh aufgebaut wird, und kein Limit, das nach der Generierung angewendet wird.

## Ausgaben

| Ausgabename | Beschreibung | Datentyp |
|-------------|-------------|-----------|
| `meshy_task_id` | Die eindeutige Kennung der Meshy-API-Aufgabe. | MESHY_TASK_ID, STRING |
| `GLB` | Das generierte 3D-Modell im GLB-Format. | FILE3DGLB |
| `FBX` | Das generierte 3D-Modell im FBX-Format. | FILE3DFBX |

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyTextToModelSmartTopologyNode/de.md)

---
**Source fingerprint (SHA-256):** `3095a4eb4c4a63228dabf15d82b4aa59344e01391dc1d9646528dfe15f269698`
