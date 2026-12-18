# Immagine Quiver in SVG

Vettorializza un'immagine raster in una grafica vettoriale scalabile (SVG) con Quiver AI. L'immagine viene inviata all'API di Quiver AI, che restituisce il risultato vettorializzato.

La selezione di un `model` mostra i parametri specifici del modello elencati di seguito.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `modello` | Modello da utilizzare per la vettorializzazione SVG. | DYNAMIC_COMBO | Sì | `"arrow-2"`<br>`"arrow-2-telos"`<br>`"arrow-2.5"`<br>`"arrow-2.5-telos"` |
| `image` | Immagine di input da vettorializzare. | IMAGE | Sì | N/D |
| `auto_crop` | Ritaglia automaticamente sul soggetto dominante. Parametro avanzato (predefinito: False). | BOOLEAN | Sì | `True`<br>`False` |
| `target_size` | Ridimensionamento quadrato applicato all'immagine di input prima della vettorializzazione, in pixel. 0 mantiene la dimensione sorgente, che si vettorializza in modo più pulito rispetto a forzare un ridimensionamento; qualsiasi altro valore inferiore a 128 viene limitato a 128. Questo non imposta la tela di output; usare `width` e `height` a tale scopo. Parametro avanzato (predefinito: 0). | INT | Sì | 0 a 4096 |
| `width` | Larghezza della tela SVG di output (viewBox), in unità utente. Impostare sia `width` sia `height` per controllare dimensione e proporzioni dell'output; lasciare uno dei due a 0 per consentire al modello di scegliere, il che di solito produce una tela quadrata. Parametro avanzato (predefinito: 0). | INT | Sì | 0 a 8192 |
| `height` | Altezza della tela SVG di output (viewBox), in unità utente. Impostare sia `width` sia `height` per controllare dimensione e proporzioni dell'output; lasciare uno dei due a 0 per consentire al modello di scegliere, il che di solito produce una tela quadrata. Parametro avanzato (predefinito: 0). | INT | Sì | 0 a 8192 |
| `seed` | Seed per determinare se il nodo deve essere rieseguito; i risultati effettivi sono non deterministici indipendentemente dal valore del seed. Questo parametro ha la funzionalità «control after generate» (predefinito: 42). | INT | Sì | 0 a 2147483647 |

### Input specifici del modello

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `reasoning_effort` | Quanto ragionamento il modello impiega prima di disegnare. Livelli più alti migliorano il dettaglio e costano più token. (predefinito: `"high"`). | COMBO | Sì | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"` |
| `temperature` | Controllo della casualità. Valori più alti aumentano la casualità. Non utilizzato dai modelli `"arrow-2-telos"` o `"arrow-2.5-telos"`. Parametro avanzato (predefinito: 1.0). | FLOAT | Sì | 0.0 a 2.0 (passo 0.1) |
| `top_p` | Parametro di campionamento nucleus. Non utilizzato dai modelli `"arrow-2-telos"` o `"arrow-2.5-telos"`. Parametro avanzato (predefinito: 1.0). | FLOAT | Sì | 0.05 a 1.0 (passo 0.05) |
| `presence_penalty` | Penalità di presenza dei token. Non utilizzato dai modelli `"arrow-2-telos"` o `"arrow-2.5-telos"`. Parametro avanzato (predefinito: 0.0). | FLOAT | Sì | -2.0 a 2.0 (passo 0.1) |

**Nota:** `target_size` viene applicato prima della vettorializzazione e non modifica la tela di output. Lasciare `width` o `height` a 0 per consentire al modello di scegliere la dimensione della tela.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `SVG` | L'output SVG vettorializzato. | SVG |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/QuiverImageToSVGNodeV2/it.md)

---
**Source fingerprint (SHA-256):** `3531975fd46f5514e6d13b73bbbda413b7a08d8e36afeea73945ae7ea68d7216`
