# ByteDance Seed Audio 1.5 Video to Audio

Doppiare un video con ByteDance Seed Audio 1.5: parlato sincronizzato con le immagini, con ambiente, effetti sonori e musica coerenti. Clona fino a 6 voci da clip o usa una voce predefinita. Il nodo restituisce il video con la nuova colonna sonora, la sola colonna sonora e i sottotitoli.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `video` | Video da doppiare, da 4 secondi a 6 minuti. I video più grandi di 1920x1080 vengono ridimensionati verso il basso e il video di output mantiene quella dimensione. | VIDEO | Sì | Da 4 secondi a 6 minuti |
| `prompt` | Scrivi le parole esatte da pronunciare tra virgolette; il modello rifiuta i prompt senza parole pronunciate. Descrivi voci, emozione e suoni al di fuori delle virgolette e fai riferimento alle clip vocali come `@Audio1`, `@Audio2`, ... nell'ordine dei socket. In un video in cui qualcuno parla, scrivi ciò che dice quella persona; quella persona mantiene la propria voce. L'audio dura quanto il video. | STRING | Sì | - |
| `reference_mode` | Come viene condizionata la voce: `"text only"` descrive tutto nel prompt, `"voice clips"` clona fino a 6 clip e `"preset voice"` usa una voce integrata. | DYNAMIC_COMBO | Sì | `"text only"`<br>`"voice clips"`<br>`"preset voice"` |
| `pitch_rate` | Variazione di intonazione in semitoni. (predefinito: 0) | INT | Sì | Da -12 a 12 |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | Da 0 a 2147483647 |

### Input di "voice clips"

Questi input compaiono quando `reference_mode` è impostato su `"voice clips"`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `voices` | Voci da clonare, a cui si fa riferimento come `@Audio1`, `@Audio2`, ... nel prompt, nell'ordine dei socket. Vengono usati i primi 30 secondi di ciascuna clip. | AUTOGROW | Sì | Da 1 a 6 clip |

### Input di "preset voice"

Questi input compaiono quando `reference_mode` è impostato su `"preset voice"`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `preset_voice` | Voce integrata che legge il prompt. In questa modalità, i tag `@AudioN` non vengono usati come riferimenti. | COMBO | Sì | Voci predefinite integrate (prima opzione selezionata per impostazione predefinita) |

**Vincoli:**

* Il video deve durare tra 4 secondi e 6 minuti. I video più grandi di 1920x1080 vengono ridimensionati verso il basso prima del caricamento e il video restituito mantiene quella dimensione ridotta.
* Il prompt deve contenere le parole da pronunciare; in caso contrario, il modello segnala che non è stato rilevato alcun parlato.
* In modalità `"voice clips"`, è possibile collegare fino a 6 clip e vengono usati solo i primi 30 secondi di ciascuna clip.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `VIDEO` | Il video di input con la colonna sonora generata. | VIDEO |
| `AUDIO` | La colonna sonora generata separatamente: parlato, ambiente, effetti e musica. | AUDIO |
| `subtitles` | Sottotitoli per il parlato generato, in formato SRT. | STRING |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15VideoToAudio/it.md)

---
**Source fingerprint (SHA-256):** `fa9fb32e9530172e9fc3521b2f32e895b1aa56ff958fcff83275038797bdeb31`
