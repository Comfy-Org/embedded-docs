# Meshy: Anima Modello

Questo nodo applica un'azione di animazione della libreria o un clip Video to Motion a un personaggio 3D precedentemente riggato utilizzando il servizio Meshy. Riceve un ID attività da una precedente operazione di rigging e, o un ID azione che seleziona un'animazione dalla libreria, o un ID attività di movimento dal nodo Meshy: Video to Motion; quindi restituisce il modello animato nei formati GLB e FBX.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `rig_task_id` | L'ID attività univoco di una precedente operazione di rigging di un personaggio Meshy completata. | MESHY_RIGGED_TASK_ID, STRING | Sì | N/A |
| `action_id` | Il numero ID dell'azione di animazione da applicare. Visita https://docs.meshy.ai/en/api/animation-library per un elenco dei valori disponibili. Usato solo quando `motion_task_id` è vuoto. (predefinito: 0) | INT | No | 0 a 1264 |
| `motion_task_id` | L'ID attività di un clip Video to Motion da riprodurre al posto di `action_id`. Il rig deve essere bipede. | MESHY_MOTION_TASK_ID, STRING | No | - |

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-----------|-----------|
| `file_modello` | Un identificatore stringa per il modello animato. Questo output è fornito solo per compatibilità con le versioni precedenti. | STRING |
| `GLB` | Il file del modello 3D animato in formato GLB. | FILE3DGLB |
| `FBX` | Il file del modello 3D animato in formato FBX. | FILE3DFBX |

**Nota:** Un clip selezionato con `motion_task_id` può tornare senza file FBX; in tal caso l'output `FBX` è vuoto e viene restituito solo il GLB.

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyAnimateModelNode/it.md)

---
**Source fingerprint (SHA-256):** `7eca28b2c6b8aed95f7aeacdd73abc2c880599d5986eb5a73dbd4bca5fea5682`
