# Google Gemini Text to Dialog

Google Gemini Text to Dialog trasforma un copione per due persone in un'unica traccia di dialogo con i modelli TTS Gemini 3.8 di Google. Ogni riga di `text` è un turno, scritta come `Name: text` con i nomi degli interlocutori impostati di seguito, e uno stile tra parentesi dopo il nome sostituisce lo stile di quell'interlocutore per una singola riga. A ciascuno dei due interlocutori viene assegnata una voce propria, scelta da un gruppo linguistico che elenca le voci in base all'accento nativo. Il nodo restituisce un file audio che contiene l'intera conversazione.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `model` | Il modello di sintesi vocale Gemini. Flash-Lite è più veloce e meno costoso, ma può saltare la parte finale di testi lunghi in cinese o giapponese e leggere in modo errato lunghi elenchi di numeri. (predefinito: `"gemini-3.8-flash-tts"`) | COMBO | Sì | `"gemini-3.8-flash-tts"`<br>`"gemini-3.8-flash-lite-tts"` |
| `text` | Il copione, una riga per turno come `Name: text`, usando i due nomi degli interlocutori indicati di seguito. Uno stile tra parentesi dopo il nome, come in `Mara (whispering): text`, si applica solo a quella riga; una riga senza nome continua il turno precedente. (predefinito: un esempio di due righe con Speaker 1 e Speaker 2) | STRING | Sì | 1 a 5000 caratteri |
| `speaker_1_name` | Il nome che identifica il primo interlocutore in `text`. Non può essere vuoto né contenere `:`, `(` o `)`. (predefinito: `"Speaker 1"`) | STRING | Sì | Qualsiasi testo lungo da 1 a 5000 caratteri senza `:`, `(` o `)` |
| `speaker_1_language` | Raggruppa le voci del primo interlocutore per accento nativo; selezionando un gruppo viene mostrato un selettore `voice`. (predefinito: `"English (US)"`) | DYNAMIC_COMBO | Sì | 53 gruppi di accento, ad es. `"English (US)"`, `"Chinese (Mandarin)"`, `"Spanish (Spain)"` |
| `speaker_1_style` | Lo stile applicato a ogni riga del primo interlocutore, a meno che la riga non ne imposti uno proprio. Lasciare vuoto per la resa naturale della voce. (predefinito: vuoto) | STRING | No | Qualsiasi testo |
| `speaker_2_name` | Il nome che identifica il secondo interlocutore in `text`. Deve essere diverso da `speaker_1_name`, non può essere vuoto e non può contenere `:`, `(` o `)`. (predefinito: `"Speaker 2"`) | STRING | Sì | Qualsiasi testo lungo da 1 a 5000 caratteri senza `:`, `(` o `)` |
| `speaker_2_language` | Raggruppa le voci del secondo interlocutore per accento nativo; selezionando un gruppo viene mostrato un selettore `voice`. (predefinito: `"English (US)"`) | DYNAMIC_COMBO | Sì | 53 gruppi di accento, ad es. `"English (US)"`, `"Chinese (Mandarin)"`, `"Spanish (Spain)"` |
| `speaker_2_style` | Lo stile applicato a ogni riga del secondo interlocutore, a meno che la riga non ne imposti uno proprio. Lasciare vuoto per la resa naturale della voce. (predefinito: vuoto) | STRING | No | Qualsiasi testo |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici a prescindere dal seed. (predefinito: 42) | INT | Sì | 0 a 2147483647 |

### Input di voce

Il gruppo linguistico di ciascun interlocutore apre un selettore:

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `voice` | La voce usata per quell'interlocutore, elencata con il genere e un tono in una parola, ad esempio `Charon (male, informative)`. Qualsiasi voce può leggere altre lingue, quindi il gruppo imposta solo l'accento con cui è stata registrata la voce. (predefinito: `"Kore (female, firm)"` per l'interlocutore 1, `"Charon (male, informative)"` per l'interlocutore 2) | COMBO | Sì | Tutte le voci del gruppo selezionato |

**Nota:** Ogni riga non vuota deve iniziare con uno dei due nomi degli interlocutori, oppure non avere alcun nome per continuare il turno precedente; un copione che inizia senza nome viene rifiutato. Il testo deve contenere almeno una riga dopo un nome, i testi più lunghi di 5.000 caratteri vengono rifiutati e i due nomi devono essere diversi, senza distinzione tra maiuscole e minuscole.

**Nota:** Uno stile per riga come `Mara (dry): text` ha la precedenza sull'input `style` di quell'interlocutore solo per quella riga; le righe senza uno stile tra parentesi usano lo `style` dell'interlocutore. Voce e stile appartengono all'interlocutore, non al turno, quindi entrambi gli interlocutori mantengono la propria voce per tutto il copione.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `audio` | Il dialogo generato come un unico file audio. | AUDIO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiTextToDialog/it.md)

---
**Source fingerprint (SHA-256):** `172df277fd1b994cc1d5c20a0250b772136622d6c82967cc7ce0467b0c59a0fa`
