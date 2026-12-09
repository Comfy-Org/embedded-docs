# Ideogram 4.6 Snapback

Der Ideogram 4.6 Snapback-Node stellt die Pixel einer Bearbeitung wieder her, die durch den Bearbeitungsvorgang nicht verändert wurden, sodass unveränderte Bereiche bei wiederholten Bearbeitungen nicht abweichen. Geänderte Bereiche werden als unscharfe Differenz oberhalb von `change_threshold` erkannt und mit einer weichen Kante zurück in die Bearbeitung eingeblendet. Eine Bearbeitung, die in der auf Vielfache von 32 abgerundeten Referenzgröße erzeugt wurde, wird zunächst auf die Referenzgröße zurück skaliert; Bilder jeder anderen Größe werden unverändert durchgelassen.

## Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `image` | Die dekodierte Bearbeitung. | IMAGE | Ja | N/A |
| `reference` | Das Bild, das bearbeitet wird, also die erste Referenz der Bearbeitung. | IMAGE | Ja | N/A |
| `mask` | Bereiche, die stets die bearbeiteten Pixel behalten. | MASK | Nein | N/A |
| `change_threshold` | Mittlere RGB-Differenz auf der Skala 0 bis 255, gemessen nach der Unschärfe, ab der ein Pixel als geändert gilt (Standard: 15.0). Erweiterte Eingabe. | FLOAT | Ja | 0.0 bis 255.0 (Schritt: 0.5) |
| `blur` | Gaußsches Sigma in Pixeln des Differenzbildes, gemessen vor der Schwelle (Standard: 8.0). Erweiterte Eingabe. | FLOAT | Ja | 0.0 bis 64.0 (Schritt: 0.5) |
| `feather` | Breite in Pixeln der Überblendung von den geänderten Bereichen zurück zur Referenz (Standard: 60.0). Erweiterte Eingabe. | FLOAT | Ja | 0.0 bis 512.0 (Schritt: 1.0) |
| `shade_match` | Verschiebt die Farben der Bearbeitung, um sie direkt außerhalb der geänderten Bereiche an die Referenz anzupassen (Standard: True). Erweiterte Eingabe. | BOOLEAN | Ja | True<br>False |

## Ausgaben

| Ausgabenamen | Beschreibung | Datentyp |
|-------------|-------------|-----------|
| `image` | Das bearbeitete Bild mit den aus der Referenz wiederhergestellten unveränderten Pixeln. | IMAGE |

## Einschränkungen und Limitierungen

- Wenn kein Pixel die Schwelle überschreitet und keine Maske verbunden ist, wird die Referenz unverändert zurückgegeben.
- Der Farbabgleich benötigt mehr als 50 Pixel im Ring um die geänderten Bereiche; kleinere Änderungsbereiche werden ohne die Farbverschiebung eingeblendet.
- Das erste Bild des Referenz-Stapels wird für jedes Bild im Stapel verwendet, und Masken werden nach Index zugeordnet, wobei die letzte Maske für zusätzliche Bilder wiederverwendet wird.

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46Snapback/de.md)

---
**Source fingerprint (SHA-256):** `26aea1d416009557e88680fb8e3f1c6ec8f0851f046a98f6b0aff0e54c895cd8`
