# Fase di upsampling Direct3D-V3

Il nodo Direct3D-V3 Upsample Stage imposta la fase successiva della cascata a partire dal latente campionato della fase precedente: decodifica il latente e voxelizza la mesh alla risoluzione superiore, riutilizzando le caratteristiche dell'immagine della prima fase.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `positivo` | Il condizionamento positivo della fase precedente. | CONDITIONING | Sì | N/D |
| `campioni` | Il latente campionato della fase precedente. | LATENT | Sì | N/D |
| `risoluzione` | Griglia SDF di questa fase; utilizzare il modello della stessa risoluzione (predefinito: `"1024"`). | COMBO | Sì | `"1024"`<br>`"1536"` |

**Nota:** L'input `positive` deve provenire da un nodo Direct3D-V3 Conditioning o da un Upsample Stage precedente; in caso contrario, il nodo genera un errore.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `positivo` | Condizionamento positivo per questa fase. | CONDITIONING |
| `negativo` | Condizionamento negativo per questa fase. | CONDITIONING |
| `LATENT` | Il latente prodotto per questa fase, da fornire a un sampler; il latente campionato va all'Upsample Stage successivo. | LATENT |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Direct3DV3UpsampleStage/it.md)

---
**Source fingerprint (SHA-256):** `2cde6240d7960bac894d1783dffb9397108798f4e68ab4f79cd3fce62808dff7`
