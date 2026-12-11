# ACE Music Flash Generate Music

Wandelt eine Caption und Liedtexte in Audio-Conditioning für das ACE Music v1 Flash-Modell um, generiert Musik-Tokens aus dem Text und meldet, wie viele Sekunden Audio diese Tokens abdecken. Das Conditioning und die zurückgegebene Länge fließen in den Sampling-Pfad ein: Verbinden Sie `seconds` mit Empty ACE Music Flash Latent Audio, damit das leere Latent zur generierten Musik passt.

## Eingaben

Die Auswahl von `plan_mode` bestimmt, ob der Arrangement-Plan hier vom Modell geschrieben oder aus dem von Ihnen bereitgestellten Text übernommen wird.

### Gemeinsame Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `plan_mode` | Wie der YAML-Plan erzeugt wird: `generate` fordert das Sprachmodell auf, einen Plan zu schreiben; `use supplied plan` übernimmt stattdessen den Plan, den Sie schreiben oder verbinden. | DYNAMIC_COMBO | Nein | `"generate"`<br>`"use supplied plan"` |
| `clip` | Das ACE Music Flash CLIP-Modell, das Caption, Liedtexte und Partitur tokenisiert und die generierten Musik-Tokens kodiert. | CLIP | Ja | N/A |
| `caption` | Beschreibung der zu generierenden Musik, zum Beispiel Genre, Stimmung, Instrumente und Tempo. Unterstützt mehrzeilige Eingabe und dynamische Prompts. | STRING | Ja | Beliebiger Text |
| `lyrics` | Die zu singenden Liedtexte. Unterstützt mehrzeilige Eingabe und dynamische Prompts. | STRING | Ja | Beliebiger Text |
| `duration` | Maximale Dauer in Sekunden. Der Song kann früher enden (Standard: 30). | FLOAT | Ja | 0.08 bis 600 (Schritt: 0.04) |
| `seed` | Der Zufalls-Seed, der die Generierung steuert (Standard: 0). | INT | Ja | 0 bis 18446744073709551615 |
| `use_abc` | Generiert hier eine Partitur, wenn die ABC-Eingabe leer ist (Standard: False). Erweiterte Einstellung. | BOOLEAN | Ja | True<br>False |
| `abc` | Verbinden Sie die Partitur aus Generate ABC, fügen Sie eine Partitur ein oder lassen Sie das Feld leer. Bei aktiviertem `use_abc` wird hier eine leere Partitur generiert; bei deaktiviertem `use_abc` ergibt eine leere Partitur Musik ohne Partitur (Standard: leer). | STRING | Nein | Mehrzeiliger Text |
| `music_temperature` | Sampling-Temperatur für die Musik-Stufe. Niedrigere Werte ergeben vorhersehbarere Musik (Standard: 1.0). Optionale erweiterte Einstellung. | FLOAT | Nein | 0.05 bis 2.0 (Schritt: 0.05) |
| `music_top_k` | Anzahl der Tokens mit der höchsten Wahrscheinlichkeit, die von der Musik-Stufe beibehalten werden (Standard: 100). Optionale erweiterte Einstellung. | INT | Nein | 1 bis 1000 |
| `music_top_p` | Nucleus-Sampling-Wahrscheinlichkeit für die Musik-Stufe (Standard: 0.95). Optionale erweiterte Einstellung. | FLOAT | Nein | 0.01 bis 1.0 (Schritt: 0.01) |
| `music_repetition_penalty` | Wiederholungsstrafe, die von der Musik-Stufe angewendet wird (Standard: 1.2). Optionale erweiterte Einstellung. | FLOAT | Nein | 1.0 bis 2.0 (Schritt: 0.005) |
| `music_penalty_window` | Anzahl der letzten Tokens, die in der Musik-Stufe auf Wiederholung geprüft werden (Standard: 50). Null deaktiviert die Strafe. Optionale erweiterte Einstellung. | INT | Nein | 0 bis 100 |
| `abc_temperature` | Sampling-Temperatur für die Partitur-Stufe, verwendet, wenn hier eine Partitur generiert wird (Standard: 0.7). Optionale erweiterte Einstellung. | FLOAT | Nein | 0.05 bis 2.0 (Schritt: 0.05) |
| `abc_top_k` | Anzahl der Tokens mit der höchsten Wahrscheinlichkeit, die von der Partitur-Stufe beibehalten werden (Standard: 30). Optionale erweiterte Einstellung. | INT | Nein | 1 bis 1000 |
| `abc_top_p` | Nucleus-Sampling-Wahrscheinlichkeit für die Partitur-Stufe (Standard: 0.9). Optionale erweiterte Einstellung. | FLOAT | Nein | 0.01 bis 1.0 (Schritt: 0.01) |
| `abc_repetition_penalty` | Wiederholungsstrafe, die von der Partitur-Stufe angewendet wird (Standard: 1.005). Optionale erweiterte Einstellung. | FLOAT | Nein | 1.0 bis 2.0 (Schritt: 0.005) |
| `abc_penalty_window` | Anzahl der letzten Tokens, die in der Partitur-Stufe auf Wiederholung geprüft werden (Standard: 100). Null deaktiviert die Strafe. Optionale erweiterte Einstellung. | INT | Nein | 0 bis 100 |
| `loop_depth` | Anzahl der Durchläufe durch die gemeinsam genutzten Schichten des Sprachmodells für jedes generierte Token (Standard: 2). Optionale erweiterte Einstellung. | INT | Nein | 1 bis 20 |

### Eingaben für die Plan-Generierung

Diese Eingaben erscheinen, wenn `plan_mode` auf `generate` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `plan_temperature` | Sampling-Temperatur für die Plan-Stufe (Standard: 1.0). | FLOAT | Nein | 0.05 bis 2.0 (Schritt: 0.05) |
| `plan_top_k` | Anzahl der Tokens mit der höchsten Wahrscheinlichkeit, die von der Plan-Stufe beibehalten werden (Standard: 30). | INT | Nein | 1 bis 1000 |
| `plan_top_p` | Nucleus-Sampling-Wahrscheinlichkeit für die Plan-Stufe (Standard: 0.9). | FLOAT | Nein | 0.01 bis 1.0 (Schritt: 0.01) |
| `plan_repetition_penalty` | Wiederholungsstrafe, die von der Plan-Stufe angewendet wird (Standard: 1.0). | FLOAT | Nein | 1.0 bis 2.0 (Schritt: 0.005) |
| `plan_penalty_window` | Anzahl der letzten Tokens, die in der Plan-Stufe auf Wiederholung geprüft werden (Standard: 0). Null deaktiviert die Strafe. | INT | Nein | 0 bis 100 |

### Eingaben für die Verwendung eines bereitgestellten Plans

Diese Eingaben erscheinen, wenn `plan_mode` auf `use supplied plan` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `plan` | Der zu verwendende YAML-Plan. Schreiben Sie einen Plan oder verbinden Sie die Ausgabe `plan` von ACE Music Flash Generate ABC. Wenn Sie das Feld leer lassen, schreibt das Modell stattdessen einen Plan, und die Eingabe `duration` ersetzt jede im Plan geschriebene Zeile `duration:` (Standard: leer). | STRING | Nein | Mehrzeiliger Text |

## Ausgaben

| Ausgabenname | Beschreibung | Datentyp |
|-------------|-------------|-----------|
| `CONDITIONING` | Das Audio-Conditioning, das die generierten Musik-Tokens für das Modell enthält. | CONDITIONING |
| `seconds` | Länge der generierten Musik in Sekunden, berechnet aus der Anzahl der generierten Audio-Codes. | FLOAT |

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextEncodeAceMusicFlash/de.md)

---
**Source fingerprint (SHA-256):** `b72934d8d9dd08caa3164eaf55f7fa5ada32a63153797709b2530b9683d62b47`
