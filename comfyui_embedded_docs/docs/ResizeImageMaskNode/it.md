# Ridimensiona Immagine/Maschera

Il nodo Resize Image/Mask fornisce diversi metodi per modificare le dimensioni di un'immagine o maschera di input. Può ridimensionare tramite un moltiplicatore, impostare dimensioni specifiche, adattarsi alle dimensioni di un altro input oppure regolare in base al numero di pixel, usando vari metodi di interpolazione per la qualità.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `input` | L'immagine o la maschera da ridimensionare. | IMAGE o MASK | Sì | N/D |
| `tipo_ridimensionamento` | Il metodo utilizzato per determinare la nuova dimensione. I parametri obbligatori cambiano in base al tipo selezionato. | COMBO | Sì | `SCALE_BY`<br>`SCALE_DIMENSIONS`<br>`SCALE_LONGER_DIMENSION`<br>`SCALE_SHORTER_DIMENSION`<br>`SCALE_WIDTH`<br>`SCALE_HEIGHT`<br>`SCALE_TOTAL_PIXELS`<br>`MATCH_SIZE`<br>`SCALE_TO_MULTIPLE`<br>`STRETCH_TO_MULTIPLE` |
| `multiplier` | Il fattore di ridimensionamento. Obbligatorio quando `tipo_ridimensionamento` è `SCALE_BY` (predefinito: 1.00). | FLOAT | No | 0.01 a 8.0 |
| `width` | La larghezza target in pixel. Obbligatorio quando `tipo_ridimensionamento` è `SCALE_DIMENSIONS` o `SCALE_WIDTH` (predefinito: 512). | INT | No | 0 a 16384 |
| `height` | L'altezza target in pixel. Obbligatorio quando `tipo_ridimensionamento` è `SCALE_DIMENSIONS` o `SCALE_HEIGHT` (predefinito: 512). | INT | No | 0 a 16384 |
| `crop` | Il metodo di ritaglio da applicare quando le dimensioni non corrispondono al rapporto d'aspetto. Disponibile solo quando `tipo_ridimensionamento` è `SCALE_DIMENSIONS` o `MATCH_SIZE` (predefinito: "center"). | COMBO | No | `"disabled"`<br>`"center"` |
| `longer_size` | La dimensione target per il lato più lungo dell'immagine. Obbligatorio quando `tipo_ridimensionamento` è `SCALE_LONGER_DIMENSION` (predefinito: 512). | INT | No | 0 a 16384 |
| `shorter_size` | La dimensione target per il lato più corto dell'immagine. Obbligatorio quando `tipo_ridimensionamento` è `SCALE_SHORTER_DIMENSION` (predefinito: 512). | INT | No | 0 a 16384 |
| `megapixels` | Il numero totale target di megapixel. Obbligatorio quando `tipo_ridimensionamento` è `SCALE_TOTAL_PIXELS` (predefinito: 1.0). | FLOAT | No | 0.01 a 16.0 |
| `match` | Un'immagine o una maschera le cui dimensioni verranno eguagliate ridimensionando l'input. Obbligatorio quando `tipo_ridimensionamento` è `MATCH_SIZE`. | IMAGE o MASK | No | N/D |
| `multiple` | Il numero per cui rendere divisibili larghezza e altezza; utile per l'allineamento dei latent (ad es. 8 o 64). Obbligatorio quando `tipo_ridimensionamento` è `SCALE_TO_MULTIPLE` o `STRETCH_TO_MULTIPLE` (predefinito: 8). `SCALE_TO_MULTIPLE` ridimensiona alla dimensione arrotondata per difetto al multiplo più vicino, che non è mai maggiore dell'input, ed esegue un ritaglio centrale a tale dimensione; restituisce l'input invariato quando una dimensione è inferiore a `multiple`. `STRETCH_TO_MULTIPLE` ridimensiona ciascuna dimensione per difetto al multiplo più vicino senza ritagliare, ma mai al di sotto di `multiple`. Una dimensione inferiore a `multiple` viene portata a `multiple`. | INT | No | 1 a 16384 |
| `metodo_scala` | L'algoritmo di interpolazione utilizzato per il ridimensionamento (predefinito: "area"). | COMBO | Sì | `"nearest-exact"`<br>`"bilinear"`<br>`"area"`<br>`"bicubic"`<br>`"lanczos"`<br>`"ravu"` |

**Nota:** Il parametro `crop` è disponibile e rilevante solo quando `tipo_ridimensionamento` è impostato su `SCALE_DIMENSIONS` o `MATCH_SIZE`. Quando si utilizzano `SCALE_WIDTH` o `SCALE_HEIGHT`, l'altra dimensione viene ridimensionata automaticamente per mantenere il rapporto d'aspetto originale.

## Output

| Nome output | Descrizione | Tipo di dati |
| --- | --- | --- |
| `ridimensionato` | L'immagine o la maschera ridimensionata, corrispondente al tipo di dati dell'input. | IMAGE o MASK |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ResizeImageMaskNode/it.md)

---
**Source fingerprint (SHA-256):** `6155e5d5d98a2c7b14099bb42f4234f8da1a0fe714a10c16096546fbf6ad0a8c`
