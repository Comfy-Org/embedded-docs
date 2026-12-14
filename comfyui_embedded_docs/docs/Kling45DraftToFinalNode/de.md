# Kling 4.5 Draft to Final

Rendert einen Kling 4.5 480p-Entwurf als dasselbe Video in 1080p mit denselben Aufnahmen, derselben Bewegung und demselben Audio. Geben Sie die `draft_id`-Ausgabe eines Kling 4.5 Text to Video- oder Image to Video-Laufs mit 480p oder eine eingefügte Entwurfs-ID an. Jeder Lauf wird erneut zum 1080p-Tarif für die Länge des Entwurfs abgerechnet.

## Eingaben

### Gemeinsame Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `model` | Modellauswahl. `"kling-4.5-preview"` finalisiert Entwürfe mit 1080p. Bei Auswahl eines Modells werden die zugehörigen Eingaben unten angezeigt. | DYNAMIC_COMBO | Ja | `"kling-4.5-preview"` |

### kling-4.5-preview Eingaben

Diese Eingaben erscheinen, wenn `model` auf `"kling-4.5-preview"` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `draft_id` | Die `draft_id`-Ausgabe eines Kling 4.5 Text to Video- oder Image to Video-Laufs mit 480p oder eine eingefügte Entwurfs-ID. Legen Sie die Seed-Steuerung dieses Nodes vor dem Generieren des Entwurfs auf fest; eine Änderung der Steuerung danach stellt den überprüften Seed nicht wieder her, sodass der nächste Lauf einen neuen Entwurf generiert, anstatt den überprüften wiederzuverwenden. Ein Entwurf kann 14 Tage lang finalisiert werden. Standard: leerer String. | STRING | Ja | - |
| `resolution` | Auflösung des gerenderten finalen Videos. Kling 4.5 Draft to Final rendert ausschließlich 1080p. | COMBO | Ja | `"1080p"` |

**Einschränkungen und Verhalten:**

* Die `draft_id` muss eine nicht leere Zeichenkette sein.
* Ein Entwurf kann 14 Tage nach seiner Erstellung finalisiert werden.

## Ausgaben

| Ausgabenname | Beschreibung | Datentyp |
|-------------|-------------|-----------|
| `video` | Das generierte Video, das nach Abschluss der Aufgabe vom Anbieter heruntergeladen wird. | VIDEO |

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45DraftToFinalNode/de.md)

---
**Source fingerprint (SHA-256):** `3b717e33919589b86b6da0ce1d31e932a4bca1b87c6b5c161ad786dcbac594e2`
