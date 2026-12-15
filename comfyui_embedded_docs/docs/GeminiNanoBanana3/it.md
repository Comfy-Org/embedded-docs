# Gemini Nano Banana 3

Questo nodo genera o modifica immagini con il modello Gemini Nano Banana 3 di Google tramite l'API Comfy. Invia un prompt testuale per creare una nuova immagine, oppure collega fino a 14 immagini di riferimento per modificarle. L'input `resolution` seleziona una dimensione di output preimpostata (1K, 2K, 4K o 8K), ciascuna con il proprio rapporto d'aspetto, oppure una dimensione personalizzata in pixel.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `images` | Immagini di riferimento facoltative da modificare, fino a 14. Slot espandibile: collega da `image_1` a `image_14`. | IMAGE | No | 0 a 14 immagini |
| `prompt` | Prompt testuale che descrive l'immagine da generare o le modifiche da applicare. Non deve essere vuoto. (predefinito: vuoto) | STRING | Sì | N/A |
| `resolution` | Dimensione di output preimpostata. `1K`, `2K`, `4K` e `8K` espongono ciascuna un input `aspect_ratio`; `custom` espone `width` e `height`. (predefinito: 1K) | DYNAMIC_COMBO | Sì | `"1K"`<br>`"2K"`<br>`"4K"`<br>`"8K"`<br>`"custom"` |
| `background` | Gestione dello sfondo. `transparent` restituisce immagini con canale alfa; `auto` consente al modello di decidere. (predefinito: auto) | COMBO | Sì | `"auto"`<br>`"opaque"`<br>`"transparent"` |
| `thinking_level` | Livello di ragionamento utilizzato dal modello prima di rispondere. (predefinito: MEDIUM) | COMBO | Sì | `"MINIMAL"`<br>`"MEDIUM"`<br>`"HIGH"` |
| `seed` | Il modello ignora il seed. Modificalo per eseguire di nuovo il nodo con gli stessi input. (predefinito: 42) | INT | Sì | 0 a 18446744073709551615 |
| `response_modalities` | Determina il formato della risposta. `IMAGE` restituisce solo immagini; `IMAGE+TEXT` restituisce immagini e una risposta testuale. Parametro avanzato. | COMBO | Sì | `"IMAGE"`<br>`"IMAGE+TEXT"` |
| `system_prompt` | Istruzioni di base che determinano il comportamento del modello. Il valore predefinito è un prompt integrato che produce sempre un'immagine. Parametro avanzato. | STRING | No | N/A |

### Input per risoluzione preimpostata (1K, 2K, 4K, 8K)

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `aspect_ratio` | Rapporto d'aspetto dell'output. `auto` consente al modello di scegliere; a 2K e superiori con immagini di input, usa il rapporto della prima immagine quando tale rapporto è presente in questo elenco; in caso contrario, l'output segue la forma dell'input. (predefinito: auto) | COMBO | Sì | `"auto"`<br>`"1:1"`<br>`"2:3"`<br>`"3:2"`<br>`"3:4"`<br>`"4:3"`<br>`"4:5"`<br>`"5:4"`<br>`"9:16"`<br>`"16:9"`<br>`"21:9"`<br>`"1:4"`<br>`"4:1"`<br>`"1:8"`<br>`"8:1"` |

### Input per risoluzione personalizzata

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `width` | Larghezza dell'output in pixel. (predefinito: 1536) | INT | Sì | 512 a 5632 (passo 32) |
| `height` | Altezza dell'output in pixel. (predefinito: 1024) | INT | Sì | 512 a 5632 (passo 32) |

**Nota:** Con la risoluzione `custom`, larghezza × altezza non deve superare 2048 × 2048 pixel e il rapporto d'aspetto non deve superare 8:1. Le dimensioni che violano uno di questi limiti generano un errore.

**Nota:** È possibile collegare al massimo 14 immagini di riferimento all'input `images`; superare questo limite genera un errore.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `images` | L'immagine o le immagini generate o modificate. Le immagini della stessa dimensione vengono restituite come un unico batch; quando le dimensioni differiscono, ogni immagine viene restituita separatamente e i nodi successivi vengono eseguiti una volta per immagine. | IMAGE |
| `text` | Testo restituito dal modello. Vuoto quando non viene restituito alcun testo, ad esempio quando `response_modalities` è impostato su `IMAGE`. | STRING |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiNanoBanana3/it.md)

---
**Source fingerprint (SHA-256):** `4d2036730548cc9c0cdd6d57a3db491c3efabb4884e2db0af33bc72cb3ab36c4`
