# Ridimensiona Immagine/Maschera

Il nodo Resize Image/Mask fornisce diversi metodi per modificare le dimensioni di un'immagine o maschera di input. Può ridimensionare tramite un fattore moltiplicativo, impostare dimensioni specifiche, adattare alla dimensione di un altro input o regolare in base al conteggio dei pixel, utilizzando vari metodi di interpolazione per la qualità.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `input` | L'immagine o la maschera da ridimensionare. | IMAGE o MASK | Sì | N/A |
| `tipo_ridimensionamento` | Il metodo usato per determinare la nuova dimensione. I parametri richiesti cambiano in base al tipo selezionato. | COMBO | Sì | `SCALE_BY`<br>`SCALE_DIMENSIONS`<br>`SCALE_LONGER_DIMENSION`<br>`SCALE_SHORTER_DIMENSION`<br>`SCALE_WIDTH`<br>`SCALE_HEIGHT`<br>`SCALE_TOTAL_PIXELS`<br>`MATCH_SIZE`<br>`SCALE_TO_MULTIPLE`<br>`STRETCH_TO_MULTIPLE` |
| `multiplier` | Il fattore di scala. Richiesto quando `resize_type` è `SCALE_BY` (predefinito: 1.00). | FLOAT | No | 0.01 a 8.0 |
| `width` | La larghezza di destinazione in pixel. Richiesto quando `resize_type` è `SCALE_DIMENSIONS` o `SCALE_WIDTH` (predefinito: 512). | INT | No | 0 a 8192 |
| `height` | L'altezza di destinazione in pixel. Richiesto quando `resize_type` è `SCALE_DIMENSIONS` o `SCALE_HEIGHT` (predefinito: 512). | INT | No | 0 a 8192 |
| `crop` | Il metodo di ritaglio da applicare quando le dimensioni non corrispondono al rapporto d'aspetto. Disponibile solo quando `resize_type` è `SCALE_DIMENSIONS` o `MATCH_SIZE` (predefinito: "center"). | COMBO | No | `"disabled"`<br>`"center"` |
| `longer_size` | La dimensione di destinazione per il lato più lungo dell'immagine. Richiesto quando `resize_type` è `SCALE_LONGER_DIMENSION` (predefinito: 512). | INT | No | 0 a 8192 |
| `shorter_size` | La dimensione di destinazione per il lato più corto dell'immagine. Richiesto quando `resize_type` è `SCALE_SHORTER_DIMENSION` (predefinito: 512). | INT | No | 0 a 8192 |
| `megapixels` | Il numero totale di megapixel di destinazione. Richiesto quando `resize_type` è `SCALE_TOTAL_PIXELS` (predefinito: 1.0). | FLOAT | No | 0.01 a 16.0 |
| `match` | Un'immagine o una maschera le cui dimensioni verranno usate come destinazione per il ridimensionamento dell'input. Richiesto quando `resize_type` è `MATCH_SIZE`. | IMAGE o MASK | No | N/A |
| `multiple` | Il numero per cui larghezza e altezza vengono rese divisibili; utile per l'allineamento ai latenti (ad es. 8 o 64). Richiesto quando `resize_type` è `SCALE_TO_MULTIPLE` o `STRETCH_TO_MULTIPLE` (predefinito: 8). `SCALE_TO_MULTIPLE` ridimensiona verso l'alto fino a coprire la dimensione di destinazione e ritaglia al centro per tornare a essa, mantenendo il rapporto d'aspetto; `STRETCH_TO_MULTIPLE` ridimensiona al multiplo inferiore più vicino senza ritaglio. | INT | No | 1 a 8192 |
| `metodo_scala` | L'algoritmo di interpolazione usato per il ridimensionamento (predefinito: "area"). | COMBO | Sì | `"nearest-exact"`<br>`"bilinear"`<br>`"area"`<br>`"bicubic"`<br>`"lanczos"` |

**Nota:** Il parametro `crop` è disponibile e rilevante solo quando `resize_type` è impostato su `SCALE_DIMENSIONS` o `MATCH_SIZE`. Quando si utilizzano `SCALE_WIDTH` o `SCALE_HEIGHT`, l'altra dimensione viene ridimensionata automaticamente per mantenere il rapporto d'aspetto originale.

## Output

| Nome output | Descrizione | Tipo di dati |
| --- | --- | --- |
| `resized` | L'immagine o la maschera ridimensionata, corrispondente al tipo di dati dell'input. | IMAGE o MASK |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ResizeImageMaskNode/it.md)

---
**Source fingerprint (SHA-256):** `0f6b000be5f521addefd0eb2b0bbb2852c3b11627ebd8a8279ebc3d31b2017c8`
