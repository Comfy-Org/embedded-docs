# Pianificatore Kandinsky ImageSR

Il nodo Kandinsky ImageSR Scheduler costruisce la sequenza sigma per Kandinsky ImageSR, che rifinisce un'immagine ingrandita in un singolo step Euler. Ingrandisci l'immagine con interpolazione bicubica del fattore `scale`, suddividila in tile da 1024x1024 o più grandi con sovrapposizione del 25%, codificale con il VAE di FLUX.1, campiona il singolo step e unisci i tile decodificati con la stessa sovrapposizione. Tile più grandi ottengono punteggi leggermente più alti e utilizzano più VRAM.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `scala` | Il fattore con cui è stata ingrandita l'immagine; 4 per qualsiasi fattore maggiore. I valori tra 1, 2 e 4 interpolano tra i livelli di riferimento (predefinito: 2.0). | FLOAT | Sì | 1.0 a 4.0 (passo 0.01) |
| `creatività` | Valori più alti generano più nuovi dettagli. I valori frazionari interpolano tra i livelli di riferimento (predefinito: 4.0). | FLOAT | Sì | 0.0 a 8.0 (passo 0.1) |

**Nota:** `creativity` imposta il sigma iniziale del singolo step. L'output è una sequenza sigma a due valori che termina a zero.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `SIGMAS` | Una sequenza sigma a due valori per il singolo step Euler di Kandinsky ImageSR. | SIGMAS |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/KandinskyImageSRScheduler/it.md)

---
**Source fingerprint (SHA-256):** `586cab5f56865ad4282f4f5aefc34e00318bfdd6f350889b4012172391c32ba9`
