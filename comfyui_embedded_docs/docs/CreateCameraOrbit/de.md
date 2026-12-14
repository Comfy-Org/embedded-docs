# Kameraorbit erstellen

Erzeugt ein Kamera-Rig um das Ziel der ersten Kamera: standardmäßig einen Drehteller, eine geneigte Schwenkbewegung, wenn `pitch` gesetzt ist, und optional Ansichten senkrecht nach unten und oben. Verbinden Sie ein Mesh anstelle einer Kamera, um eine Frontkamera zu umkreisen, die es einrahmt. Render Mesh rendert ein Bild pro Kamera, und Bake Texture From Views projiziert diese zurück auf das Mesh.

## Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
| --- | --- | --- | --- | --- |
| `camera_info` | Erste Kamera der Umkreisung. Eine Kameraliste umkreist jede Kamera darin. Bei einem Mesh wird mit einer Frontkamera begonnen, die es einrahmt. | LOAD3D_CAMERA / MESH | Ja | - |
| `Anzahl` | Kameras, gleichmäßig entlang des Schwenks verteilt. Standard: 4. | INT | Ja | 1 bis 64 |
| `Yaw` | Gesamtdrehung um das Ziel in Yaw-Richtung von Create Camera Info. Vollständige Drehungen enden einen Schritt vor der ersten Kamera; andere Schwenks enden bei der letzten Kamera. Standard: 360.0. | FLOAT | Ja | -720.0 bis 720.0 (Schritt: 1.0) |
| `Pitch` | Gesamtneigung über das Ziel hinweg; positive Werte steigen wie bei Pitch von Create Camera Info; über 90 hinaus ziehen die Kameras über die Oberseite. Vollständige Drehungen bilden wie `yaw` eine Schleife. Standard: 0.0. | FLOAT | Ja | -720.0 bis 720.0 (Schritt: 1.0) |
| `Pole` | Ansichten direkt nach unten und/oder oben auf das Ziel, die nach der Umkreisung hinzugefügt werden. Ihre Bildoberseite zeigt von der Eingabekamera weg. Standard: `"none"`. | DYNAMIC_COMBO | Ja | `"none"`<br>`"top"`<br>`"bottom"`<br>`"top and bottom"`<br>`"tilted top and bottom"` |
| `start_yaw` | Drehung von der Eingabekamera zur ersten Kamera der Umkreisung in Yaw-Richtung von Create Camera Info. Standard: 0.0. | FLOAT | Nein | -360.0 bis 360.0 (Schritt: 1.0) |
| `start_pitch` | Neigung von der Eingabekamera zur ersten Kamera der Umkreisung; positive Werte steigen wie bei Pitch von Create Camera Info. Standard: 0.0. | FLOAT | Nein | -360.0 bis 360.0 (Schritt: 1.0) |

### Eingaben für "tilted top and bottom"

Verfügbar, wenn `poles` auf `"tilted top and bottom"` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
| --- | --- | --- | --- | --- |
| `tilt` | Grad, um die das Paar von senkrecht nach unten und oben abweicht: die obere Ansicht zur Eingabekamera hin, die untere von ihr weg. Standard: 45.0. | FLOAT | Ja | -90.0 bis 90.0 (Schritt: 1.0) |

## Ausgaben

| Ausgabenname | Beschreibung | Datentyp |
| --- | --- | --- |
| `camera_info` | Die Kameraliste des Rigs, in Reihenfolge der Umkreisung gefolgt von den Polansichten. | LOAD3D_CAMERA |

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/CreateCameraOrbit/de.md)

---
**Source fingerprint (SHA-256):** `dd0b8c0fc325665a32b6e13371aabc18f4225c6ce488a84442798fc99c3ba62d`
