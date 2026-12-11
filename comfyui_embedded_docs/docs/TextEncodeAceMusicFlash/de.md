# ACE Music Flash Generate Music

Wandelt eine Beschreibung und Liedtexte in eine Audio-Conditioning für das ACE Music v1 Flash-Modell um, erzeugt Musik-Token aus dem Text und meldet, wie viele Sekunden Audio diese Token abdecken. Das Conditioning und die zurückgegebene Länge fließen in den Sampling-Pfad ein: Verbinden Sie `seconds` mit Empty ACE Music Flash Latent Audio, damit der leere Latent der erzeugten Musik entspricht.

## Eingaben

Die Auswahl eines `plan_mode` bestimmt, ob der Arrangement-Plan hier vom Modell geschrieben oder aus dem von Ihnen bereitgestellten Text übernommen wird.

### Gemeinsame Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `plan_mode` | Wie der YAML-Plan erzeugt wird: `generate` fordert das Sprachmodell auf, einen Plan zu schreiben, `use supplied plan` übernimmt stattdessen den Plan, den Sie eingeben oder verbinden. | DYNAMIC_COMBO | Nein | `"generate"`<br>`"use supplied plan"` |
| `clip` | Das ACE Music Flash CLIP-Modell, das die Beschreibung, die Liedtexte und die Partitur tokenisiert und die erzeugten Musik-Token codiert. | CLIP | Ja | N/A |
| `caption` | Beschreibung der zu erzeugenden Musik, zum Beispiel Genre, Stimmung, Instrumente und Tempo. Unterstützt mehrzeilige Eingaben und dynamische Prompts. | STRING | Ja | Beliebiger Text |
| `lyrics` | Die zu singenden Liedtexte. Unterstützt mehrzeilige Eingaben und dynamische Prompts. | STRING | Ja | Beliebiger Text |
| `duration` | Maximale Dauer in Sekunden. Der Song kann früher enden (Standard: 30). | FLOAT | Ja | 0.08 bis 600 (Schritt 0.04) |
| `seed` | Der Zufalls-Seed, der die Generierung steuert (Standard: 0). | INT | Ja | 0 bis 18446744073709551615 |
| `use_abc` | Erzeugt hier eine Partitur, wenn die ABC-Eingabe leer ist (Standard: False). Erweiterte Einstellung. | BOOLEAN | Ja | True<br>False |
| `abc` | Verbinden Sie Generate ABC, fügen Sie eine Partitur ein oder lassen Sie das Feld für Musik ohne Partitur leer (Standard: leer). | STRING | Nein | Mehrzeiliger Text |
| `music_temperature` | Sampling-Temperatur für die Musikphase. Niedrigere Werte liefern vorhersehbarere Musik (Standard: 1.0). Optionale erweiterte Einstellung. | FLOAT | Nein | 0.05 bis 2.0 (Schritt 0.05) |
| `music_top_k` | Anzahl der Token mit höchster Wahrscheinlichkeit, die von der Musikphase beibehalten werden (Standard: 100). Optionale erweiterte Einstellung. | INT | Nein | 1 bis 1000 |
| `music_top_p` | Nukleus-Sampling-Wahrscheinlichkeit für die Musikphase (Standard: 0.95). Optionale erweiterte Einstellung. | FLOAT | Nein | 0.01 bis 1.0 (Schritt 0.01) |
| `music_repetition_penalty` | Wiederholungsstrafe, die von der Musikphase angewendet wird (Standard: 1.2). Optionale erweiterte Einstellung. | FLOAT | Nein | 1.0 bis 2.0 (Schritt 0.005) |
| `music_penalty_window` | Anzahl der kürzlich verwendeten Token, die in der Musikphase auf Wiederholung geprüft werden (Standard: 50). Null deaktiviert die Strafe. Optionale erweiterte Einstellung. | INT | Nein | 0 bis 100 |
| `abc_temperature` | Sampling-Temperatur für die Partiturphase, verwendet, wenn hier eine Partitur erzeugt wird (Standard: 0.7). Optionale erweiterte Einstellung. | FLOAT | Nein | 0.05 bis 2.0 (Schritt 0.05) |
| `abc_top_k` | Anzahl der Token mit höchster Wahrscheinlichkeit, die von der Partiturphase beibehalten werden (Standard: 30). Optionale erweiterte Einstellung. | INT | Nein | 1 bis 1000 |
| `abc_top_p` | Nukleus-Sampling-Wahrscheinlichkeit für die Partiturphase (Standard: 0.9). Optionale erweiterte Einstellung. | FLOAT | Nein | 0.01 bis 1.0 (Schritt 0.01) |
| `abc_repetition_penalty` | Wiederholungsstrafe, die von der Partiturphase angewendet wird (Standard: 1.005). Optionale erweiterte Einstellung. | FLOAT | Nein | 1.0 bis 2.0 (Schritt 0.005) |
| `abc_penalty_window` | Anzahl der kürzlich verwendeten Token, die in der Partiturphase auf Wiederholung geprüft werden (Standard: 100). Null deaktiviert die Strafe. Optionale erweiterte Einstellung. | INT | Nein | 0 bis 100 |
| `loop_depth` | Anzahl der Durchläufe durch die gemeinsam genutzten Schichten des Sprachmodells für jedes erzeugte Token (Standard: 2). Optionale erweiterte Einstellung. | INT | Nein | 1 bis 20 |

### Generate Plan Eingaben

Diese Eingaben erscheinen, wenn `plan_mode` auf `generate` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `plan_temperature` | Sampling-Temperatur für die Planphase (Standard: 1.0). | FLOAT | Nein | 0.05 bis 2.0 (Schritt 0.05) |
| `plan_top_k` | Anzahl der Token mit höchster Wahrscheinlichkeit, die von der Planphase beibehalten werden (Standard: 30). | INT | Nein | 1 bis 1000 |
| `plan_top_p` | Nukleus-Sampling-Wahrscheinlichkeit für die Planphase (Standard: 0.9). | FLOAT | Nein | 0.01 bis 1.0 (Schritt 0.01) |
| `plan_repetition_penalty` | Wiederholungsstrafe, die von der Planphase angewendet wird (Standard: 1.0). | FLOAT | Nein | 1.0 bis 2.0 (Schritt 0.005) |
| `plan_penalty_window` | Anzahl der kürzlich verwendeten Token, die in der Planphase auf Wiederholung geprüft werden (Standard: 0). Null deaktiviert die Strafe. | INT | Nein | 0 bis 100 |

### Use Supplied Plan Eingaben

Diese Eingaben erscheinen, wenn `plan_mode` auf `use supplied plan` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `plan` | Der zu verwendende YAML-Plan. Schreiben Sie einen Plan, verbinden Sie die Ausgabe `plan` von ACE Music Flash Generate ABC oder lassen Sie das Feld leer (Standard: leer). | STRING | Nein | Mehrzeiliger Text |

## Ausgaben

| Ausgabenamen | Beschreibung | Datentyp |
|-------------|-------------|-----------|
| `CONDITIONING` | Das Audio-Conditioning, das die erzeugten Musik-Token für das Modell enthält. | CONDITIONING |
| `seconds` | Länge der erzeugten Musik in Sekunden, berechnet aus der Anzahl der erzeugten Audio-Codes. | FLOAT |

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextEncodeAceMusicFlash/de.md)

---
**Source fingerprint (SHA-256):** `b72934d8d9dd08caa3164eaf55f7fa5ada32a63153797709b2530b9683d62b47`
