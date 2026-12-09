# Ideogram 4 Scheduler

Der Node Ideogram 4 Scheduler erzeugt eine Sequenz von Sigma-Werten (Rauschpegeln) für den Diffusions-Samplingprozess auf Grundlage des Referenzzeitplans von Ideogram 4. Er erstellt einen benutzerdefinierten Rausch-Zeitplan, der sich an die Bildabmessungen anpasst und durch statistische Parameter fein abgestimmt werden kann.

## Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `steps` | Die Anzahl der Sampling-Schritte, für die der Zeitplan generiert wird (Standard: 20). Die Ausgabe enthält `steps + 1` Sigma-Werte. Für Ideogram 4.6 12 verwenden. | INT | Ja | 1 bis 200 |
| `width` | Die Breite des Bildes in Pixeln (Standard: 1024). Die Auflösung relativ zu einer 512×512-Referenz verschiebt den Rausch-Zeitplan. | INT | Ja | 256 bis 8192 (Schritt: 16) |
| `height` | Die Höhe des Bildes in Pixeln (Standard: 1024). Die Auflösung relativ zu einer 512×512-Referenz verschiebt den Rausch-Zeitplan. | INT | Ja | 256 bis 8192 (Schritt: 16) |
| `mu` | Der Mittelwertparameter der logit-normalen Verteilung, der den zentralen Rauschpegel steuert (Standard: 0.0). Für Ideogram 4.6 1.25 verwenden. | FLOAT | Ja | -10.0 bis 10.0 (Schritt: 0.05) |
| `std` | Der Standardabweichungsparameter der logit-normalen Verteilung, der die Streuung der Rauschpegel steuert (Standard: 1.75). Für Ideogram 4.6 2.25 verwenden. | FLOAT | Ja | 0.1 bis 5.0 (Schritt: 0.05) |
| `alpha` | Auflösungsverschiebung des Zeitplan-Mittelwerts, angewendet als `mu + alpha * log((width × height) / (512 × 512))` (Standard: 0.5). Für Ideogram 4.6 0.25 verwenden. | FLOAT | Nein | 0.0 bis 2.0 (Schritt: 0.05) |

Hinweis: Der Zeitplan wird aus einer logit-normalen Verteilung über die Referenzzeit abgeleitet. Der Auflösungsterm `alpha * log((width × height) / (512 × 512))` wird zu `mu` addiert, sodass größere oder kleinere Bilder den Zeitplan relativ zu einer 512×512-Referenz bei gleichem `mu`-Wert verschieben. Ideogram 4 ist der Referenzzeitplan; für Ideogram 4.6 `steps` 12, `mu` 1.25, `std` 2.25 und `alpha` 0.25 verwenden.

## Ausgaben

| Ausgabename | Beschreibung | Datentyp |
|-------------|-------------|-----------|
| `SIGMAS` | Ein Tensor aus Sigma-Werten, der den Rausch-Zeitplan darstellt, mit einer Länge gleich `steps + 1`. Die Werte fallen von hohem Rauschen zu niedrigem Rauschen ab, wobei der endgültige Wert für vollständige Entrauschung auf 0.0 gesetzt ist. | SIGMAS |

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram4Scheduler/de.md)

---
**Source fingerprint (SHA-256):** `6a1a770ca8c23c5ac2e01c88a64d677a7fe127e57a24de9edf4853318efa8c51`
