# Kling 4.5 Draft to Final

Esegue il rendering di una bozza Kling 4.5 a 480p come lo stesso video a 1080p, con le stesse inquadrature, movimento e audio. Fornisci l'output `draft_id` di un'esecuzione Kling 4.5 Text to Video o Image to Video a 480p, oppure un ID bozza incollato. Ogni esecuzione viene fatturata di nuovo alla tariffa 1080p per la durata della bozza.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `model` | Selettore del modello. `"kling-4.5-preview"` finalizza le bozze a 1080p. Selezionando un modello vengono mostrati i relativi input di seguito. | DYNAMIC_COMBO | Sì | `"kling-4.5-preview"` |

### Input di kling-4.5-preview

Questi input vengono visualizzati quando `model` è impostato su `"kling-4.5-preview"`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `draft_id` | L'output `draft_id` di un'esecuzione Kling 4.5 Text to Video o Image to Video a 480p, oppure un ID bozza incollato. Imposta il controllo seed di quel nodo Text to Video o Image to Video su fisso prima di generare la bozza; cambiare il controllo in seguito non ripristina il seed esaminato, quindi l'esecuzione successiva genera una nuova bozza invece di riutilizzare quella esaminata. È possibile finalizzare solo una bozza generata da questo account negli ultimi 14 giorni. Predefinito: stringa vuota. | STRING | Sì | - |
| `resolution` | Risoluzione del video finale renderizzato. Kling 4.5 Draft to Final esegue il rendering solo a 1080p. | COMBO | Sì | `"1080p"` |

**Vincoli e comportamento:**

* Il `draft_id` deve essere una stringa non vuota.
* È possibile finalizzare solo una bozza generata dall'account corrente negli ultimi 14 giorni.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `video` | Il video generato, scaricato dal provider al completamento dell'attività. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45DraftToFinalNode/it.md)

---
**Source fingerprint (SHA-256):** `3b717e33919589b86b6da0ce1d31e932a4bca1b87c6b5c161ad786dcbac594e2`
