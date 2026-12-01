# ByteDance Seed Audio 1.5 Stem Separation

Teilen Sie Audio mit ByteDance Seed Audio 1.5 in eine Gesangsspur, eine Soundeffektspur und eine Musikspur auf. Am besten funktioniert es bei Dialogen, Filmen und Videos; Lieder werden vom Inhaltsfilter von ByteDance häufig abgelehnt.

## Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `audio` | Zu trennendes Audio, 2 Sekunden bis 6 Minuten. Bei einer Mehrkanal-Eingabe wird nur der erste Kanal verwendet. | AUDIO | Ja | 2 Sekunden bis 6 Minuten |
| `seed` | Der Seed steuert, ob der Node erneut ausgeführt werden soll; die Ergebnisse sind unabhängig vom Seed nicht deterministisch. (Standard: 42) | INT | Ja | 0 bis 2147483647 |

**Einschränkungen:**

* Das Audio muss zwischen 2 Sekunden und 6 Minuten lang sein.
* Mehrkanal-Audio wird vor dem Hochladen auf seinen ersten Kanal heruntergemischt.
* Der Node bricht mit einem Fehler ab, wenn der Dienst weniger als drei Spuren zurückgibt; dies geschieht, wenn der Inhaltsfilter die Eingabe ablehnt, beispielsweise bei vielen Liedern.

## Ausgaben

| Ausgabenname | Beschreibung | Datentyp |
|-------------|-------------|-----------|
| `vocals` | Die isolierte Vocal-Spur (Sprache oder Gesang). | AUDIO |
| `effects` | Die isolierte Soundeffektspur. | AUDIO |
| `music` | Die isolierte Hintergrundmusikspur. | AUDIO |

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15StemSeparation/de.md)

---
**Source fingerprint (SHA-256):** `c07d4f3e6331bc6ae3ed6eaf1f34c9dba83031bda979ddf3b9f9cef40372fb26`
