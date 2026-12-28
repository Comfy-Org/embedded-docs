# Meshy: Da video a movimento

Il nodo Meshy: Video to Motion trasforma il video di una persona in una clip di movimento che il nodo Meshy: Animate Model può applicare a un personaggio 3D, utilizzando l'API Meshy.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `video` | Il video di una persona da trasformare in una clip di movimento. Filmare una persona con tutto il corpo nell'inquadratura. | VIDEO | Sì | 2 a 60 secondi |

**Nota:** Il video deve durare da 2 a 60 secondi e avere dimensioni comprese tra 300 e 4096 pixel su ciascun lato; in caso contrario, il nodo genera un errore.

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|--------------|
| `motion_task_id` | ID dell'attività della clip di movimento generata, per il nodo Meshy: Animate Model. | MESHY_MOTION_TASK_ID, STRING |
| `GLB` | La clip di movimento come file GLB. | FILE3DGLB |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyVideoToMotionNode/it.md)

---
**Source fingerprint (SHA-256):** `a4a464aec6f834e4b06eb21a5d266f09b5b46264d54efcf6ae417607da54802f`
