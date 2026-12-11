# ACE Music Flash Generate Music

Wandelt eine Bildbeschreibung und einen Liedtext in Audio-Conditioning für das ACE Music v1 Flash-Modell um, indem Musik-Token aus dem Text generiert und gemeldet werden, wie viele Sekunden Audio diese Token abdecken. Das Conditioning und die zurückgegebene Länge speisen den Sampling-Pfad: Verbinden Sie `seconds` mit Empty ACE Music Flash Latent Audio, damit das leere Latent mit der generierten Musik übereinstimmt.

## Eingaben

Die Auswahl eines `plan_mode` bestimmt, ob der Arrangement-Plan hier vom Modell geschrieben oder aus dem von Ihnen bereitgestellten Text übernommen wird.

### Gemeinsame Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `plan_mode` | Wie der YAML-Plan erzeugt wird: `generate` bittet das Sprachmodell, einen Plan zu schreiben, `use supplied plan` übernimmt stattdessen den Plan, den Sie schreiben oder verbinden. | DYNAMIC_COMBO | Nein | `"generate"`<br>`"use supplied plan"` |
| `clip` | Das ACE Music Flash CLIP-Modell, das die Bildbeschreibung, den Liedtext und die Partitur tokenisiert und die generierten Musik-Token kodiert. | CLIP | Ja | N/A |
| `caption` | Beschreibung der zu generierenden Musik, zum Beispiel Genre, Stimmung, Instrumente und Tempo. Unterstützt mehrzeilige Eingabe und dynamische Prompts. | STRING | Ja | Beliebiger Text |
| `lyrics` | Der zu singende Liedtext. Unterstützt mehrzeilige Eingabe und dynamische Prompts. | STRING | Ja | Beliebiger Text |
| `duration` | Maximale Dauer in Sekunden. Das Lied kann früher enden (Standard: 30). | FLOAT | Ja | 0.08 bis 600 (Schritt: 0.04) |
| `seed` | Der Zufalls-Seed, der die Generierung steuert (Standard: 0). | INT | Ja | 0 bis 18446744073709551615 |
| `use_abc` | Generiert hier eine Partitur, wenn die ABC-Eingabe leer ist (Standard: False). Erweiterte Einstellung. | BOOLEAN | Ja | True<br>False |
| `abc` | Verbinden Sie die Partitur aus Generate ABC, fügen Sie eine Partitur ein oder lassen Sie das Feld leer. Bei aktiviertem `use_abc` bewirkt eine leere Eingabe, dass der Node hier eine Partitur generiert; bei deaktiviertem `use_abc` ergibt eine leere Eingabe Musik ohne Partitur (Standard: leer). | STRING | Nein | Mehrzeiliger Text |
| `music_temperature` | Sampling-Temperatur für die Musikstufe. Niedrigere Werte liefern vorhersehbarere Musik (Standard: 1.0). Optionale erweiterte Einstellung. | FLOAT | Nein | 0.05 bis 2.0 (Schritt: 0.05) |
| `music_top_k` | Anzahl der Token mit der höchsten Wahrscheinlichkeit, die von der Musikstufe beibehalten werden (Standard: 100). Optionale erweiterte Einstellung. | INT | Nein | 1 bis 1000 |
| `music_top_p` | Nucleus-Sampling-Wahrscheinlichkeit für die Musikstufe (Standard: 0.95). Optionale erweiterte Einstellung. | FLOAT | Nein | 0.01 bis 1.0 (Schritt: 0.01) |
| `music_repetition_penalty` | Von der Musikstufe angewendete Wiederholungsstrafe (Standard: 1.2). Optionale erweiterte Einstellung. | FLOAT | Nein | 1.0 bis 2.0 (Schritt: 0.005) |
| `music_penalty_window` | Anzahl der zuletzt geprüften Token auf Wiederholung in der Musikstufe (Standard: 50). Null deaktiviert die Strafe. Optionale erweiterte Einstellung. | INT | Nein | 0 bis 100 |
| `abc_temperature` | Sampling-Temperatur für die Partitur-Stufe, verwendet, wenn hier eine Partitur generiert wird (Standard: 0.7). Optionale erweiterte Einstellung. | FLOAT | Nein | 0.05 bis 2.0 (Schritt: 0.05) |
| `abc_top_k` | Anzahl der Token mit der höchsten Wahrscheinlichkeit, die von der Partitur-Stufe beibehalten werden (Standard: 30). Optionale erweiterte Einstellung. | INT | Nein | 1 bis 1000 |
| `abc_top_p` | Nucleus-Sampling-Wahrscheinlichkeit für die Partitur-Stufe (Standard: 0.9). Optionale erweiterte Einstellung. | FLOAT | Nein | 0.01 bis 1.0 (Schritt: 0.01) |
| `abc_repetition_penalty` | Von der Partitur-Stufe angewendete Wiederholungsstrafe (Standard: 1.005). Optionale erweiterte Einstellung. | FLOAT | Nein | 1.0 bis 2.0 (Schritt: 0.005) |
| `abc_penalty_window` | Anzahl der zuletzt geprüften Token auf Wiederholung in der Partitur-Stufe (Standard: 100). Null deaktiviert die Strafe. Optionale erweiterte Einstellung. | INT | Nein | 0 bis 100 |
| `loop_depth` | Anzahl der Durchläufe durch die gemeinsam genutzten Schichten des Sprachmodells für jedes generierte Token (Standard: 2). Optionale erweiterte Einstellung. | INT | Nein | 1 bis 20 |

### Eingaben für Plan generieren

Diese Eingaben erscheinen, wenn `plan_mode` auf `generate` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `plan_temperature` | Sampling-Temperatur für die Planstufe (Standard: 1.0). | FLOAT | Nein | 0.05 bis 2.0 (Schritt: 0.05) |
| `plan_top_k` | Anzahl der Token mit der höchsten Wahrscheinlichkeit, die von der Planstufe beibehalten werden (Standard: 30). | INT | Nein | 1 bis 1000 |
| `plan_top_p` | Nucleus-Sampling-Wahrscheinlichkeit für die Planstufe (Standard: 0.9). | FLOAT | Nein | 0.01 bis 1.0 (Schritt: 0.01) |
| `plan_repetition_penalty` | Von der Planstufe angewendete Wiederholungsstrafe (Standard: 1.0). | FLOAT | Nein | 1.0 bis 2.0 (Schritt: 0.005) |
| `plan_penalty_window` | Anzahl der zuletzt geprüften Token auf Wiederholung in der Planstufe (Standard: 0). Null deaktiviert die Strafe. | INT | Nein | 0 bis 100 |

### Eingaben für bereitgestellten Plan

Diese Eingaben erscheinen, wenn `plan_mode` auf `use supplied plan` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `plan` | Der zu verwendende YAML-Plan. Schreiben Sie einen oder verbinden Sie die `plan`-Ausgabe von ACE Music Flash Generate ABC. Lassen Sie das Feld leer, und das Modell schreibt stattdessen einen Plan. Die Eingabe `duration` ersetzt jede `duration:`-Zeile im Plan, unabhängig davon, ob der Plan bereitgestellt oder generiert wurde (Standard: leer). | STRING | Nein | Mehrzeiliger Text |

## Ausgaben

| Ausgabenname | Beschreibung | Datentyp |
|-------------|-------------|-----------|
| `CONDITIONING` | Das Audio-Conditioning, das die generierten Musik-Token für das Modell enthält. | CONDITIONING |
| `seconds` | Länge der generierten Musik in Sekunden, berechnet aus der Anzahl der generierten Audio-Codes. | FLOAT |

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextEncodeAceMusicFlash/de.md)

---
**Source fingerprint (SHA-256):** `b72934d8d9dd08caa3164eaf55f7fa5ada32a63153797709b2530b9683d62b47`
