# Tripo: Multiview a Modello

Questo nodo genera modelli 3D in modo sincrono utilizzando l'API di Tripo, elaborando fino a quattro immagini che mostrano viste diverse di un oggetto (frontale, sinistra, posteriore, destra). Richiede un'immagine frontale e almeno una vista aggiuntiva (sinistra, posteriore o destra) per costruire il modello 3D. La texture, il materiale PBR, la qualità della geometria e il formato di output possono essere controllati dal nodo.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `immagine` | Immagine della vista frontale dell'oggetto. | IMAGE | Sì | - |
| `immagine sinistra` | Immagine della vista sinistra dell'oggetto. | IMAGE | No | - |
| `immagine posteriore` | Immagine della vista posteriore dell'oggetto. | IMAGE | No | - |
| `immagine destra` | Immagine della vista destra dell'oggetto. | IMAGE | No | - |
| `versione modello` | La versione del modello da utilizzare per la generazione. | COMBO | No | Opzioni multiple disponibili |
| `orientamento` | Impostazione dell'orientamento per il modello 3D (predefinito: `"default"`). | COMBO | No | Opzioni multiple disponibili |
| `texture` | Genera mappe di texture. Se disattivato, restituisce solo la geometria e ignora pbr. (predefinito: True) | BOOLEAN | No | - |
| `pbr` | Mappe del materiale PBR (colore base, metallico, rugosità, normale). Richiede texture. (predefinito: True) | BOOLEAN | No | - |
| `seme modello` | Seme casuale per la generazione del modello (predefinito: 42). | INT | No | 0 a 2,147,483,647 |
| `seme texture` | Seme casuale per la generazione della texture (predefinito: 42). | INT | No | 0 a 2,147,483,647 |
| `qualità texture` | Livello di qualità per la generazione della texture (predefinito: `"standard"`). `"detailed"` = texture HD, `"extreme"` = texture Ultra 8K. | COMBO | No | `"standard"`<br>`"detailed"`<br>`"extreme"` |
| `allineamento texture` | Metodo utilizzato per allineare le texture al modello (predefinito: `"original_image"`). | COMBO | No | `"original_image"`<br>`"geometry"` |
| `limite facce` | Numero massimo di facce. -1 lascia che Tripo scelga in modo adattivo (circa 1.4M facce su v3.1, 1.9M su v3.5; con geometria dettagliata 2M e 4.7M). Tripo applica un limite silenziosamente: mesh quad a 150,000. (predefinito: -1) | INT | No | -1 a 5,000,000 |
| `quad` | Output mesh a quad. Tripo fornisce le mesh a quad come FBX. (predefinito: False) | BOOLEAN | No | - |
| `qualità geometria` | Livello di qualità per la generazione della geometria (predefinito: `"standard"`). | COMBO | No | `"standard"`<br>`"detailed"` |
| `smart_low_poly` | Mesh low-poly con topologia pulita e dallo stile artigianale (500-20,000 facce, quad 500-10,000). Ideale per soggetti semplici; quelli complessi potrebbero fallire. (predefinito: False) | BOOLEAN | No | - |
| `auto_size` | Ridimensiona i modelli con texture alle loro dimensioni reali in metri. Tripo memorizza la dimensione come trasformazione di scena del modello e la integra quando il modello viene convertito, sottoposto a rigging o a retargeting; ignorato senza texture. (predefinito: False) | BOOLEAN | No | - |
| `aumenta risoluzione` | Esegui l'upscale dell'immagine di input prima della generazione (su Text to Model, l'immagine concept generata). Guadagno elevato per immagini sotto circa 256 px, limitato al di sopra. Solo con `model_version` v3.5-20261108. | BOOLEAN | No | - |

**Nota:** L'immagine frontale (`image`) è sempre obbligatoria e deve essere fornita anche almeno una tra `image_left`, `image_back` o `image_right`. Disattivando `texture` si disattiva automaticamente anche `pbr`, poiché `pbr` richiede texture. Quando `smart_low_poly` è abilitato e `face_limit` non è lasciato a -1, `face_limit` deve essere compreso tra 500 e 20,000 per mesh triangolari o tra 500 e 10,000 per mesh quad.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|-----------|
| `file modello` | Percorso file o identificatore per il modello 3D generato (solo per compatibilità con versioni precedenti). | STRING |
| `task_id modello` | Identificatore dell'attività per monitorare il processo di generazione del modello. | MODEL_TASK_ID |
| `GLB` | Il modello come lo restituisce Tripo: FBX quando `quad` è abilitato, GLB altrimenti. Le uscite GLB e FBX contengono lo stesso file. | FILE3DGLB |
| `FBX` | Il modello come lo restituisce Tripo: FBX quando `quad` è abilitato, GLB altrimenti. Le uscite GLB e FBX contengono lo stesso file. | FILE3DFBX |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TripoMultiviewToModelNode/it.md)

---
**Source fingerprint (SHA-256):** `af8229e009cd175c8d4b49d5aca51c5e097ec5a5e8b68d044939332aa4aed43b`
