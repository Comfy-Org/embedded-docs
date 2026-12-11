# ACE Music Flash Generate ABC

Erstellt eine Liedpartitur in ABC-Notation und einen YAML-Plan, der das Arrangement beschreibt; beide werden vom ACE Music v1 Flash Sprachmodell aus einer Beschreibung und einem Liedtext geschrieben. Die beiden Ausgaben werden als editierbarer Text zurückgegeben, sodass Sie sie lesen, korrigieren oder neu schreiben können, bevor etwas gerendert wird, und beide können mit dem ACE Music Flash Generate Music Node verbunden werden.

## Eingaben

Die Auswahl eines `plan_mode` bestimmt, ob der Plan hier vom Modell geschrieben oder aus dem von Ihnen bereitgestellten Text übernommen wird.

### Gemeinsame Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|--------------|----------|--------------|---------|
| `plan_mode` | Wie der YAML-Plan erzeugt wird: `generate` fordert das Sprachmodell auf, einen Plan zu schreiben, `use supplied plan` übernimmt stattdessen den Plan, den Sie schreiben oder verbinden. | DYNAMIC_COMBO | Nein | `"generate"`<br>`"use supplied plan"` |
| `clip` | Das ACE Music Flash CLIP-Modell, das die Beschreibung und den Liedtext tokenisiert und die generierte Partitur und den Plan dekodiert. | CLIP | Ja | N/A |
| `caption` | Beschreibung der zu schreibenden Musik, z. B. Genre, Stimmung, Instrumente und Tempo. Unterstützt mehrzeilige Eingaben und dynamische Prompts. | STRING | Ja | Beliebiger Text |
| `lyrics` | Der Liedtext, der vertont werden soll. Unterstützt mehrzeilige Eingaben und dynamische Prompts. | STRING | Ja | Beliebiger Text |
| `duration` | Länge des Liedes in Sekunden (Standard: 30). | FLOAT | Ja | 0.08 bis 600 (Schritt 0.04) |
| `seed` | Der Zufalls-Seed, der die Generierung steuert (Standard: 0). | INT | Ja | 0 bis 18446744073709551615 |
| `max_abc_tokens` | Maximale Anzahl von Tokens in der generierten ABC-Partitur (Standard: 8192). Erweiterte Einstellung. | INT | Ja | 1 bis 8192 |
| `abc_temperature` | Sampling-Temperatur für die Partitur-Phase. Niedrigere Werte ergeben eine vorhersehbarere Partitur (Standard: 0.7). Optionale erweiterte Einstellung. | FLOAT | Nein | 0.05 bis 2.0 (Schritt 0.05) |
| `abc_top_k` | Anzahl der Tokens mit der höchsten Wahrscheinlichkeit, die von der Partitur-Phase beibehalten werden (Standard: 30). Optionale erweiterte Einstellung. | INT | Nein | 1 bis 1000 |
| `abc_top_p` | Nucleus-Sampling-Wahrscheinlichkeit für die Partitur-Phase (Standard: 0.9). Optionale erweiterte Einstellung. | FLOAT | Nein | 0.01 bis 1.0 (Schritt 0.01) |
| `abc_repetition_penalty` | Wiederholungsstrafe, die von der Partitur-Phase angewendet wird (Standard: 1.005). Optionale erweiterte Einstellung. | FLOAT | Nein | 1.0 bis 2.0 (Schritt 0.005) |
| `abc_penalty_window` | Anzahl der kürzlich verwendeten Tokens, die in der Partitur-Phase auf Wiederholung geprüft werden (Standard: 100). Null deaktiviert die Strafe. Optionale erweiterte Einstellung. | INT | Nein | 0 bis 100 |
| `loop_depth` | Anzahl der Durchläufe durch die gemeinsam genutzten Schichten des Sprachmodells für jedes generierte Token (Standard: 2). Optionale erweiterte Einstellung. | INT | Nein | 1 bis 20 |

### Generate Plan Eingaben

Diese Eingaben erscheinen, wenn `plan_mode` auf `generate` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|--------------|----------|--------------|---------|
| `plan_temperature` | Sampling-Temperatur für die Plan-Phase (Standard: 1.0). | FLOAT | Nein | 0.05 bis 2.0 (Schritt 0.05) |
| `plan_top_k` | Anzahl der Tokens mit der höchsten Wahrscheinlichkeit, die von der Plan-Phase beibehalten werden (Standard: 30). | INT | Nein | 1 bis 1000 |
| `plan_top_p` | Nucleus-Sampling-Wahrscheinlichkeit für die Plan-Phase (Standard: 0.9). | FLOAT | Nein | 0.01 bis 1.0 (Schritt 0.01) |
| `plan_repetition_penalty` | Wiederholungsstrafe, die von der Plan-Phase angewendet wird (Standard: 1.0). | FLOAT | Nein | 1.0 bis 2.0 (Schritt 0.005) |
| `plan_penalty_window` | Anzahl der kürzlich verwendeten Tokens, die in der Plan-Phase auf Wiederholung geprüft werden (Standard: 0). Null deaktiviert die Strafe. | INT | Nein | 0 bis 100 |

### Use Supplied Plan Eingaben

Diese Eingaben erscheinen, wenn `plan_mode` auf `use supplied plan` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|--------------|----------|--------------|---------|
| `plan` | Der zu verwendende YAML-Plan. Schreiben Sie einen, oder verbinden Sie die `plan`-Ausgabe eines separaten ACE Music Flash Generate ABC Node, da das Verbinden der eigenen Ausgabe dieses Node einen Abhängigkeitszyklus erzeugt. Lassen Sie ihn leer, und das Modell schreibt stattdessen einen Plan. Die `duration`-Eingabe ersetzt jede im Plan geschriebene `duration:`-Zeile (Standard: leer). | STRING | Nein | Mehrzeiliger Text |

## Ausgaben

| Ausgabenamen | Beschreibung | Datentyp |
|--------------|--------------|----------|
| `abc` | Die generierte Partitur in ABC-Notation. Bearbeiten Sie sie oder verbinden Sie sie mit der `abc`-Eingabe von ACE Music Flash Generate Music. | STRING |
| `plan` | Der für das Lied verwendete Plan. Im `generate`-Modus schreibt das Sprachmodell ihn; im `use supplied plan`-Modus ist es der von Ihnen bereitgestellte Plan, dessen `duration:`-Zeile auf die `duration` dieses Node gesetzt ist. | STRING |

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/AceMusicFlashGenerateABC/de.md)

---
**Source fingerprint (SHA-256):** `e52c05757240d38b2947657c345bb151a6a2b29c421aca04d5150792c7ad64ea`
