# ACE Music Flash Generate ABC

Erzeugt eine Song-Partitur in ABC-Notation und einen YAML-Plan, der das Arrangement beschreibt; beides wird vom Sprachmodell ACE Music v1 Flash aus einer Beschreibung und einem Liedtext verfasst. Die beiden Ausgaben werden als bearbeitbarer Text zurückgegeben, sodass Sie sie lesen, korrigieren oder umschreiben können, bevor etwas gerendert wird; beide können mit dem Node ACE Music Flash Generate Music verbunden werden.

## Eingaben

Die Auswahl eines `plan_mode` legt fest, ob der Plan hier vom Modell verfasst oder aus dem von Ihnen bereitgestellten Text übernommen wird.

### Gemeinsame Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `plan_mode` | Wie der YAML-Plan erzeugt wird: `generate` fordert das Sprachmodell auf, einen Plan zu schreiben; `use supplied plan` übernimmt stattdessen den Plan, den Sie schreiben oder verbinden. | DYNAMIC_COMBO | Nein | `"generate"`<br>`"use supplied plan"` |
| `clip` | Das ACE Music Flash CLIP-Modell, das die Beschreibung und den Liedtext tokenisiert und die generierte Partitur sowie den Plan dekodiert. | CLIP | Ja | N/A |
| `caption` | Beschreibung der zu schreibenden Musik, z. B. Genre, Stimmung, Instrumente und Tempo. Unterstützt mehrzeilige Eingaben und dynamische Prompts. | STRING | Ja | Beliebiger Text |
| `lyrics` | Der Liedtext, der vertont werden soll. Unterstützt mehrzeilige Eingaben und dynamische Prompts. | STRING | Ja | Beliebiger Text |
| `duration` | Länge des Songs in Sekunden (Standard: 30). | FLOAT | Ja | 0.08 bis 600 (Schritt 0.04) |
| `seed` | Der Zufalls-Seed, der die Generierung steuert (Standard: 0). | INT | Ja | 0 bis 18446744073709551615 |
| `max_abc_tokens` | Maximale Anzahl an Tokens in der generierten ABC-Partitur (Standard: 8192). Erweiterte Einstellung. | INT | Ja | 1 bis 8192 |
| `abc_temperature` | Sampling-Temperatur für die Partitur-Stufe. Niedrigere Werte ergeben eine besser vorhersagbare Partitur (Standard: 0.7). Optionale erweiterte Einstellung. | FLOAT | Nein | 0.05 bis 2.0 (Schritt 0.05) |
| `abc_top_k` | Anzahl der Tokens mit der höchsten Wahrscheinlichkeit, die von der Partitur-Stufe beibehalten werden (Standard: 30). Optionale erweiterte Einstellung. | INT | Nein | 1 bis 1000 |
| `abc_top_p` | Nucleus-Sampling-Wahrscheinlichkeit für die Partitur-Stufe (Standard: 0.9). Optionale erweiterte Einstellung. | FLOAT | Nein | 0.01 bis 1.0 (Schritt 0.01) |
| `abc_repetition_penalty` | Wiederholungsstrafe, die von der Partitur-Stufe angewendet wird (Standard: 1.005). Optionale erweiterte Einstellung. | FLOAT | Nein | 1.0 bis 2.0 (Schritt 0.005) |
| `abc_penalty_window` | Anzahl der letzten Tokens, die in der Partitur-Stufe auf Wiederholung geprüft werden (Standard: 100). Null deaktiviert die Strafe. Optionale erweiterte Einstellung. | INT | Nein | 0 bis 100 |
| `loop_depth` | Anzahl der Durchläufe durch die gemeinsamen Schichten des Sprachmodells für jedes generierte Token (Standard: 2). Optionale erweiterte Einstellung. | INT | Nein | 1 bis 20 |

### Eingaben zum Generieren des Plans

Diese Eingaben erscheinen, wenn `plan_mode` auf `generate` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `plan_temperature` | Sampling-Temperatur für die Plan-Stufe (Standard: 1.0). | FLOAT | Nein | 0.05 bis 2.0 (Schritt 0.05) |
| `plan_top_k` | Anzahl der Tokens mit der höchsten Wahrscheinlichkeit, die von der Plan-Stufe beibehalten werden (Standard: 30). | INT | Nein | 1 bis 1000 |
| `plan_top_p` | Nucleus-Sampling-Wahrscheinlichkeit für die Plan-Stufe (Standard: 0.9). | FLOAT | Nein | 0.01 bis 1.0 (Schritt 0.01) |
| `plan_repetition_penalty` | Wiederholungsstrafe, die von der Plan-Stufe angewendet wird (Standard: 1.0). | FLOAT | Nein | 1.0 bis 2.0 (Schritt 0.005) |
| `plan_penalty_window` | Anzahl der letzten Tokens, die in der Plan-Stufe auf Wiederholung geprüft werden (Standard: 0). Null deaktiviert die Strafe. | INT | Nein | 0 bis 100 |

### Eingaben für bereitgestellten Plan

Diese Eingaben erscheinen, wenn `plan_mode` auf `use supplied plan` gesetzt ist.

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `plan` | Der zu verwendende YAML-Plan. Schreiben Sie einen Plan, verbinden Sie die Ausgabe `plan` dieses Nodes oder lassen Sie das Feld leer (Standard: leer). | STRING | Nein | Mehrzeiliger Text |

## Ausgaben

| Ausgabenname | Beschreibung | Datentyp |
|-------------|-------------|-----------|
| `abc` | Die generierte Partitur in ABC-Notation. Bearbeiten Sie sie oder verbinden Sie sie mit dem `abc`-Eingang von ACE Music Flash Generate Music. | STRING |
| `plan` | Der vom Sprachmodell erzeugte YAML-Plan, wobei der einleitende Denkblock entfernt wurde. | STRING |

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/AceMusicFlashGenerateABC/de.md)

---
**Source fingerprint (SHA-256):** `e52c05757240d38b2947657c345bb151a6a2b29c421aca04d5150792c7ad64ea`
