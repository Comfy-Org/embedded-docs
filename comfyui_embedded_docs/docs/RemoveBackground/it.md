# Rimuovi Sfondo

## Panoramica

Il nodo Remove Background genera una maschera di primo piano che separa il soggetto principale dallo sfondo di un'immagine di input. Utilizza un modello di rimozione dello sfondo per analizzare l'immagine e produrre una maschera che evidenzia gli elementi in primo piano.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `modello_rimozione_sfondo` | Modello di rimozione dello sfondo utilizzato per generare la maschera | BACKGROUND_REMOVAL_MODEL | Sì | N/A |
| `immagine` | Immagine di input da cui rimuovere lo sfondo | IMAGE | Sì | N/A |
| `resolution` | Dimensione quadrata a cui l'immagine viene ridimensionata prima dell'inferenza. Usa la dimensione con cui è stato addestrato il modello, ad esempio 1024 per BiRefNet e 2048 per BiRefNet_HR. Opzione avanzata (valore predefinito: 1024). | INT | No | 256 a 4096 (passo 32) |

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `mask` | Maschera di primo piano generata | MASK |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/RemoveBackground/it.md)

---
**Source fingerprint (SHA-256):** `d756a39e427266373464f98990c670891be3836ef851709574a00301f87fe0f6`
