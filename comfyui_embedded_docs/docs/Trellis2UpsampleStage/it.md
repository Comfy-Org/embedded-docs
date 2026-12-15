# Fase di upsample Trellis2

Questo nodo esegue l'upscaling di un latent della forma in coordinate sparse ad alta risoluzione e prepara il secondo passaggio di campionamento della fase della forma alla risoluzione target. Collega metadati per fase al condizionamento, così che il modello possa utilizzarli durante la generazione.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `positivo` | Il condizionamento positivo a cui vengono collegati i metadati della forma della fase di upsampling. | CONDITIONING | Sì | |
| `negativo` | Il condizionamento negativo a cui vengono collegati i metadati della forma della fase di upsampling. | CONDITIONING | Sì | |
| `shape_latent` | Il latent della forma prodotto dal primo KSampler della fase della forma. | LATENT | Sì | |
| `vae` | Il VAE Trellis2 utilizzato per decodificare il latent della forma in coordinate sparse ad alta risoluzione. | VAE | Sì | |
| `target_resolution` | Risoluzione voxel della forma sottoposta a upsampling. Più alta = più dettagli, più VRAM. Predefinito: 1024. | INT | Sì | 1024 - 2048 (passo 128) |

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|--------------|
| `positivo` | Condizionamento positivo con i metadati della forma della fase di upsampling collegati. | CONDITIONING |
| `negativo` | Condizionamento negativo con i metadati della forma della fase di upsampling collegati. | CONDITIONING |
| `latent` | Latent riempito di zeri preparato per il secondo passaggio di campionamento della fase della forma alla risoluzione target, che trasporta le coordinate sottoposte a upsampling, i conteggi di coordinate per campione e i metadati di risoluzione delle coordinate. | LATENT |

## Uso di un latente di forma a risoluzione 64

Il decodificatore della struttura fornisce una griglia di voxel a risoluzione 32 o 64. `Trellis2ShapeStage` usa questa griglia per preparare il primo passaggio di campionamento della forma. `Trellis2UpsampleStage` applica quattro blocchi di sovracampionamento al latente di forma prodotto dal primo campionatore, ottenendo una griglia da 512 a partire dalla risoluzione 32 o da 1024 a partire dalla risoluzione 64. Il nodo usa una scala fissa delle coordinate pari a 512: con una griglia da 1024 può quantizzare male le coordinate e danneggiare la mesh. 512 e 1024 sono le dimensioni della griglia intermedia di coordinate sparse, non di quella del latente restituito. In ComfyUI v0.43.1, il latente restituito registra una risoluzione nominale della griglia di coordinate pari a `target_resolution // 16` (ad esempio, 1024 → 64).

Per un flusso a risoluzione 64, salta `Trellis2UpsampleStage` e il secondo passaggio di campionamento della forma. Collega l’uscita LATENT del primo campionatore della forma a `VaeDecodeShapeTrellis.samples` e il VAE TRELLIS.2 appropriato a `VaeDecodeShapeTrellis.vae`. Saltare il sovracampionamento può cambiare il risultato. La decodifica diretta può comunque produrre una mesh molto densa: semplificala se necessario prima delle operazioni che richiedono molta memoria. I test sulla sola geometria non confermano il funzionamento della generazione di texture, dell’elaborazione UV o del baking 4K. Non è stato dimostrato che la discrepanza tra le scale sia l’unica causa dell’errore di memoria esaurita (OOM) segnalato.

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Trellis2UpsampleStage/it.md)

---
**Source fingerprint (SHA-256):** `0582579bfab487718d69789de508a5ec243d98a0e06ad7165c406154a64677d6`
