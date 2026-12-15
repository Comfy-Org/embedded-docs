# Fase di upsample Trellis2

Questo nodo prepara il secondo passaggio di campionamento della forma alla risoluzione di destinazione. A partire dal latente della forma già campionato, aumenta la risoluzione delle coordinate sparse e aggiunge al condizionamento i metadati della fase.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `positivo` | Il condizionamento positivo (`positive`) a cui vengono collegati i metadati della forma della fase di upsampling. | CONDITIONING | Sì | |
| `negativo` | Il condizionamento negativo (`negative`) a cui vengono collegati i metadati della forma della fase di upsampling. | CONDITIONING | Sì | |
| `shape_latent` | L’uscita LATENT del primo `KSampler` della fase di generazione della forma. | LATENT | Sì | |
| `vae` | Il VAE della forma di TRELLIS.2 che decodifica il latente della forma in coordinate sparse. | VAE | Sì | |
| `target_resolution` | Risoluzione della griglia di voxel dopo l’upsampling. Valori più alti possono migliorare i dettagli e richiedono più VRAM. Il valore predefinito è 1024. | INT | Sì | 1024 - 2048 (passo 128) |

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|--------------|
| `positivo` | Condizionamento positivo (`positive`) con i metadati della forma della fase di upsampling collegati. | CONDITIONING |
| `negativo` | Condizionamento negativo (`negative`) con i metadati della forma della fase di upsampling collegati. | CONDITIONING |
| `latent` | Latente riempito di zeri per il secondo passaggio di campionamento della forma. Contiene le coordinate quantizzate, il numero di coordinate per campione e la risoluzione nominale della griglia. | LATENT |

## Soluzione alternativa con risoluzione della struttura pari a 64

`VaeDecodeStructureTrellis2` produce una griglia di voxel con risoluzione 32 o 64. `Trellis2ShapeStage` usa questa griglia per preparare il primo passaggio di campionamento della forma. `Trellis2UpsampleStage` applica quattro blocchi di upsampling al latente della forma così ottenuto. Ogni blocco raddoppia la risoluzione. La griglia intermedia delle coordinate sparse passa quindi da 32 a 512 o da 64 a 1024.

In ComfyUI v0.43.1, il nodo quantizza le coordinate usando una scala di ingresso fissa di 512. Sulla griglia da 1024 alcune coordinate possono così finire fuori dall’intervallo previsto e danneggiare la mesh. Il latente restituito registra `target_resolution // 16` come risoluzione nominale della griglia (64 per una risoluzione di destinazione di 1024).

1. Salta `Trellis2UpsampleStage` e il secondo passaggio di campionamento della forma.
2. Collega l’uscita LATENT del primo `KSampler` della fase di generazione della forma direttamente a `VaeDecodeShapeTrellis.samples`.
3. Collega lo stesso VAE della forma di TRELLIS.2 a `VaeDecodeStructureTrellis2.vae` e a `VaeDecodeShapeTrellis.vae`.

Saltare l’upsampling può cambiare il risultato. La decodifica diretta può comunque produrre una mesh molto densa. Se necessario, riduci il numero di poligoni prima delle operazioni che richiedono molta memoria.

Il test ha riguardato solo la geometria. La generazione delle texture, l’elaborazione delle coordinate UV e il baking in 4K non sono stati testati e possono ancora esaurire la memoria disponibile. Non è stato dimostrato che la differenza di scala sia l’unica causa dell’errore di memoria esaurita (OOM) segnalato.

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Trellis2UpsampleStage/it.md)

---
**Source fingerprint (SHA-256):** `3a5f762a069731d7cc18fe60de3e65ebed3248d55b609e8767b640c1c7e203b8`
