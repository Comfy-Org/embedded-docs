# Google Gemini Text to Speech

Google Gemini Text to Speech converte il testo scritto in audio parlato con i modelli TTS Gemini 3.8 di Google. Il testo viene pronunciato parola per parola, fino a 5.000 caratteri, e i tag inline come `<laugh>`, `<sigh>` o `<short pause>` vengono eseguiti come suoni. La resa viene impostata separatamente con `style`, e la voce viene scelta da un gruppo linguistico che elenca le voci per accento nativo. Il nodo restituisce un singolo file audio.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `model` | Il modello text-to-speech di Gemini. Flash-Lite è più veloce ed economico, ma può saltare la fine di testi lunghi in cinese o giapponese e leggere male lunghi elenchi di numeri. (predefinito: `"gemini-3.8-flash-tts"`) | COMBO | Sì | `"gemini-3.8-flash-tts"`<br>`"gemini-3.8-flash-lite-tts"` |
| `text` | Il testo da pronunciare, letto parola per parola. I tag come `<laugh>`, `<sigh>` o `<short pause>` vengono eseguiti come suoni, mentre un'indicazione come "cheerfully" viene letta ad alta voce, quindi inserisci le indicazioni in `style`. (predefinito: "Welcome to ComfyUI. Today we will build a simple workflow together, one node at a time.") | STRING | Sì | da 1 a 5000 caratteri |
| `language` | Raggruppa le voci per accento nativo. Selezionando un gruppo viene mostrato un selettore `voice` con le voci registrate in quella lingua. (predefinito: `"English (US)"`) | DYNAMIC_COMBO | Sì | `"English (US)"`<br>`"Amharic"`<br>`"Arabic (Egypt)"`<br>`"Arabic (Modern Standard)"`<br>`"Bengali"`<br>`"Chinese (Cantonese)"`<br>`"Chinese (Mandarin)"`<br>`"Czech"`<br>`"Dutch"`<br>`"English (Australia)"`<br>`"English (Canada)"`<br>`"English (India)"`<br>`"English (Ireland)"`<br>`"English (Kenya)"`<br>`"English (New Zealand)"`<br>`"English (Philippines)"`<br>`"English (South Africa)"`<br>`"English (UK)"`<br>`"Filipino"`<br>`"French (Canada)"`<br>`"French (France)"`<br>`"German (Germany)"`<br>`"German (Switzerland)"`<br>`"Greek"`<br>`"Gujarati"`<br>`"Hindi"`<br>`"Indonesian"`<br>`"Italian"`<br>`"Japanese"`<br>`"Javanese"`<br>`"Kannada"`<br>`"Korean"`<br>`"Malay"`<br>`"Malayalam"`<br>`"Marathi"`<br>`"Nepali"`<br>`"Persian"`<br>`"Polish"`<br>`"Portuguese (Brazil)"`<br>`"Portuguese (Portugal)"`<br>`"Punjabi"`<br>`"Romanian"`<br>`"Russian"`<br>`"Spanish (Latin America)"`<br>`"Spanish (Spain)"`<br>`"Swahili"`<br>`"Tamil"`<br>`"Telugu"`<br>`"Thai"`<br>`"Turkish"`<br>`"Ukrainian"`<br>`"Urdu"`<br>`"Vietnamese"` |
| `style` | Come deve essere resa la battuta, ad esempio "warm and calm" o "whispering". Lascia vuoto per la resa naturale della voce. (predefinito: vuoto) | STRING | No | Qualsiasi testo |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati sono non deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | da 0 a 2147483647 |

### Input della voce

Selezionando un gruppo linguistico qui sopra si apre un selettore:

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `voice` | La voce usata per la battuta, elencata con il genere e un tono in una parola, ad esempio `Kore (female, firm)`. Qualsiasi voce può leggere altre lingue, quindi una voce English (US) che parla cinese mantiene il suo accento. (predefinito: `"Kore (female, firm)"` per English (US)) | COMBO | Sì | Ogni voce del gruppo selezionato |

**Nota:** Ogni gruppo linguistico elenca le proprie voci, da 2 per l'amarico a oltre 300 per l'inglese (USA); il selettore mostra il gruppo selezionato, e il set completo è di 2.150 voci. L'input `text` non deve essere vuoto, e il testo più lungo di 5.000 caratteri viene rifiutato.

**Nota:** I tag all'interno di `text` vengono eseguiti come suoni, ma tutto il resto viene pronunciato, incluse le parole che sembrano un'indicazione di resa. Le parole di stile vanno in `style`, che viene passato al modello come istruzione di resa e rimosso prima dell'invio.

## Output

| Nome dell'output | Descrizione | Tipo di dati |
|------------------|-------------|--------------|
| `audio` | Il parlato generato come file audio. | AUDIO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiTextToSpeech/it.md)

---
**Source fingerprint (SHA-256):** `dd7c6ec2bfa27622843165e13a7ad9dbdabdc26e7dec554fc3b69c93852dc6a5`
