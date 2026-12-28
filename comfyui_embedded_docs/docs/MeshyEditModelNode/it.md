# Meshy: Modifica modello

Il nodo Meshy: Edit Model rimodella un modello Meshy non texturizzato a partire da un prompt di una frase, utilizzando l'API Meshy. Il risultato è un nuovo GLB high-poly non texturizzato che il nodo Texture Model può texturizzare così com'è.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `meshy_task_id` | ID attività di un modello Meshy non texturizzato: Text to Model, Image o Multi-Image to Model con texture disattivata, oppure una modifica precedente. I modelli texturizzati, Smart Topology e low-poly vengono rifiutati. Collega questo oppure `model_3d`. | MESHY_TASK_ID, STRING | No | N/A |
| `model_3d` | Un file GLB non texturizzato e watertight da modificare invece di un ID attività; Meshy rifiuta i file texturizzati e i file con fori. Collega questo oppure `meshy_task_id`. | FILE3DGLB, FILE3DFBX, FILE3DOBJ, FILE3DSTL, FILE3DUSDZ, FILE3DANY | No | N/A |
| `reference_images` | Fino a 5 immagini che mostrano come dovrebbe apparire la modifica. Slot espandibile: collega le immagini da `image_1` a `image_5`. | AUTOGROW | No | Fino a 5 immagini |
| `prompt` | Una frase che descrive una modifica della forma: aggiungi, rimuovi, ingrandisci o rimodella una parte. L'intero modello può cambiare. Per colore o materiale usa Texture Model. | STRING | Sì | Da 1 a 600 caratteri |
| `seme` | Non inviato a Meshy. Cambialo per eseguire nuovamente la modifica con gli stessi input (predefinito: 42). | INT | Sì | 0 a 2147483647 |

**Nota:** Collega esattamente uno tra `meshy_task_id` e `model_3d`. `model_3d` accetta solo file GLB. Le immagini di riferimento possono essere raggruppate in batch; il numero totale di frame concorre al limite di 5.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `meshy_task_id` | ID attività del modello modificato, per i successivi nodi Meshy. | MESHY_TASK_ID, STRING |
| `GLB` | GLB high-poly non texturizzato. Texture Model lo accetta così com'è; supera il limite di rigging, quindi Rig Model lo rifiuta. | FILE3DGLB |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyEditModelNode/it.md)

---
**Source fingerprint (SHA-256):** `abcdf95c0dfbfed13bad5b789db900b01efe46cbc0118b25ce3e09179f3c8abf`
