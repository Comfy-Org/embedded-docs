# Meshy: da testo a modello (topologia intelligente)

Questo nodo genera una mesh pronta per il gioco da un prompt testuale a un numero di facce target: triangoli con Meshy T2.5, e quad o triangoli con Meshy T3 Preview. La topologia viene costruita al polycount richiesto invece di essere decimata successivamente, quindi il risultato è pronto per un motore di gioco senza una passata di retopologia separata. I quad vengono mantenuti nell'output FBX; il GLB è triangolato.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `modello` | Selettore di modello. `"meshy-t2.5"` costruisce una mesh a triangoli; `"meshy-t3-preview"` costruisce quad o triangoli. La selezione di un modello rivela i relativi input di seguito. | DYNAMIC_COMBO | Sì | `"meshy-t2.5"`<br>`"meshy-t3-preview"` |
| `prompt` | La descrizione testuale del modello 3D da generare. | STRING | Sì | Da 1 a 800 caratteri |
| `target_polycount` | Numero approssimativo di facce nella mesh generata; con `"meshy-t3-preview"` e `"quad"`, punta al numero di quad, quindi il risultato è a dominanza di quad. Predefinito: 15000. | INT | Sì | 100 a 30000 (triangolo)<br>100 a 15000 (quad) |
| `modalità posa` | La posa del personaggio generato. Una stringa vuota non richiede una posa specifica. Questa è un'impostazione avanzata. Predefinito: `""` (stringa vuota). | COMBO | Sì | `""`<br>`"A-pose"`<br>`"T-pose"` |
| `seme` | Il seed controlla se il nodo deve essere rieseguito; i risultati sono non deterministici indipendentemente dal seed. Predefinito: 42. | INT | Sì | Da 0 a 2147483647 |

### Input di meshy-t3-preview

Disponibili quando `model` è impostato su `"meshy-t3-preview"`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `topology` | Topologia della mesh generata. I quad vengono mantenuti nell'output FBX; il GLB è triangolato. Con `"quad"`, `target_polycount` conta i quad ed è limitato da 100 a 15.000; con `"triangle"` conta i triangoli fino a 30.000. Predefinito: `"quad"`. | COMBO | Sì | `"quad"`<br>`"triangle"` |

**Vincoli:**

* Il prompt deve contenere tra 1 e 800 caratteri.
* `target_polycount` imposta il numero di facce con cui viene costruita la mesh, non un limite applicato dopo la generazione. Nella modalità quad di `"meshy-t3-preview"` conta i quad (da 100 a 15.000) e il risultato è a dominanza di quad.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `meshy_task_id` | L'identificatore univoco dell'attività API Meshy. | MESHY_TASK_ID, STRING |
| `GLB` | Il modello 3D generato in formato GLB. | FILE3DGLB |
| `FBX` | Il modello 3D generato in formato FBX. | FILE3DFBX |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyTextToModelSmartTopologyNode/it.md)

---
**Source fingerprint (SHA-256):** `3095a4eb4c4a63228dabf15d82b4aa59344e01391dc1d9646528dfe15f269698`
