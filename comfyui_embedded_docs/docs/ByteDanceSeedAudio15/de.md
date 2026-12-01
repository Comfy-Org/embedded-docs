# ByteDance Seed Audio 1.5

Erzeugen Sie mit ByteDance Seed Audio 1.5 Sprache, Mehrsprecher-Dialoge und Lieder mit Gesangstexten sowie die dazugehörigen Umgebungsgeräusche, Soundeffekte und Musik aus einem einzigen Prompt. Klonen Sie bis zu 6 Stimmen aus Clips, verwenden Sie eine Preset-Stimme oder lassen Sie ein Charakterbild die Stimme auswählen. Bis zu 6 Minuten Audio pro Durchlauf.

## Eingaben

### Gemeinsame Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Schreiben Sie die genauen Wörter, die gesprochen oder gesungen werden sollen, in Anführungszeichen; das Modell lehnt Prompts ohne gesprochene Wörter ab, daher schlagen Prompts mit nur Soundeffekten oder Musik fehl. Beschreiben Sie Stimmen, Emotionen und Geräusche außerhalb der Anführungszeichen und verweisen Sie auf Stimmclips als `@Audio1`, `@Audio2`, ... in Socket-Reihenfolge. Für eine feste Länge verwenden Sie Zeitstempel wie `[0.0s:5.0s]` oder geben Sie an, was den Rest füllt; andernfalls kann das Modell unkontrolliert plappern. Bis zu 6 Minuten. | STRING | Ja | 1 bis 6 Minuten |
| `reference_mode` | Wie die Stimme konditioniert wird: `"text only"` beschreibt alles im Prompt, `"voice clips"` klont bis zu 6 Clips, `"preset voice"` verwendet eine integrierte Stimme und `"character image"` lässt das Modell eine Stimme auswählen, die zu einem Bild passt. | DYNAMIC_COMBO | Ja | `"text only"`<br>`"voice clips"`<br>`"preset voice"`<br>`"character image"` |
| `speech_rate` | Beschleunigt (positiv) oder verlangsamt (negativ) die fertige Sprache. (Standard: 0) | INT | Ja | -50 bis 100 |
| `pitch_rate` | Tonhöhenverschiebung in Halbtönen. (Standard: 0) | INT | Ja | -12 bis 12 |
| `seed` | Der Seed steuert, ob der Node erneut ausgeführt werden soll; die Ergebnisse sind unabhängig vom Seed nicht deterministisch. (Standard: 42) | INT | Ja | 0 bis 2147483647 |

### "voice clips" Eingaben

Diese Eingaben erscheinen, wenn `reference_mode` auf `"voice clips"` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `voices` | Zu klonende Stimmen, die im Prompt in Socket-Reihenfolge als `@Audio1`, `@Audio2`, ... referenziert werden. Die ersten 30 Sekunden jedes Clips werden verwendet. | AUTOGROW | Ja | 1 bis 6 Clips |

### "preset voice" Eingaben

Diese Eingaben erscheinen, wenn `reference_mode` auf `"preset voice"` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `preset_voice` | Integrierte Stimme, die den Prompt vorliest. Der gesamte Prompt wird in dieser Stimme gesprochen, und `@AudioN`-Tags werden nicht als Referenzen verwendet. | COMBO | Ja | Integrierte Preset-Stimmen (standardmäßig ist die erste Option ausgewählt) |

### "character image" Eingaben

Diese Eingaben erscheinen, wenn `reference_mode` auf `"character image"` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `image` | Ein Charakterbild; das Modell wählt eine dazu passende Stimme. | IMAGE | Ja | - |

**Einschränkungen:**

* Der Prompt muss die zu sprechenden Wörter enthalten. Ein Prompt mit nur Soundeffekten oder Musik wird vom Modell abgelehnt.
* Im Modus `"voice clips"` werden Clips in Socket-Reihenfolge zugewiesen und im Prompt als `@Audio1`, `@Audio2`, ... referenziert. Es werden nur die ersten 30 Sekunden jedes Clips verwendet, und es können bis zu 6 Clips verbunden werden.
* Im Modus `"character image"` verbinden Sie genau ein Bild; es ersetzt Stimmclips und Preset-Stimmen.

## Ausgaben

| Ausgabename | Beschreibung | Datentyp |
|-------------|-------------|-----------|
| `AUDIO` | Das generierte Audio: Sprache, Dialog oder ein Lied mit seinen Umgebungsgeräuschen, Effekten und Musik. | AUDIO |
| `subtitles` | Untertitel für den gesprochenen Inhalt im SRT-Format. | STRING |

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15/de.md)

---
**Source fingerprint (SHA-256):** `3cbe87fb660a04bb9054daecda03793b8379762c82fa434cdaf8bc286d80aaca`
