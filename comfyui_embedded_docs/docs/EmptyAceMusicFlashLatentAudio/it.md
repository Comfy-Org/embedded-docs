# Empty ACE Music Flash Latent Audio

Crea un latente audio vuoto per il modello ACE Music v1 Flash, dimensionato in base al numero di secondi richiesto. Collegalo dove è previsto un latente, in modo che il sampler e il decoder lavorino su un canvas che corrisponda alla durata della musica prodotta da ACE Music Flash Generate Music.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `seconds` | Durata del latente audio in secondi (predefinito: 30). | FLOAT | Sì | 0.04 a 600 (passo: 0.04) |
| `batch_size` | Numero di campioni latenti nel batch (predefinito: 1). | INT | Sì | 1 a 4096 |

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|--------------|
| `LATENT` | Il latente audio vuoto, con 128 canali e un frame ogni 1/25 di secondo di audio. | LATENT |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/EmptyAceMusicFlashLatentAudio/it.md)

---
**Source fingerprint (SHA-256):** `4a22e55b49ddae5fd02170fb7a32fa9affa95b0a47f1dbe6a99b38bdd71bbb8d`
