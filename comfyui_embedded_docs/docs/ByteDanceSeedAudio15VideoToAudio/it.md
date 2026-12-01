# ByteDance Seed Audio 1.5 Video to Audio

Dai voce a un video con ByteDance Seed Audio 1.5: parlato sincronizzato con l'immagine, con ambiente sonoro, effetti sonori e musica corrispondenti. Clona fino a 6 voci da clip o utilizza una voce predefinita. Il nodo restituisce il video con la sua nuova colonna sonora, la colonna sonora da sola e i sottotitoli.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `video` | Video a cui dare voce, da 4 secondi a 6 minuti. I video più grandi di 1920x1080 vengono ridimensionati e il video di output mantiene quella dimensione. | VIDEO | Sì | 4 secondi a 6 minuti |
| `prompt` | Scrivi tra virgolette le parole esatte da pronunciare; il modello rifiuta i prompt senza parole pronunciate. Descrivi voci, emozioni e suoni al di fuori delle virgolette e fai riferimento alle clip vocali come `@Audio1`, `@Audio2`, ... nell'ordine dei socket. Su un video in cui qualcuno parla, scrivi ciò che dice quella persona; quella persona mantiene la propria voce. L'audio ha la stessa durata del video. | STRING | Sì | 1 a 6 minuti |
| `reference_mode` | Come viene condizionata la voce: `"text only"` descrive tutto nel prompt, `"voice clips"` clona fino a 6 clip e `"preset voice"` utilizza una voce integrata. | DYNAMIC_COMBO | Sì | `"text only"`<br>`"voice clips"`<br>`"preset voice"` |
| `pitch_rate` | Spostamento di intonazione in semitoni. (predefinito: 0) | INT | Sì | -12 a 12 |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 2147483647 |

### Input di "voice clips"

Questi input compaiono quando `reference_mode` è impostato su `"voice clips"`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `voices` | Voci da clonare, a cui si fa riferimento come `@Audio1`, `@Audio2`, ... nel prompt, nell'ordine dei socket. Vengono utilizzati i primi 30 secondi di ciascuna clip. | AUTOGROW | Sì | 1 a 6 clip |

### Input di "preset voice"

Questi input compaiono quando `reference_mode` è impostato su `"preset voice"`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `preset_voice` | Voce integrata che legge il prompt. I tag `@AudioN` non vengono utilizzati come riferimenti in questa modalità. | COMBO | Sì | Voci predefinite integrate (prima opzione selezionata per impostazione predefinita) |

**Vincoli:**

* Il video deve durare tra 4 secondi e 6 minuti. I video più grandi di 1920x1080 vengono ridimensionati prima del caricamento e il video restituito mantiene quella dimensione più piccola.
* Il prompt deve contenere le parole da pronunciare, altrimenti il modello segnala che non è stato trovato alcun parlato.
* In modalità `"voice clips"`, è possibile collegare fino a 6 clip e vengono utilizzati solo i primi 30 secondi di ciascuna clip.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `VIDEO` | Il video di input con la colonna sonora generata. | VIDEO |
| `AUDIO` | La colonna sonora generata da sola: parlato, ambiente sonoro, effetti e musica. | AUDIO |
| `subtitles` | Sottotitoli per il parlato generato, in formato SRT. | STRING |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15VideoToAudio/it.md)

---
**Source fingerprint (SHA-256):** `fa9fb32e9530172e9fc3521b2f32e895b1aa56ff958fcff83275038797bdeb31`
