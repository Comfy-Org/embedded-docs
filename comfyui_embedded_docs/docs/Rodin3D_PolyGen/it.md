# Rodin 3D Low-Poly intelligente

Il nodo Rodin 3D Smart Low-Poly crea un modello low-poly pulito da immagini, un prompt di testo, un'attività Rodin o un modello 3D esistente, utilizzando l'API Rodin. Si sceglie il numero di facce e la modalità mesh e il risultato può essere texturizzato nella stessa chiamata.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `sorgente` | Da cosa costruire il modello low-poly. | DYNAMIC_COMBO | Sì | `"images"`<br>`"text"`<br>`"Rodin task"`<br>`"3D model"` |
| `seme` | Non viene inviato a Rodin. Modificarlo per eseguire nuovamente con gli stessi input (predefinito: 42). | INT | Sì | 0 a 2147483647 |

Ogni opzione di origine mostra i propri input di origine insieme alle impostazioni low-poly per quell'origine, elencate di seguito.

### Input di images

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `images` | Da 1 a 5 viste dello stesso oggetto. Slot espandibile: collegare le immagini a `image_1` fino a `image_5`. | AUTOGROW | Sì | 1 a 5 immagini |
| `face_count` | Numero approssimativo di triangoli; un quad conta come due. NGon restituisce in genere meno (predefinito: 4000). | INT | Sì | 200 a 10000 |
| `mesh_mode` | I file glb e stl memorizzano sempre triangoli; usare fbx o obj per mantenere quad e n-goni (predefinito: `"Quad"`). | COMBO | Sì | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj e stl vengono forniti senza texture (predefinito: `"glb"`). | COMBO | Sì | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `material` | None restituisce solo la geometria e ignora le impostazioni delle texture (predefinito: `"PBR"`). | COMBO | Sì | `"PBR"`<br>`"Shaded"`<br>`"None"` |
| `texture_mode` | Livello di dettaglio delle texture (predefinito: `"medium"`). | COMBO | Sì | `"extreme-low"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"extreme-high"` |
| `resolution` | Dimensione texture: 2K per Basic e 4K per High, oppure 6K e 12K con texture_mode extreme-high (predefinito: `"Basic"`). | COMBO | Sì | `"Basic"`<br>`"High"` |
| `uhd_texture` | Aumenta la nitidezza dei dettagli fini della texture e raddoppia le dimensioni della texture del colore di base, tranne con texture_mode extreme-high. Lasciarlo disattivato se il risultato mostra artefatti (predefinito: False). | BOOLEAN | Sì | False<br>True |

### Input di text

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `prompt` | Descrizione testuale del modello (predefinito: vuoto). | STRING | Sì | 1 a 1024 caratteri |
| `face_count` | Numero approssimativo di triangoli; un quad conta come due. NGon restituisce in genere meno (predefinito: 4000). | INT | Sì | 200 a 10000 |
| `mesh_mode` | I file glb e stl memorizzano sempre triangoli; usare fbx o obj per mantenere quad e n-goni (predefinito: `"Quad"`). | COMBO | Sì | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj e stl vengono forniti senza texture (predefinito: `"glb"`). | COMBO | Sì | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `material` | None restituisce solo la geometria e ignora le impostazioni delle texture (predefinito: `"PBR"`). | COMBO | Sì | `"PBR"`<br>`"Shaded"`<br>`"None"` |
| `texture_mode` | Livello di dettaglio delle texture (predefinito: `"medium"`). | COMBO | Sì | `"extreme-low"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"extreme-high"` |
| `resolution` | Dimensione texture: 2K per Basic e 4K per High, oppure 6K e 12K con texture_mode extreme-high (predefinito: `"Basic"`). | COMBO | Sì | `"Basic"`<br>`"High"` |
| `uhd_texture` | Aumenta la nitidezza dei dettagli fini della texture e raddoppia le dimensioni della texture del colore di base, tranne con texture_mode extreme-high. Lasciarlo disattivato se il risultato mostra artefatti (predefinito: False). | BOOLEAN | Sì | False<br>True |

### Input di Rodin task

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `rodin_task_id` | ID attività di un nodo Rodin Gen-2.5. Le texture vengono generate nuovamente dalle immagini o dal prompt di quell'attività. | RODIN_TASK_ID, STRING | Sì | N/A |
| `face_count` | Numero approssimativo di triangoli; un quad conta come due. NGon restituisce in genere meno (predefinito: 4000). | INT | Sì | 200 a 10000 |
| `mesh_mode` | I file glb e stl memorizzano sempre triangoli; usare fbx o obj per mantenere quad e n-goni (predefinito: `"Quad"`). | COMBO | Sì | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj e stl vengono forniti senza texture (predefinito: `"glb"`). | COMBO | Sì | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `material` | None restituisce solo la geometria e ignora le impostazioni delle texture (predefinito: `"PBR"`). | COMBO | Sì | `"PBR"`<br>`"Shaded"`<br>`"None"` |
| `texture_mode` | Livello di dettaglio delle texture (predefinito: `"medium"`). | COMBO | Sì | `"extreme-low"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"extreme-high"` |
| `resolution` | Dimensione texture: 2K per Basic e 4K per High, oppure 6K e 12K con texture_mode extreme-high (predefinito: `"Basic"`). | COMBO | Sì | `"Basic"`<br>`"High"` |
| `uhd_texture` | Aumenta la nitidezza dei dettagli fini della texture e raddoppia le dimensioni della texture del colore di base, tranne con texture_mode extreme-high. Lasciarlo disattivato se il risultato mostra artefatti (predefinito: False). | BOOLEAN | Sì | False<br>True |

### Input di 3D model

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `model_3d` | Un file GLB, FBX, OBJ, STL o USDZ, con +Y verso l'alto, oppure +Z verso l'alto per STL. | FILE3DGLB, FILE3DFBX, FILE3DOBJ, FILE3DSTL, FILE3DUSDZ, FILE3DANY | Sì | N/A |
| `face_count` | Numero approssimativo di triangoli; un quad conta come due. NGon restituisce in genere meno (predefinito: 4000). | INT | Sì | 200 a 10000 |
| `mesh_mode` | I file glb e stl memorizzano sempre triangoli; usare fbx o obj per mantenere quad e n-goni (predefinito: `"Quad"`). | COMBO | Sì | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj e stl vengono forniti senza texture (predefinito: `"glb"`). | COMBO | Sì | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `transfer_texture` | Trasferisce le texture proprie del modello alla mesh low-poly. Un modello realizzato con material Shaded risulta nero; per questo usare l'origine Rodin task (predefinito: True). | BOOLEAN | Sì | False<br>True |
| `resolution` | Dimensione texture: 2K per Basic, 4K per High (predefinito: `"Basic"`). | COMBO | Sì | `"Basic"`<br>`"High"` |

**Nota:** L'opzione images accetta al massimo 5 immagini; un'immagine in batch conta una volta per frame. Il prompt di testo deve contenere da 1 a 1024 caratteri. `uhd_texture` è un input avanzato.

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|--------------|
| `model_file` | Il modello 3D low-poly generato nel formato file selezionato. | FILE3DANY |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Rodin3D_PolyGen/it.md)

---
**Source fingerprint (SHA-256):** `0b1e11a35fc2ba7cb390d9280c362ad54b2761ae4e51cab782544e76a7c1e9f0`
