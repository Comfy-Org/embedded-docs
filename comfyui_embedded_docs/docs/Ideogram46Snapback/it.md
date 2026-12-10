# Ideogram 4.6 Snapback

Il nodo Ideogram 4.6 Snapback ripristina dal riferimento i pixel che una modifica non ha cambiato, così le aree invariate non derivano nel corso di modifiche ripetute. Un pixel viene considerato modificato quando la sua differenza sfocata raggiunge `change_threshold`, e le aree modificate vengono fuse nuovamente con la modifica tramite un bordo sfumato. Il nodo elabora una modifica che corrisponde già alla dimensione del riferimento e una che corrisponde alla dimensione del riferimento arrotondata per difetto a multipli di 32, che viene prima ridimensionata alla dimensione del riferimento; qualsiasi altra dimensione passa invariata. I pixel non modificati vengono copiati dal riferimento, tranne lungo il bordo sfumato attorno alle aree modificate, dove una parte della modifica resta mescolata.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `immagine` | La modifica decodificata. | IMAGE | Sì | N/A |
| `riferimento` | L'immagine da modificare, ovvero il primo riferimento della modifica. | IMAGE | Sì | N/A |
| `maschera` | Aree che mantengono sempre i pixel modificati. Un valore di maschera superiore a 0.5 contrassegna un pixel come modificato; con `shade_match` abilitato, tali pixel mantengono la modifica con i colori spostati anziché necessariamente i loro colori originali. | MASK | No | N/A |
| `change_threshold` | Differenza media RGB sulla scala da 0 a 255, misurata dopo la sfocatura, a partire dalla quale un pixel viene considerato modificato (predefinito: 15.0). Parametro avanzato. | FLOAT | Sì | 0.0 a 255.0 (passo: 0.5) |
| `sfocatura` | Sigma gaussiana, in pixel, dell'immagine di differenza misurata prima della soglia (predefinito: 8.0). Parametro avanzato. | FLOAT | Sì | 0.0 a 64.0 (passo: 0.5) |
| `sfumatura` | Larghezza in pixel della fusione dalle aree modificate al riferimento (predefinito: 60.0). Parametro avanzato. | FLOAT | Sì | 0.0 a 512.0 (passo: 1.0) |
| `shade_match` | Sposta i colori della modifica per corrispondere al riferimento appena fuori dalle aree modificate (predefinito: True). Parametro avanzato. | BOOLEAN | Sì | True<br>False |

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `image` | L'immagine modificata, con i pixel non modificati presi dal riferimento, tranne lungo il bordo sfumato attorno alle aree modificate, che conserva parte della modifica. | IMAGE |

## Vincoli e limitazioni

- Quando nessun pixel raggiunge la soglia e non è collegata alcuna maschera superiore a 0.5, il riferimento viene restituito invariato.
- La corrispondenza delle tonalità richiede più di 50 pixel nell'anello attorno alle aree modificate; un anello di esattamente 50 pixel non riceve alcuno spostamento di colore.
- La prima immagine del batch di riferimento viene usata per ogni immagine del batch, e le maschere vengono abbinate per indice, con l'ultima maschera riutilizzata per le immagini in eccesso.
- Un `sfocatura` elevato fallisce sulle immagini piccole: il kernel di sfocatura è largo circa `blur * 8 + 1` pixel e il suo riempimento per riflessione deve essere inferiore alla dimensione dell'immagine, quindi `sfocatura` 64 su un'immagine 256×256 genera un errore. Riduci `sfocatura` in questi casi.

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46Snapback/it.md)

---
**Source fingerprint (SHA-256):** `26aea1d416009557e88680fb8e3f1c6ec8f0851f046a98f6b0aff0e54c895cd8`
