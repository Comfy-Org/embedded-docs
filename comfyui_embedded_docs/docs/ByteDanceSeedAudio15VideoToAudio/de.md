# ByteDance Seed Audio 1.5 Video to Audio

Video mit ByteDance Seed Audio 1.5 vertonen: Sprache passend zum Bild, mit stimmiger Atmosphäre, Soundeffekten und Musik. Bis zu 6 Stimmen aus Clips klonen oder eine voreingestellte Stimme verwenden. Der Node gibt das Video mit seinem neuen Soundtrack, den Soundtrack allein und Untertitel zurück.

## Eingaben

### Gemeinsame Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `video` | Video zum Vertonen, 4 Sekunden bis 6 Minuten. Videos, die größer als 1920x1080 sind, werden herunterskaliert, und das Ausgabevideo behält diese Größe. | VIDEO | Ja | 4 Sekunden bis 6 Minuten |
| `prompt` | Die exakten Wörter zum Sprechen in Anführungszeichen schreiben; das Modell lehnt Prompts ohne gesprochene Wörter ab. Beschreiben Sie Stimmen, Emotionen und Geräusche außerhalb der Anführungszeichen und verweisen Sie auf Stimm-Clips als `@Audio1`, `@Audio2`, ... in Socket-Reihenfolge. Bei einem Video, in dem jemand spricht, schreiben Sie, was diese Person sagt; die Person behält ihre eigene Stimme. Das Audio ist so lang wie das Video. | STRING | Ja | - |
| `reference_mode` | Wie die Stimme konditioniert wird: `"text only"` beschreibt alles im Prompt, `"voice clips"` klont bis zu 6 Clips, und `"preset voice"` verwendet eine integrierte Stimme. | DYNAMIC_COMBO | Ja | `"text only"`<br>`"voice clips"`<br>`"preset voice"` |
| `pitch_rate` | Tonhöhenverschiebung in Halbtönen. (Standard: 0) | INT | Ja | -12 bis 12 |
| `seed` | Der Seed steuert, ob der Node erneut ausgeführt werden soll; die Ergebnisse sind unabhängig vom Seed nicht deterministisch. (Standard: 42) | INT | Ja | 0 bis 2147483647 |

### "voice clips" Eingaben

Diese Eingaben erscheinen, wenn `reference_mode` auf `"voice clips"` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `voices` | Zu klonende Stimmen, auf die im Prompt als `@Audio1`, `@Audio2`, ... in Socket-Reihenfolge verwiesen wird. Die ersten 30 Sekunden jedes Clips werden verwendet. | AUTOGROW | Ja | 1 bis 6 Clips |

### "preset voice" Eingaben

Diese Eingaben erscheinen, wenn `reference_mode` auf `"preset voice"` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `preset_voice` | Integrierte Stimme, die den Prompt vorliest. `@AudioN`-Tags werden in diesem Modus nicht als Referenzen verwendet. | COMBO | Ja | Integrierte voreingestellte Stimmen (erste Option standardmäßig ausgewählt) |

**Einschränkungen:**

* Das Video muss zwischen 4 Sekunden und 6 Minuten lang sein. Videos, die größer als 1920x1080 sind, werden vor dem Upload herunterskaliert, und das zurückgegebene Video behält diese kleinere Größe.
* Der Prompt muss die zu sprechenden Wörter enthalten, andernfalls meldet das Modell, dass keine Sprache gefunden wurde.
* Im Modus `"voice clips"` können bis zu 6 Clips verbunden werden, und nur die ersten 30 Sekunden jedes Clips werden verwendet.

## Ausgaben

| Ausgabename | Beschreibung | Datentyp |
|-------------|-------------|-----------|
| `VIDEO` | Das eingegebene Video mit dem generierten Soundtrack. | VIDEO |
| `AUDIO` | Der generierte Soundtrack allein: Sprache, Atmosphäre, Effekte und Musik. | AUDIO |
| `subtitles` | Untertitel für die generierte Sprache im SRT-Format. | STRING |

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15VideoToAudio/de.md)

---
**Source fingerprint (SHA-256):** `fa9fb32e9530172e9fc3521b2f32e895b1aa56ff958fcff83275038797bdeb31`
