# Meshy: da testo a modello (topologia intelligente)

Questo nodo genera una mesh pronta per il gioco da un prompt testuale, con un numero di facce target: triangoli con Meshy T2.5 e quad o triangoli con Meshy T3 Preview. La topologia viene costruita al polycount richiesto anziché essere decimata successivamente, quindi il risultato è pronto per un motore di gioco senza una passata di retopologia separata. I quad sono mantenuti nell'output FBX; il GLB viene triangolato.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `modello` | Selettore del modello. `"meshy-t2.5"` costruisce una mesh di triangoli; `"meshy-t3-preview"` costruisce quad o triangoli. Selezionando un modello, i relativi input vengono mostrati di seguito. | DYNAMIC_COMBO | Sì | `"meshy-t2.5"`<br>`"meshy-t3-preview"` |
| `prompt` | La descrizione testuale del modello 3D da generare. | STRING | Sì | 1 a 800 caratteri |
| `target_polycount` | Numero approssimativo di facce nella mesh generata. Predefinito: 15000. | INT | Sì | 100 a 30000 |
| `modalità posa` | La posa del personaggio generato. Una stringa vuota non richiede alcuna posa specifica. Questa è un'impostazione avanzata. Predefinito: `""` (stringa vuota). | COMBO | Sì | `""`<br>`"A-pose"`<br>`"T-pose"` |
| `seme` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. Predefinito: 42. | INT | Sì | 0 a 2147483647 |

### Input di meshy-t3-preview

Disponibile quando `model` è impostato su `"meshy-t3-preview"`.

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `topology` | Topologia della mesh generata. I quad sono mantenuti nell'output FBX; il GLB viene triangolato. Con `"quad"`, `target_polycount` è limitato da 100 a 15.000. Predefinito: `"quad"`. | COMBO | Sì | `"quad"`<br>`"triangle"` |

**Vincoli:**

* Il prompt deve contenere tra 1 e 800 caratteri.
* `target_polycount` è il numero di facce con cui viene costruita la mesh, non un limite applicato dopo la generazione.

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|--------------|
| `meshy_task_id` | L'identificatore univoco del task API Meshy. | MESHY_TASK_ID, STRING |
| `GLB` | Il modello 3D generato in formato GLB. | FILE3DGLB |
| `FBX` | Il modello 3D generato in formato FBX. | FILE3DFBX |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyTextToModelSmartTopologyNode/it.md)

---
**Source fingerprint (SHA-256):** `3095a4eb4c4a63228dabf15d82b4aa59344e01391dc1d9646528dfe15f269698`
