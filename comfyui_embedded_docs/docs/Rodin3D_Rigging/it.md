# Rigging 3D Rodin

Il nodo Rodin 3D Rigging aggiunge uno scheletro e pesi di skinning a un personaggio o a una creatura 3D, con un'animazione predefinita opzionale, utilizzando l'API Rodin. Riceve un ID attività Rodin o un file di modello 3D e restituisce il modello con rig.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `rodin_task_id` | ID attività da un nodo Rodin Gen-2.5. Collega questo o `model_3d`. | RODIN_TASK_ID, STRING | No | N/D |
| `model_3d` | Un file GLB, FBX, OBJ, STL o USDZ di un singolo personaggio, in posizione eretta e rivolto in avanti: +Y verso l'alto e +Z in avanti, oppure +Z verso l'alto e -Y in avanti per STL. Collega questo o `rodin_task_id`. | FILE3DGLB, FILE3DFBX, FILE3DOBJ, FILE3DSTL, FILE3DUSDZ, FILE3DANY | No | N/D |
| `scheletro` | auto sceglie lo scheletro più vicino. Scegline uno manualmente per aggiungere un'animazione. | DYNAMIC_COMBO | Sì | `"auto"`<br>`"human"`<br>`"quadruped"`<br>`"bird"`<br>`"dragon"`<br>`"kaiju"` |
| `skinning_method` | Come la superficie segue le ossa. Prova l'altra opzione se alcune parti si allungano o si strappano. Input avanzato (predefinito: `"core"`). | COMBO | Sì | `"shell"`<br>`"core"` |
| `seme` | Non viene inviato a Rodin. Modificalo per eseguire di nuovo con gli stessi input (predefinito: 42). | INT | Sì | 0 a 2147483647 |

### Input di auto

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `export_format` | Con model_3d, fbx danneggia le texture dei modelli che hanno mappe normali, metalliche o di rugosità; usa glb oppure rodin_task_id invece di model_3d (predefinito: `"glb"`). | COMBO | Sì | `"glb"`<br>`"fbx"` |

### Input di human

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `animation` | Clip di animazione predefinita da riprodurre sul rig. `none` non aggiunge alcuna animazione (predefinito: `"none"`). | COMBO | Sì | `"none"`<br>Più opzioni disponibili (220 animazioni umane) |
| `in_place` | Mantieni un'animazione in loop, come una camminata sul posto, invece di avanzare (predefinito: False). | BOOLEAN | Sì | False<br>True |
| `export_format` | Con model_3d, fbx danneggia le texture dei modelli che hanno mappe normali, metalliche o di rugosità; usa glb oppure rodin_task_id invece di model_3d. Gli scheletri Unreal Engine 5, Unity e ActorCore richiedono rodin_task_id da un modello Gen-2.5; i modelli realizzati in modalità Fast o con polygon_count 2K-Triangle o 20K-Triangle non sono supportati (predefinito: `"glb"`). | COMBO | Sì | `"glb"`<br>`"fbx"`<br>`"fbx (Unreal Engine 5)"`<br>`"fbx (Unity)"`<br>`"fbx (ActorCore)"` |

### Input di quadruped

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `animation` | Clip di animazione predefinita da riprodurre sul rig. `none` non aggiunge alcuna animazione (predefinito: `"none"`). | COMBO | Sì | `"none"`<br>Più opzioni disponibili (187 animazioni per quadrupedi) |
| `in_place` | Mantieni un'animazione in loop, come una camminata sul posto, invece di avanzare (predefinito: False). | BOOLEAN | Sì | False<br>True |
| `export_format` | Con model_3d, fbx danneggia le texture dei modelli che hanno mappe normali, metalliche o di rugosità; usa glb oppure rodin_task_id invece di model_3d (predefinito: `"glb"`). | COMBO | Sì | `"glb"`<br>`"fbx"` |

### Input di bird

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `animation` | Clip di animazione predefinita da riprodurre sul rig. `none` non aggiunge alcuna animazione (predefinito: `"none"`). | COMBO | Sì | `"none"`<br>`"fly (bird_000001)"`<br>`"fly start (bird_000000)"`<br>`"glide (bird_000002)"`<br>`"hovering (bird_000003)"`<br>`"idle standing (bird_000004)"`<br>`"run (bird_000005)"`<br>`"walk (bird_000006)"` |
| `in_place` | Mantieni un'animazione in loop, come una camminata sul posto, invece di avanzare (predefinito: False). | BOOLEAN | Sì | False<br>True |
| `export_format` | Con model_3d, fbx danneggia le texture dei modelli che hanno mappe normali, metalliche o di rugosità; usa glb oppure rodin_task_id invece di model_3d (predefinito: `"glb"`). | COMBO | Sì | `"glb"`<br>`"fbx"` |

### Input di dragon

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `animation` | Clip di animazione predefinita da riprodurre sul rig. `none` non aggiunge alcuna animazione (predefinito: `"none"`). | COMBO | Sì | `"none"`<br>Più opzioni disponibili (187 animazioni per quadrupedi) |
| `in_place` | Mantieni un'animazione in loop, come una camminata sul posto, invece di avanzare (predefinito: False). | BOOLEAN | Sì | False<br>True |
| `export_format` | Con model_3d, fbx danneggia le texture dei modelli che hanno mappe normali, metalliche o di rugosità; usa glb oppure rodin_task_id invece di model_3d (predefinito: `"glb"`). | COMBO | Sì | `"glb"`<br>`"fbx"` |

### Input di kaiju

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `animation` | Clip di animazione predefinita da riprodurre sul rig. `none` non aggiunge alcuna animazione (predefinito: `"none"`). | COMBO | Sì | `"none"`<br>Più opzioni disponibili (220 animazioni umane) |
| `in_place` | Mantieni un'animazione in loop, come una camminata sul posto, invece di avanzare (predefinito: False). | BOOLEAN | Sì | False<br>True |
| `export_format` | Con model_3d, fbx danneggia le texture dei modelli che hanno mappe normali, metalliche o di rugosità; usa glb oppure rodin_task_id invece di model_3d (predefinito: `"glb"`). | COMBO | Sì | `"glb"`<br>`"fbx"` |

**Nota:** Collega esattamente uno tra `rodin_task_id` e `model_3d`; un loader senza file viene considerato vuoto. I formati di esportazione Unreal Engine 5, Unity e ActorCore richiedono `rodin_task_id` da un nodo Rodin Gen-2.5 invece di `model_3d`.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `model_file` | Il modello 3D con rig nel formato di esportazione selezionato, con l'animazione scelta quando ne è impostata una. | FILE3DANY |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Rodin3D_Rigging/it.md)

---
**Source fingerprint (SHA-256):** `374ba1bce958123db385fa85848efe709eed674314b7d458a20415bbc8c5fe14`
