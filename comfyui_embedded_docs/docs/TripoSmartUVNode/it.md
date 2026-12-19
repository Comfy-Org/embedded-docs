# Tripo: Smart UV

Tripo: Smart UV riesegue l'unwrap delle UV di un modello e rimappa le sue texture, rig e animazione sul nuovo layout. Usalo quando il layout UV originale di un modello non è utilizzabile, ad esempio dopo una retopologia o quando è necessario rifare le cuciture delle texture. Il modello di input non deve superare gli 80.000 triangoli (un quad conta come due), quindi riduci prima i modelli più grandi con Tripo: Retopology o un `face_limit`.

> **Nota:** Tripo conserva i record delle attività sui propri server per un massimo di 7 giorni (con decorrenza dal 1° dicembre 2026). Un ID attività più vecchio di tale periodo non può più essere risolto, quindi, se si riesegue un workflow salvato dopo la scadenza, il nodo restituisce un errore. Riesegui i nodi Tripo a monte che hanno prodotto l'attività oppure reimporta un modello scaricato con **Tripo: Import Model**. Scarica il modello prima della chiusura della finestra: un asset scaduto non può essere recuperato dal record dell'attività.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Range |
|-----------|-------------|-----------|----------|-------|
| `model_task_id` | ID attività del modello da srotolare di nuovo. Usa un ID attività di modello da un nodo di generazione Tripo (`text_to_model`, `image_to_model` o `multiview_to_model`), oppure da Tripo: Retopology o Tripo: Import Model, che restituiscono anch'essi un ID attività di modello. L'input accetta anche ID attività rig, retarget e segment, ma l'endpoint Smart UV può rifiutarli. | MODEL_TASK_ID | Sì | ID attività Tripo |
| `bake` | Esegue il bake delle texture esistenti sul nuovo layout UV. Se disattivato, salta il bake e restituisce il modello senza le texture di colore (predefinito: True). | BOOLEAN | Sì | `True`<br>`False` |

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|-----------|
| `task_id del modello` | ID dell'attività UV completata. Può essere passato ad altri nodi Tripo, ad esempio Tripo: Texture. | MODEL_TASK_ID |
| `GLB` | Il modello nel formato del modello di origine: FBX se l'origine è FBX, ad esempio una mesh quad, GLB altrimenti. Le uscite GLB e FBX contengono lo stesso file. | FILE_3D_GLB |
| `FBX` | Il modello nel formato del modello di origine: FBX se l'origine è FBX, ad esempio una mesh quad, GLB altrimenti. Le uscite GLB e FBX contengono lo stesso file. | FILE_3D_FBX |
| `Atlante UV` | Il layout UV renderizzato del modello come immagine. | IMAGE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TripoSmartUVNode/it.md)

---
**Source fingerprint (SHA-256):** `97351560ee1d174d69ab6a785231bb4419727aa58c824623aa1b2a073a3aa0eb`
