# Ideogram 4.6 Magic Prompt

Der Node Ideogram 4.6 Magic Prompt erweitert einen kurzen Prompt zu der strukturierten JSON-Beschriftung, die Ideogram 4.6 liest, und spricht das Magic-Prompt-LoRA so an, wie es trainiert wurde. Verbinden Sie Referenzbilder, um stattdessen eine Bearbeitungsanweisungs-Beschriftung zu schreiben; das erste Bild ist dasjenige, das bearbeitet wird. Die Beschriftung wird als einzeiliger JSON-String für einen Textencoder zurückgegeben, der ohne das LoRA läuft.

## Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `clip` | Qwen3-VL-8B mit angewendetem Magic-Prompt-LoRA. Kodieren Sie die Beschriftung mit dem Textencoder ohne das LoRA. | CLIP | Ja | N/A |
| `prompt` | Der kurze Prompt, der erweitert werden soll, oder die Bearbeitungsanfrage, wenn Referenzbilder verbunden sind. Unterstützt mehrzeilige Eingaben und dynamische Prompts. | STRING | Ja | Beliebiger Text |
| `width` | Ausgabebreite. Nur ihr Seitenverhältnis wird verwendet, und nur, wenn keine Referenzbilder verbunden sind. Ohne Breite und Höhe wählt der Beschriftungsdurchlauf den Bildausschnitt selbst. | INT | Nein | 16 bis 16384 (Schritt: 16) |
| `height` | Ausgabehöhe. Nur ihr Seitenverhältnis wird verwendet, und nur, wenn keine Referenzbilder verbunden sind. | INT | Nein | 16 bis 16384 (Schritt: 16) |
| `seed` | Der Seed, der zum Sampling der Beschriftung verwendet wird (Standard: 0). | INT | Ja | 0 bis 18446744073709551615 |
| `max_length` | Maximale Anzahl der pro Beschriftungsdurchlauf generierten Token (Standard: 2048). Fortgeschrittene Eingabe. | INT | Ja | 1 bis 32768 |
| `temperature` | Sampling-Temperatur; 0 verwendet Greedy-Decoding (Standard: 0.7). Die Standardwerte sind die Sampling-Einstellungen des LoRA. Fortgeschrittene Eingabe. | FLOAT | Ja | 0.0 bis 2.0 (Schritt: 0.01) |
| `top_k` | Top-k-Sampling-Grenzwert (Standard: 20). Fortgeschrittene Eingabe. | INT | Ja | 0 bis 1000 |
| `top_p` | Top-p-Sampling-Grenzwert (Standard: 0.8). Fortgeschrittene Eingabe. | FLOAT | Ja | 0.0 bis 1.0 (Schritt: 0.01) |
| `images` | Erweiterbare Referenzbilder; das erste ist das Bild, das bearbeitet wird, und die Reihenfolge entspricht der ReferenceLatent-Kette. | AUTOGROW | Nein | 0 bis 50 Bilder |

**Hinweis:** Das Seitenverhältnis von `width` und `height` wird auf den kleinsten gemeinsamen Nenner gekürzt und auf 1:6 bis 6:1 begrenzt, den Bereich, auf dem das LoRA trainiert wurde. Ohne Referenzbilder fragt der Node das Modell zweimal ab: einmal für eine strukturierte Anweisung im angeforderten Seitenverhältnis, dann für die JSON-Beschriftung, sodass `max_length` für jeden Durchlauf gilt.

## Ausgaben

| Ausgabenname | Beschreibung | Datentyp |
|-------------|-------------|-----------|
| `caption` | Die strukturierte JSON-Beschriftung als einzeiliger String. Ohne Referenzbilder enthält sie `high_level_description` und `compositional_deconstruction`; mit Referenzbildern enthält sie `instruction_caption` mit den Listen der Änderungen und der gleichbleibenden Elemente. | STRING |

## Einschränkungen und Beschränkungen

- Der Node löst einen Fehler aus, wenn das Modell kein gültiges JSON zurückgibt. Wählen Sie einen anderen Seed oder erhöhen Sie `max_length`.
- Bei Referenzbildern wird das vom Modell gemeldete Ziel-Leinwandverhältnis nicht gelesen: Die Ausgabegröße stammt aus dem Latent.
- Text auf Objekten bleibt ein eigenes Element, und `bbox`-Felder werden aus den Elementen einer Text-zu-Bild-Beschriftung entfernt; die übrigen vom Modell zurückgegebenen Felder werden beibehalten.

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46MagicPrompt/de.md)

---
**Source fingerprint (SHA-256):** `ff4445dcd86da8dad46ea7fb52a5bfa1b4303048203aaec5b20792a603dd38c5`
