# Ritaglia immagine in base alla maschera

Ritaglia un'immagine al riquadro di delimitazione della sua maschera, producendo un soggetto centrato su un colore di sfondo solido. Il nodo compone l'immagine mascherata sul background scelto e ridimensiona il risultato alle dimensioni di output specificate, rendendolo adatto a pipeline 3D che richiedono un soggetto centrato, senza sfondo, a una risoluzione fissa.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `immagini` | L'immagine di input o il batch di immagini da ritagliare. | IMAGE | Sì | — |
| `maschere` | La maschera o il batch di maschere che definisce l'area del soggetto. Una singola maschera viene applicata a tutte le immagini; altrimenti la dimensione del batch delle maschere deve corrispondere a quella del batch delle immagini. Se la risoluzione della maschera differisce da quella dell'immagine, la maschera viene ridimensionata automaticamente per corrispondere. | MASK | Sì | — |
| `larghezza` | Larghezza di output in pixel. (predefinito: 1024) | INT | Sì | 64 a 4096 (passo 8) |
| `altezza` | Altezza di output in pixel. (predefinito: 1024) | INT | Sì | 64 a 4096 (passo 8) |
| `fattore_margine` | Margine aggiuntivo attorno al riquadro di delimitazione della maschera come moltiplicatore. (predefinito: 1.0) | FLOAT | Sì | 1.0 a 2.0 (passo 0.01) |
| `espandi_maschera` | Espande o riduce la maschera di questo numero di pixel prima del ritaglio. I valori positivi espandono la maschera, quelli negativi la riducono. (predefinito: 0) | INT | Sì | -32 a 32 (passo 1) |
| `sfondo` | Colore di sfondo dietro il soggetto mascherato. (predefinito: #000000) | COLOR | Sì | — |

Nota: La regione di ritaglio è centrata sul riquadro di delimitazione della maschera e le sue proporzioni corrispondono a `width` / `height`. Il nodo rileva e corregge automaticamente una maschera invertita (pixel di primo piano lungo il bordo, sfondo al centro). Se la maschera non contiene pixel di primo piano, il nodo prova la maschera invertita; se anche questa è vuota, registra un avviso e ritaglia l'intera immagine. Viene generato un errore quando la dimensione del batch della maschera non corrisponde a quella del batch dell'immagine e non si tratta di una singola maschera.

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|-------------|
| `immagini` | Le immagini composite ritagliate (soggetto mascherato sul colore di sfondo scelto), ridimensionate a `width` x `height`. La dimensione del batch corrisponde a quella del batch delle immagini di input. | IMAGE |
| `masks` | La maschera ritagliata del soggetto, ridimensionata a `width` x `height` e allineata alle immagini di output. La dimensione del batch corrisponde a quella del batch delle immagini di input. | MASK |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ImageCropToMask/it.md)

---
**Source fingerprint (SHA-256):** `8cc34a2cbea327f1e4037f8b5cb6473c36083307b732211da6e66e1dd28c3be9`
