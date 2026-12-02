# ByteDance Seed Audio 1.5 Video Translation

Traduci il parlato di un video in un'altra lingua con ByteDance Seed Audio 1.5, mantenendo le voci dei parlanti, la musica di sottofondo e gli effetti sonori. Il nodo restituisce il video doppiato, la nuova colonna sonora e i sottotitoli nella lingua di destinazione e in quella originale.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `video` | Video da doppiare, da 4 secondi a 6 minuti, con parlato udibile. I video più grandi di 1920x1080 vengono ridimensionati e il video di output mantiene quella dimensione. | VIDEO | Sì | 4 secondi a 6 minuti |
| `target_language` | Lingua in cui doppiare il parlato. (predefinito: `"English"`) | COMBO | Sì | 30 lingue |
| `translation` | Come viene prodotta la traduzione: `"auto"` per la traduzione automatica, `"glossary"` per forzare traduzioni fisse oppure `"custom subtitles"` per fornire direttamente le battute. | DYNAMIC_COMBO | Sì | `"auto"`<br>`"glossary"`<br>`"custom subtitles"` |
| `dialogue_enhancement` | Aumenta il volume della voce doppiata rispetto alla musica di sottofondo. (predefinito: `"off"`) | COMBO | Sì | `"off"`<br>`"low"`<br>`"medium"`<br>`"high"` |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 2147483647 |

### Input di "glossary"

Questi input compaiono quando `translation` è impostato su `"glossary"`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `glossary` | Traduzioni fisse, una per riga nel formato `source = target`, fino a 20 righe. (predefinito: `ComfyUI = ComfyUI`) | STRING | Sì | Fino a 20 righe |

### Input di "custom subtitles"

Questi input compaiono quando `translation` è impostato su `"custom subtitles"`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `subtitles` | Sottotitoli SRT nella lingua di destinazione, pronunciati parola per parola invece di una traduzione automatica. Ogni cue può durare fino a 15 secondi. | STRING | Sì | Sottotitoli SRT, cue fino a 15 secondi |

**Vincoli:**

* Il video deve durare tra 4 secondi e 6 minuti, contenere parlato udibile e avere in pratica dimensioni pari o inferiori a 1920x1080: i video più grandi vengono ridimensionati prima del caricamento e il risultato mantiene quella dimensione ridotta.
* Ogni riga del glossario deve avere il formato `source = target`; le righe senza una sorgente o una destinazione generano un errore e più di 20 righe vengono rifiutate.
* I sottotitoli personalizzati devono essere testo SRT non vuoto e ogni cue può durare fino a 15 secondi.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `VIDEO` | Il video doppiato, con le voci dei parlanti tradotte e le labbra sincronizzate. | VIDEO |
| `AUDIO` | La nuova colonna sonora da sola, inclusi la musica di sottofondo e gli effetti. | AUDIO |
| `subtitles` | Sottotitoli del doppiaggio, nella lingua di destinazione. | STRING |
| `source_subtitles` | Sottotitoli del parlato originale. | STRING |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15VideoTranslation/it.md)

---
**Source fingerprint (SHA-256):** `81084363fcb31e3509d5071a409901df974cc07ea21457b827dc6fd1c32b9322`
