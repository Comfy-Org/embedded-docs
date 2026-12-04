# LTX Video Compositing

LTX Video Compositing ist ein API-Node, der ein über Filmmaterial eingefügtes Element in die Aufnahme einblendet. Sie verbinden das grobe Komposit, bei dem das Element bereits über dem Hintergrundmaterial liegt, und LTX passt Licht und Farbe des Elements an die Aufnahme an, weicht die Kanten auf und fügt Kontaktschatten und Reflexionen hinzu. Die Ausgabe behält Größe, Bildrate, Bildanzahl und Audio des Eingabevideos bei.

## Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `video` | Das grobe Komposit: das Element, das bereits über dem Filmmaterial platziert ist. Muss mit 20 bis 60 Bildern pro Sekunde laufen, höchstens 20 Sekunden dauern und in beiden Ausrichtungen mindestens 448x256 und höchstens 3840x2176 groß sein. | VIDEO | Ja | — |
| `prompt` | Beschreiben Sie die fertige Aufnahme: das eingefügte Element und wo es sich befindet, woher das Licht kommt und welche Schatten oder Reflexionen Sie wünschen. Wenn Sie ein weiteres Objekt oder eine Position nennen, fügt LTX eines hinzu. Leer lassen, damit LTX das Komposit nah an der Eingabe hält. (Standard: leer) | STRING | Ja | Bis zu 5000 Zeichen |
| `seed` | Der Seed bestimmt, ob der Node erneut ausgeführt werden soll; die Ergebnisse sind unabhängig vom Seed nicht deterministisch. (Standard: 42) | INT | Ja | 0 bis 4294967295 |

**Hinweis:** Das Limit für die Bildanzahl hängt von der Auflösung des Eingabevideos ab: bis zu 1689 Bilder bei 1280x720 oder kleiner, 761 Bilder bei 1080p, 417 Bilder bei 1440p und 185 Bilder bei 4K. Ändern Sie die Zeitbasis oder kürzen Sie längere Clips, bevor Sie sie verbinden. Der `prompt` kann leer gelassen werden; LTX verlässt sich dann allein auf das Komposit.

## Ausgaben

| Ausgabenamen | Beschreibung | Datentyp |
|-------------|-------------|-----------|
| `video` | Das von der LTX API zurückgegebene kompositierte Video. Es entspricht in Größe, Bildrate und Bildanzahl der Eingabe und behält das Audio der Eingabe bei. | VIDEO |

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/LtxApiVideoCompositing/de.md)

---
**Source fingerprint (SHA-256):** `5989f4b297d2691e30d0adb80e304da9a14f0136760e422eb12c4ffef5fdf133`
