# Google Gemini Decision (Pick Image)

Scegli l'immagine migliore da un batch. Collega `index` a Get Image from Batch per mantenere l'immagine scelta, in modo che il resto del workflow venga eseguito solo sull'immagine selezionata.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `modello` | Modello da utilizzare (predefinito: `"gemini-decision-2"`). | COMBO | Sì | `"gemini-decision-2"`<br>`"gemini-decision-1"` |
| `domanda` | Quale immagine scegliere (predefinito: "Which image best matches the prompt in text? If there is no text, which image has the best quality?"). | STRING | Sì | 1 a 5000 caratteri |
| `immagini` | Le immagini tra cui scegliere, come batch o come singolo batch di frame. | IMAGE | Sì | 2 a 64 immagini |
| `testo` | Testo a cui si riferisce la domanda, ad esempio il prompt con cui sono state create le immagini, fino a 20000 caratteri. | STRING | No | Fino a 20000 caratteri |

Il nodo richiede da 2 a 64 immagini e genera un errore con una singola immagine. Collega `text` quando la scelta deve seguire un prompt anziché basarsi solo sulla qualità dell'immagine.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `indice` | Posizione dell'immagine selezionata nel batch, a partire da 0. | INT |
| `confidenza` | Confidenza nella scelta, tra 0 e 1. | FLOAT |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiDecisionPickImage/it.md)

---
**Source fingerprint (SHA-256):** `cca94f4065d6e418d0858a3e36eb2b2f8a60a69ee748c871dfb2c1a1c10bbbbe`
