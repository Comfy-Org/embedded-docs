# HeyGen Decision (Choice)

Scegli una delle opzioni che hai definito per il testo, le immagini, l'audio o il video che colleghi, e ottieni in risposta l'opzione scelta, la sua posizione e un valore di confidenza. Collega `choice` a un nodo Branch i cui input riportano gli stessi nomi delle opzioni, oppure instrada in base a `option_index`. Un nodo Branch accetta al massimo 32 input, quindi per insiemi di opzioni più grandi usa `option_index` per l'instradamento.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `modello` | Modello da utilizzare. `heygen-decision-1-turbo` è più veloce e costa meno di `heygen-decision-1` (predefinito: `"heygen-decision-1"`). | COMBO | Sì | `"heygen-decision-1"`<br>`"heygen-decision-1-turbo"` |
| `domanda` | La domanda a cui rispondono le opzioni, fino a 5000 caratteri (predefinito: "What style is the image?"). | STRING | Sì | 1 a 5000 caratteri |
| `opzioni` | Un'opzione per riga, massimo 128 caratteri ciascuna. Gli spazi iniziali e finali di ogni riga vengono rimossi, quindi usa negli input di Branch i nomi già ripuliti. Aggiungi un'opzione come `other` per gli input che non rientrano in nessuna (predefinito: `photo`, `illustration`, `3d render`, `anime`, `sketch`, `other`). | STRING | Sì | 2 a 255 opzioni |
| `immagini` | Immagini da classificare, fino a 4 in totale, contando ogni frame di un batch. Sono numerate da `image_1` a `image_4` in ordine attraverso i socket. | IMAGE | No | Fino a 4 immagini |
| `audio_1` | Audio da classificare, fino a 30 minuti. | AUDIO | No | Fino a 30 minuti |
| `video_1` | Video da classificare, fino a 60 secondi. | VIDEO | No | Fino a 60 secondi |
| `testo` | Testo a cui si riferisce la domanda, ad esempio un prompt o una risposta di un LLM, fino a 20000 caratteri. | STRING | No | Fino a 20000 caratteri |

Fornisci da 2 a 255 opzioni, nessuna ripetuta e nessuna che differisca solo per maiuscole/minuscole, altrimenti il nodo genera un errore. Collega almeno un input da classificare e nominalo tramite socket all'interno della domanda, ad esempio "Quale stagione è mostrata in image_1?".

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|--------------|
| `choice` | L'opzione scelta, esattamente come scritta in `options`. | STRING |
| `option_index` | Posizione dell'opzione scelta in `options`, a partire da 0. | INT |
| `confidence` | Confidenza nella scelta, tra 0 e 1. | FLOAT |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HeyGenDecisionChoice/it.md)

---
**Source fingerprint (SHA-256):** `dd21b3b8021b8917e7ee4d120471974634ae6771ff17b0f49e9460f82a2fbe78`
