# Rodin 3D Gen-2.5 - Da immagine a 3D

## Panoramica

Questo nodo genera un modello 3D da una a cinque immagini di riferimento utilizzando l'API Rodin Gen-2.5. Puoi scegliere tra le modalità di qualità Fast, Regular o Extreme-High per bilanciare velocità di generazione e costo.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `immagini` | Da una a cinque immagini di input. Quando vengono fornite più immagini, la prima viene utilizzata per i materiali. | IMAGE | Sì | 1 a 5 immagini |
| `modalità` | La modalità di qualità della generazione. Le modalità di qualità superiore producono risultati migliori ma costano di più. | COMBO | Sì | `"Fast"`<br>`"Regular"`<br>`"Extreme-High"` |
| `materiale` | Il tipo di materiale per il modello 3D generato. | COMBO | Sì | `"PBR"`<br>`"Matte"` |
| `formato_file_geometria` | Il formato del file di output per la geometria del modello 3D. | COMBO | Sì | `"glb"`<br>`"obj"`<br>`"stl"`<br>`"usdz"` |
| `modalità_texture` | La modalità di generazione della texture. "Original" preserva le texture di input, "Clean" le rimuove e "Style" applica una texture stilizzata. | COMBO | Sì | `"Original"`<br>`"Clean"`<br>`"Style"` |
| `seed` | Un seed casuale per risultati riproducibili. Usa lo stesso seed per ottenere lo stesso output. | INT | Sì | 0 a 2147483647 |
| `TAPose` | Se applicare la T-pose al modello generato. | BOOLEAN | Sì | True / False |
| `texture_hd` | Se generare una mappa di texture ad alta definizione. | BOOLEAN | Sì | True / False |
| `texture_delight` | Se rimuovere l'illuminazione dalle immagini di input prima della generazione della texture. | BOOLEAN | Sì | True / False |
| `usa_alpha_originale` | Se utilizzare il canale alfa originale dalle immagini di input. | BOOLEAN | Sì | True / False |
| `addon_highpack` | Se generare una versione ad alto numero di poligoni del modello in aggiunta a quella standard. | BOOLEAN | Sì | True / False |
| `larghezza_bbox` | La larghezza del bounding box per il modello generato, in centimetri. | INT | Sì | 1 a 1000 |
| `altezza_bbox` | L'altezza del bounding box per il modello generato, in centimetri. | INT | Sì | 1 a 1000 |
| `lunghezza_bbox` | La lunghezza del bounding box per il modello generato, in centimetri. | INT | Sì | 1 a 1000 |
| `altezza_cm` | L'altezza del modello generato, in centimetri. | INT | Sì | 1 a 300 |

**Nota sul numero di immagini:** Il nodo accetta da 1 a 5 immagini. Se fornisci un batch di immagini (ad esempio, un batch di 4 immagini), ciascuna immagine del batch viene trattata come un'immagine di input separata. Fornire più di 5 immagini comporterà un errore.

## Output

| Nome dell'output | Descrizione | Tipo di dati |
|------------------|-------------|--------------|
| `file_modello` | Il file del modello 3D generato nel formato geometrico selezionato. | FILE3D |
| `rodin_task_id` | L'ID dell'attività di questa generazione. Passalo a un nodo Rodin successivo che accetta un `rodin_task_id` invece di caricare nuovamente il file del modello. | RODIN_TASK_ID, STRING |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Rodin3D_Gen25_Image/it.md)

---
**Source fingerprint (SHA-256):** `0b61e4282c24ac517661af110137ffeadd874b06069672e8c8f46c2a79fa9c63`
