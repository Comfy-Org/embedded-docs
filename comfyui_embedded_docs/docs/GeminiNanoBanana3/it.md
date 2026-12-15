# Gemini Nano Banana 3

Questo nodo genera o modifica immagini con il modello Gemini Nano Banana 3 di Google tramite l'API Comfy. Invia un prompt testuale per creare una nuova immagine oppure collega fino a 14 immagini di riferimento e una maschera facoltativa per modificarle. L'input `resolution` seleziona una dimensione di output predefinita (1K, 2K, 4K o 8K), ciascuna con il proprio rapporto d'aspetto, oppure una dimensione personalizzata in pixel.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `immagini` | Immagini di riferimento facoltative da modificare, fino a 14. Slot espandibile: collega `image_1` fino a `image_14`. | IMAGE | No | 0 a 14 immagini |
| `mask` | Dipingi in bianco ciò che deve cambiare nell'immagine 1, comprese le ombre, e descrivi solo quella modifica. Il grigio superiore al 50% conta come bianco, quindi i bordi morbidi non hanno effetto e la modifica può fondersi leggermente oltre il bordo. L'output mantiene la dimensione dell'immagine 1, ridimensionata nell'intervallo da 512 x 512 a 2048 x 2048 se necessario; `resolution` viene ignorato. | MASK | No | - |
| `prompt` | Prompt testuale che descrive l'immagine da generare o le modifiche da applicare. Non deve essere vuoto. (predefinito: vuoto) | STRING | Sì | N/A |
| `risoluzione` | Dimensione di output predefinita. `1K`, `2K`, `4K` e `8K` espongono ciascuno un input `aspect_ratio`; `custom` espone `width` e `height`. (predefinito: 1K) | DYNAMIC_COMBO | Sì | `"1K"`<br>`"2K"`<br>`"4K"`<br>`"8K"`<br>`"custom"` |
| `sfondo` | Gestione dello sfondo. `transparent` restituisce immagini con canale alfa; `auto` lascia decidere al modello. (predefinito: auto) | COMBO | Sì | `"auto"`<br>`"opaque"`<br>`"transparent"` |
| `livello_di_ragionamento` | Livello di ragionamento che il modello utilizza prima di rispondere. (predefinito: MEDIUM) | COMBO | Sì | `"MINIMAL"`<br>`"MEDIUM"`<br>`"HIGH"` |
| `seme` | Il modello ignora il seed. Modificalo per eseguire nuovamente il nodo con gli stessi input. (predefinito: 42) | INT | Sì | 0 a 18446744073709551615 |
| `modalità_di_risposta` | Determina il formato della risposta. `IMAGE` restituisce solo immagini; `IMAGE+TEXT` restituisce immagini e una risposta testuale. Parametro avanzato. | COMBO | Sì | `"IMAGE"`<br>`"IMAGE+TEXT"` |
| `prompt_di_sistema` | Istruzioni fondamentali che determinano il comportamento del modello. Per impostazione predefinita utilizza un prompt integrato che produce sempre un'immagine. Non viene inviato con una maschera: le modifiche con maschera di Google non accettano un prompt di sistema. Parametro avanzato. | STRING | No | N/A |
| `input_detail` | Quanto dettaglio il modello legge da ciascuna immagine di input. Raramente cambia i risultati; i livelli più alti costano leggermente di più. `auto` utilizza il valore predefinito di Google (`high`). Con una maschera, l'immagine 1 utilizza sempre il valore predefinito. (predefinito: `"auto"`) | COMBO | No | `"auto"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"ultra_high"` |

### Input di risoluzione predefinita (1K, 2K, 4K, 8K)

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `aspect_ratio` | Rapporto d'aspetto dell'output. `auto` lascia scegliere al modello; a 2K e superiori con immagini di input utilizza il rapporto della prima immagine quando tale rapporto è presente in questo elenco, altrimenti l'output segue la forma dell'input. (predefinito: auto) | COMBO | Sì | `"auto"`<br>`"1:1"`<br>`"2:3"`<br>`"3:2"`<br>`"3:4"`<br>`"4:3"`<br>`"4:5"`<br>`"5:4"`<br>`"9:16"`<br>`"16:9"`<br>`"21:9"`<br>`"1:4"`<br>`"4:1"`<br>`"1:8"`<br>`"8:1"` |

### Input di risoluzione personalizzata

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `width` | Larghezza dell'output in pixel. (predefinito: 1536) | INT | Sì | 512 a 5632 (passo 32) |
| `height` | Altezza dell'output in pixel. (predefinito: 1024) | INT | Sì | 512 a 5632 (passo 32) |

**Nota:** Con la risoluzione `custom`, larghezza × altezza non deve superare 2048 × 2048 pixel e il rapporto d'aspetto non deve superare 8:1. Le dimensioni che violano uno di questi limiti generano un errore.

**Nota:** Al massimo 14 immagini di riferimento possono essere collegate all'input `images`; superare questo limite genera un errore.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|-----------|
| `immagini` | L'immagine o le immagini generate o modificate. Le immagini della stessa dimensione vengono restituite in un unico batch; quando le dimensioni differiscono, ciascuna immagine viene restituita separatamente e i nodi successivi vengono eseguiti una volta per immagine. | IMAGE |
| `testo` | Testo restituito dal modello. Vuoto quando non viene restituito testo, ad esempio quando `response_modalities` è impostato su `IMAGE`. | STRING |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiNanoBanana3/it.md)

---
**Source fingerprint (SHA-256):** `3600c4450625dc3daae922ad6431267389772269441e08307e62b374fc4cfe0c`
