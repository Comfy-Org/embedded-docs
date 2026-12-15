# ByteDance Seed Audio 1.5

Genera parlato, dialoghi a più voci e canzoni con testo usando ByteDance Seed Audio 1.5, insieme ad ambiente sonoro, effetti sonori e musica di contorno, da un unico prompt. Clona fino a 6 voci da clip, usa una voce predefinita oppure lascia che un'immagine di personaggio scelga la voce. Fino a 6 minuti di audio per esecuzione.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `prompt` | Scrivi le parole esatte da pronunciare o cantare tra virgolette; il modello rifiuta i prompt senza parole pronunciate, quindi i prompt con soli effetti sonori o musica falliscono. Descrivi voci, emozione e suoni fuori dalle virgolette e fai riferimento alle clip vocali come `@Audio1`, `@Audio2`, ... nell'ordine dei socket. Per una durata fissa usa timestamp come `[0.0s:5.0s]` oppure indica ciò che riempie il resto, altrimenti il modello può generare un parlato confuso. Fino a 6 minuti. | STRING | Sì | Fino a 6 minuti di audio |
| `reference_mode` | Come viene condizionata la voce: `"text only"` descrive tutto nel prompt, `"voice clips"` clona fino a 6 clip, `"preset voice"` usa una voce integrata e `"character image"` consente al modello di scegliere una voce adatta a un'immagine. | DYNAMIC_COMBO | Sì | `"text only"`<br>`"voice clips"`<br>`"preset voice"`<br>`"character image"` |
| `speech_rate` | Accelera (positivo) o rallenta (negativo) il parlato finale. (predefinito: 0) | INT | Sì | -50 a 100 |
| `pitch_rate` | Variazione di intonazione in semitoni. (predefinito: 0) | INT | Sì | -12 a 12 |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 2147483647 |

### Input di "voice clips"

Questi input compaiono quando `reference_mode` è impostato su `"voice clips"`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `voices` | Voci da clonare, a cui si fa riferimento come `@Audio1`, `@Audio2`, ... nel prompt, nell'ordine dei socket. Vengono usati solo il primo canale e i primi 30 secondi di ciascuna clip; una clip più corta di 2 secondi viene riempita fino a 2 secondi. | AUTOGROW | Sì | 1 a 6 clip |

### Input di "preset voice"

Questi input compaiono quando `reference_mode` è impostato su `"preset voice"`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `preset_voice` | Voce integrata che legge le righe tra virgolette nel prompt. I tag `@AudioN` non vengono usati come riferimenti in questa modalità. | COMBO | Sì | Voci predefinite integrate (prima opzione selezionata per impostazione predefinita) |

### Input di "character image"

Questi input compaiono quando `reference_mode` è impostato su `"character image"`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `image` | Un'immagine di personaggio; il modello sceglie una voce adatta. | IMAGE | Sì | - |

**Vincoli:**

* Il prompt deve contenere le parole da pronunciare. Un prompt con soli effetti sonori o musica viene rifiutato dal modello.
* Nella modalità `"voice clips"`, le clip vengono assegnate nell'ordine dei socket e indicate come `@Audio1`, `@Audio2`, ... nel prompt. Vengono usati solo i primi 30 secondi di ciascuna clip e si possono collegare fino a 6 clip.
* Nella modalità `"character image"`, collega esattamente un'immagine; sostituisce le clip vocali e le voci predefinite.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `AUDIO` | L'audio generato: parlato, dialogo o una canzone con il relativo ambiente sonoro, effetti e musica. | AUDIO |
| `subtitles` | Sottotitoli per il contenuto parlato, in formato SRT. | STRING |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedAudio15/it.md)

---
**Source fingerprint (SHA-256):** `3cbe87fb660a04bb9054daecda03793b8379762c82fa434cdaf8bc286d80aaca`
