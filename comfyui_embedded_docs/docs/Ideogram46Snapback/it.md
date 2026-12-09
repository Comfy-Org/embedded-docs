# Ideogram 4.6 Snapback

Il nodo Ideogram 4.6 Snapback ripristina dall'immagine di riferimento i pixel che una modifica non ha cambiato, così le aree non modificate non si alterano progressivamente con modifiche ripetute. Le aree modificate vengono individuate come una differenza sfocata superiore a `change_threshold` e ricomposte nella modifica con un bordo sfumato. Una modifica generata alla dimensione del riferimento arrotondata per difetto a multipli di 32 viene prima ridimensionata alla dimensione del riferimento; le immagini di qualsiasi altra dimensione passano invariate.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `image` | La modifica decodificata. | IMAGE | Sì | N/A |
| `reference` | L'immagine in fase di modifica, ovvero il primo riferimento della modifica. | IMAGE | Sì | N/A |
| `mask` | Aree che mantengono sempre i pixel modificati. | MASK | No | N/A |
| `change_threshold` | Differenza media RGB sulla scala da 0 a 255, misurata dopo la sfocatura, a partire dalla quale un pixel viene considerato modificato (predefinito: 15.0). Input avanzato. | FLOAT | Sì | 0.0 a 255.0 (passo: 0.5) |
| `blur` | Sigma gaussiana, in pixel, dell'immagine di differenza misurata prima della soglia (predefinito: 8.0). Input avanzato. | FLOAT | Sì | 0.0 a 64.0 (passo: 0.5) |
| `feather` | Larghezza in pixel della fusione dalle aree modificate verso il riferimento (predefinito: 60.0). Input avanzato. | FLOAT | Sì | 0.0 a 512.0 (passo: 1.0) |
| `shade_match` | Allinea i colori della modifica a quelli del riferimento appena all'esterno delle aree modificate (predefinito: True). Input avanzato. | BOOLEAN | Sì | True<br>False |

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `image` | L'immagine modificata con i pixel non modificati ripristinati dal riferimento. | IMAGE |

## Vincoli e limitazioni

- Quando nessun pixel supera la soglia e non è collegata alcuna maschera, il riferimento viene restituito invariato.
- L'allineamento delle tonalità richiede più di 50 pixel nell'anello attorno alle aree modificate; le regioni modificate più piccole vengono fuse senza la correzione del colore.
- La prima immagine del batch di riferimento viene utilizzata per ogni immagine del batch, e le maschere vengono abbinate per indice, con l'ultima maschera riutilizzata per le immagini aggiuntive.

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46Snapback/it.md)

---
**Source fingerprint (SHA-256):** `26aea1d416009557e88680fb8e3f1c6ec8f0851f046a98f6b0aff0e54c895cd8`
