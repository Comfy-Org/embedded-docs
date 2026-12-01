# ByteDance Seed Audio 1.5

Erzeugen Sie Sprache, Mehrsprecher-Dialoge und Lieder mit Songtexten mit ByteDance Seed Audio 1.5 – zusammen mit Ambiente, Soundeffekten und Musik darum herum – aus einem einzigen Prompt. Klonen Sie bis zu 6 Stimmen aus Clips, verwenden Sie eine Preset-Stimme oder lassen Sie ein Charakterbild die Stimme auswählen. Bis zu 6 Minuten Audio pro Durchlauf.

## Eingaben

### Gemeinsame Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Wertebereich |
|-----------|--------------|----------|--------------|--------------|
| `prompt` | Schreiben Sie die exakten Wörter, die gesprochen oder gesungen werden sollen, in Anführungszeichen; das Modell lehnt Prompts ohne gesprochene Wörter ab, daher schlagen Prompts fehl, die nur Soundeffekte oder Musik enthalten. Beschreiben Sie Stimmen, Emotionen und Geräusche außerhalb der Anführungszeichen und verweisen Sie auf Sprachclips als `@Audio1`, `@Audio2`, ... in Socket-Reihenfolge. Für eine feste Länge verwenden Sie Zeitstempel wie `[0.0s:5.0s]` oder geben Sie an, was den Rest füllt, andernfalls kann das Modell zu plappern beginnen. Bis zu 6 Minuten. | STRING | Ja | Bis zu 6 Minuten Audio |
| `reference_mode` | Wie die Stimme konditioniert wird: `"text only"` beschreibt alles im Prompt, `"voice clips"` klont bis zu 6 Clips, `"preset voice"` verwendet eine integrierte Stimme und `"character image"` lässt das Modell eine Stimme auswählen, die zu einem Bild passt. | DYNAMIC_COMBO | Ja | `"text only"`<br>`"voice clips"`<br>`"preset voice"`<br>`"character image"` |
| `speech_rate` | Beschleunigt (positiv) oder verlangsamt (negativ) die fertige Sprache. (Standard: 0) | INT | Ja | -50 bis 100 |
| `pitch_rate` | Tonhöhenverschiebung in Halbtönen. (Standard: 0) | INT | Ja | -12 bis 12 |
| `seed` | Der Seed steuert, ob der Node erneut ausgeführt werden soll; die Ergebnisse sind unabhängig vom Seed nicht deterministisch. (Standard: 42) | INT | Ja | 0 bis 2147483647 |

### "voice clips" Eingaben

Diese Eingaben erscheinen, wenn `reference_mode` auf `"voice clips"` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Wertebereich |
|-----------|--------------|----------|--------------|--------------|
| `voices` | Zu klonende Stimmen, auf die im Prompt als `@Audio1`, `@Audio2`, ... in Socket-Reihenfolge verwiesen wird. Die ersten 30 Sekunden jedes Clips werden verwendet. | AUTOGROW | Ja | 1 bis 6 Clips |

### "preset voice" Eingaben

Diese Eingaben erscheinen, wenn `reference_mode` auf `"preset voice"` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Wertebereich |
|-----------|--------------|----------|--------------|--------------|
| `preset_voice` | Integrierte Stimme, die die zitierten Zeilen im Prompt liest. `@AudioN`-Tags werden in diesem Modus nicht als Referenzen verwendet. | COMBO | Ja | Integrierte Preset-Stimmen (erste Option standardmäßig ausgewählt) |

### "character image" Eingaben

Diese Eingaben erscheinen, wenn `reference_mode` auf `"character image"` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Wertebereich |
|-----------|--------------|----------|--------------|--------------|
| `image` | Ein Charakterbild; das Modell wählt eine Stimme, die dazu passt. | IMAGE | Ja | - |

**Einschränkungen:**

* Der Prompt muss die zu sprechenden Wörter enthalten. Ein Prompt, der nur Soundeffekte oder Musik enthält, wird vom Modell abgelehnt.
* Im Modus `"voice clips"` werden Clips in Socket-Reihenfolge zugewiesen und im Prompt als `@Audio1`, `@Audio2`, ... referenziert. Nur die ersten 30 Sekunden jedes Clips werden verwendet, und es können bis zu 6 Clips verbunden werden.
* Im Modus `"character image"` verbinden Sie genau ein Bild; es ersetzt Sprachclips und Preset-Stimmen.

## Ausgaben

| Ausgabenname | Beschreibung | Datentyp |
|--------------|--------------|----------|
| `AUDIO` | Das generierte Audio: Sprache, Dialog oder ein Lied mit seinem Ambiente, Effekten und Musik. | AUDIO |
| `subtitles` | Untertitel für den gesprochenen Inhalt im SRT-Format. | STRING |

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15/de.md)

---
**Source fingerprint (SHA-256):** `3cbe87fb660a04bb9054daecda03793b8379762c82fa434cdaf8bc286d80aaca`
