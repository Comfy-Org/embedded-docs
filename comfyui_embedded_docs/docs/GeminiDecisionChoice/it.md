# Google Gemini Decision (Choice)

Scegli una delle tue opzioni per il testo, le immagini, l'audio o il video che colleghi e ottieni l'opzione scelta, la sua posizione e un valore di confidenza. Collega `choice` a un nodo Branch i cui input riportano gli stessi nomi delle opzioni, oppure instrada su `option_index`. Un nodo Branch accetta al massimo 32 input, quindi per set di opzioni più grandi usa `option_index` per l'instradamento.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `modello` | Modello da utilizzare (predefinito: `"gemini-decision-2"`). | COMBO | Sì | `"gemini-decision-2"`<br>`"gemini-decision-1"` |
| `domanda` | La domanda a cui rispondono le opzioni, fino a 5000 caratteri (predefinito: "What style is the image?"). | STRING | Sì | 1 a 5000 caratteri |
| `opzioni` | Un'opzione per riga, usata esattamente come digitata, fino a 128 caratteri ciascuna. Aggiungi un'opzione come `other` per input che non rientrano in nessuna di esse (predefinito: `photo`, `illustration`, `3d render`, `anime`, `sketch`, `other`). | STRING | Sì | 2 a 255 opzioni |
| `immagini` | Immagini da classificare, fino a 16 tramite gli slot espandibili (`image_1` ... `image_16`). Un'immagine in batch conta una volta per immagine. | IMAGE | No | Fino a 16 immagini |
| `audio` | Clip audio da classificare. | AUDIO | No | - |
| `video` | Clip video da classificare. | VIDEO | No | - |
| `testo` | Testo a cui si riferisce la domanda, ad esempio un prompt o una risposta di un LLM, fino a 20000 caratteri. | STRING | No | Fino a 20000 caratteri |

Fornisci almeno 2 e al massimo 255 opzioni e non elencarne nessuna due volte; in caso contrario il nodo genera un errore. Collega almeno uno tra `text`, `images`, `audio` o `video` e denomina più immagini `image_1`, `image_2` e così via all'interno della domanda.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `scelta` | L'opzione scelta, esattamente come scritta in `options`. | STRING |
| `option_index` | Posizione dell'opzione scelta in `options`, a partire da 0. | INT |
| `confidenza` | Confidenza nella scelta, tra 0 e 1. | FLOAT |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiDecisionChoice/it.md)

---
**Source fingerprint (SHA-256):** `4cc3e94ad826f54783241aa4cd85f20428c51e8ab8def7b4bcbc707d437b91a8`
