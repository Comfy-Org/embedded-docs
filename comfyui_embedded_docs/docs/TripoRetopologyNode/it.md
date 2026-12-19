# Tripo: Retopologia

Tripo: Retopology prende un modello 3D ad alta poligonazione generato da un nodo Tripo precedente e lo ricostruisce come versione a bassa poligonazione con topologia pulita. Invia il modello al servizio di retopologia Tripo, attende il completamento dell'attività, quindi scarica il modello finito ed espone il suo ID attività per l'uso da parte di altri nodi Tripo.

> **Nota:** Tripo conserva i record delle attività sui propri server per 7 giorni (a partire dal 1° dicembre 2026). Un ID attività più vecchio non può più essere risolto, quindi rieseguire un workflow salvato dopo questo intervallo non riesce su questo nodo. Per continuare, eseguite di nuovo il nodo Tripo precedente per creare un nuovo ID attività, oppure reimportate il modello che avete già scaricato con **Tripo: Importa Modello**.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `model_task_id` | ID attività del modello sorgente ad alta poligonazione. Accetta un ID attività del modello da un nodo di generazione Tripo o un ID attività di segmentazione da Tripo: Segment Model. | STRING | Sì | ID attività Tripo |
| `face_limit` | Numero di facce obiettivo: da 500 a 20.000 triangoli o da 500 a 10.000 quad. -1 lascia scegliere a Tripo. (predefinito: -1) | INT | Sì | -1 (automatico)<br>da 500 a 20.000 (triangoli)<br>da 500 a 10.000 (quad) |
| `quad` | Output mesh a quad. Tripo fornisce le mesh a quad come FBX. (predefinito: False) | BOOLEAN | Sì | True<br>False (predefinito) |
| `bake` | Esegue il bake delle texture di origine sulla mesh a bassa poligonazione. (predefinito: True) | BOOLEAN | No | True (predefinito)<br>False |
| `part_names` | Nomi delle parti separati da virgole da Tripo: Segment Model. Vuoto elabora l'intero modello. (predefinito: "") | STRING | No | Nomi delle parti del modello o vuoto |

Nota: quando `face_limit` è impostato a -1, Tripo decide automaticamente il numero di facce. Quando `quad` è abilitato, il limite massimo di facce è 10.000 quad invece di 20.000 triangoli, e il risultato viene fornito come FBX. Quando `part_names` è vuoto, viene elaborato l'intero modello. Se `face_limit` ha un valore diverso da -1 e non rientra nell'intervallo consentito, il nodo genera un errore.

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|--------------|
| `model_file` | Output retrocompatibile che identifica il file del modello completato. I flussi di lavoro più recenti dovrebbero usare gli output GLB o FBX. | STRING |
| `model task_id` | ID attività del risultato di retopologia completato. Può essere passato ad altri nodi Tripo per fare riferimento a questo modello. | STRING |
| `GLB` | Il modello come lo restituisce Tripo: FBX quando `quad` è abilitato, GLB altrimenti. Le uscite GLB e FBX contengono lo stesso file. | GLB FILE |
| `FBX` | Il modello come lo restituisce Tripo: FBX quando `quad` è abilitato, GLB altrimenti. Le uscite GLB e FBX contengono lo stesso file. | FBX FILE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TripoRetopologyNode/it.md)

---
**Source fingerprint (SHA-256):** `dbfbbda8ad310d8fa59b0ea5a5f3f3d7f164d0d06ce32af61bb78b6d8a75b159`
