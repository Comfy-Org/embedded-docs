# Ideogram 4.6 Magic Prompt

Der Node Ideogram 4.6 Magic Prompt erweitert einen kurzen Prompt zu der strukturierten JSON-Beschreibung, die Ideogram 4.6 liest, und spricht dabei das Magic-Prompt-LoRA genau so an, wie es trainiert wurde. Verbinden Sie Referenzbilder, um stattdessen eine Beschreibung als Bearbeitungsanweisung zu erzeugen; das erste Bild ist dasjenige, das bearbeitet wird. Die Beschreibung wird als einzeiliger JSON-String für einen Text-Encoder zurückgegeben, der ohne das LoRA läuft.

## Eingaben

| Parameter | Beschreibung | Datentyp | Erforderlich | Bereich |
|-----------|-------------|-----------|----------|-------|
| `clip` | Qwen3-VL-8B mit angewendetem Magic-Prompt-LoRA. Kodieren Sie die Beschreibung mit dem Text-Encoder ohne das LoRA. | CLIP | Ja | N/A |
| `prompt` | Der kurze Prompt, der erweitert werden soll, oder die Bearbeitungsanfrage, wenn Referenzbilder verbunden sind. Unterstützt mehrzeilige Eingaben und dynamische Prompts. | STRING | Ja | Beliebiger Text |
| `width` | Ausgabebreite. Nur ihr Seitenverhältnis wird verwendet, und zwar nur, wenn keine Referenzbilder verbunden sind. Ohne Breite und Höhe wählt der Beschreibungsdurchlauf den Bildausschnitt selbst. | INT | Nein | 16 bis 16384 (Schritt: 16) |
| `height` | Ausgabehöhe. Nur ihr Seitenverhältnis wird verwendet, und zwar nur, wenn keine Referenzbilder verbunden sind. | INT | Nein | 16 bis 16384 (Schritt: 16) |
| `seed` | Der Seed für die Stichprobenentnahme der Beschreibung (Standard: 0). | INT | Ja | 0 bis 18446744073709551615 |
| `max_length` | Maximale Anzahl der pro Beschreibungsdurchlauf generierten Tokens (Standard: 2048). Erweiterte Eingabe. | INT | Ja | 1 bis 32768 |
| `temperature` | Sampling-Temperatur; 0 verwendet Greedy-Decoding (Standard: 0.7). Die Standardwerte entsprechen den Sampling-Einstellungen des LoRA. Erweiterte Eingabe. | FLOAT | Ja | 0.0 bis 2.0 (Schritt: 0.01) |
| `top_k` | Top-k-Sampling-Grenzwert (Standard: 20). Erweiterte Eingabe. | INT | Ja | 0 bis 1000 |
| `top_p` | Top-p-Sampling-Grenzwert (Standard: 0.8). Erweiterte Eingabe. | FLOAT | Ja | 0.0 bis 1.0 (Schritt: 0.01) |
| `images` | Erweiterbare Referenzbilder; das erste ist das Bild, das bearbeitet wird, und die Reihenfolge entspricht der ReferenceLatent-Kette. | AUTOGROW | Nein | 0 bis 50 Bilder |

**Hinweis:** Das Seitenverhältnis von `width` und `height` wird auf den kleinsten gemeinsamen Teiler gekürzt und auf 1:6 bis 6:1 begrenzt, also auf den Bereich, auf dem das LoRA trainiert wurde. Ohne Referenzbilder fragt der Node das Modell zweimal ab: einmal für eine strukturierte Kurzbeschreibung im angeforderten Seitenverhältnis, dann für die JSON-Beschreibung, sodass `max_length` für jeden Durchlauf gilt.

## Ausgaben

| Ausgabenamen | Beschreibung | Datentyp |
|-------------|-------------|-----------|
| `caption` | Die strukturierte JSON-Beschreibung als einzeiliger String. Ohne Referenzbilder enthält sie `high_level_description` und `compositional_deconstruction`; mit Referenzbildern enthält sie `instruction_caption` mit den Listen für Änderungen und Gleichbleibendes. | STRING |

## Einschränkungen und Beschränkungen

- Der Node gibt einen Fehler aus, wenn das Modell kein gültiges JSON zurückgibt. Wählen Sie einen anderen Seed oder erhöhen Sie `max_length`.
- Bei Referenzbildern wird das vom Modell gemeldete Ziel-Canvas-Verhältnis nicht gelesen: Die Ausgabegröße stammt aus dem Latent.
- Begrenzungsrahmen und andere Koordinatenfelder werden aus der Beschreibung entfernt, und Text auf Objekten bleibt ein eigenes Element.

> Diese Dokumentation wurde von KI generiert. Wenn Sie Fehler finden oder Verbesserungsvorschläge haben, tragen Sie gerne dazu bei! [Auf GitHub bearbeiten](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46MagicPrompt/de.md)

---
**Source fingerprint (SHA-256):** `ff4445dcd86da8dad46ea7fb52a5bfa1b4303048203aaec5b20792a603dd38c5`
