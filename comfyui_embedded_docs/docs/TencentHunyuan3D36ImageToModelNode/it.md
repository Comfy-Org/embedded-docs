# Hy3D 3.6: Image(s) to Model

Genera un modello 3D texturizzato da una o più immagini con Hunyuan3D 3.6 (Hy3D 3.6). È necessaria una vista frontale e si possono collegare fino a tre viste aggiuntive per migliorare il risultato.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `image` | Vista frontale del soggetto. | IMAGE | Sì | - |
| `image_left` | Vista sinistra del soggetto. Facoltativa. | IMAGE | No | - |
| `image_right` | Vista destra del soggetto. Facoltativa. | IMAGE | No | - |
| `image_back` | Vista posteriore del soggetto. Facoltativa. | IMAGE | No | - |
| `face_count` | Numero approssimativo di facce target; il risultato può differire. (predefinito: 500000) | INT | Sì | 1000 a 2000000 |
| `generate_type` | Ciò che il nodo genera. `"Geometry"` restituisce solo una mesh non texturizzata come GLB. | DYNAMIC_COMBO | Sì | `"Normal"`<br>`"Geometry"` |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 2147483647 |

### Input di "Normal"

Questi input compaiono quando `generate_type` è impostato su `"Normal"`.

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `texture_resolution` | Risoluzione delle texture generate. (predefinito: `"4k"`) | COMBO | Sì | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Genera mappe di materiale PBR (rendering fisicamente basato). (predefinito: False) | BOOLEAN | Sì | True<br>False |
| `bake_lighting` | Precalcola illuminazione e ombre nella texture. Disattivato mantiene colori di base uniformi che si illuminano correttamente nelle applicazioni 3D. (predefinito: False) | BOOLEAN | Sì | True<br>False |

**Vincoli:**

* Ogni immagine viene ridimensionata verso il basso a un massimo di 4900 pixel sul lato lungo prima del caricamento e, successivamente, deve comunque misurare almeno 128 pixel su ciascun lato.
* Collegare uno qualsiasi tra `image_left`, `image_right` o `image_back` commuta la richiesta in modalità multi-vista.
* `face_count` è solo un obiettivo approssimativo; la mesh restituita può avere un numero di facce diverso.
* Con `generate_type` impostato su `"Geometry"`, viene popolato solo l'output GLB; gli output OBJ e texture restano vuoti.

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|--------------|
| `GLB` | Il modello generato in formato GLB. | FILE3DGLB |
| `OBJ` | Il modello generato in formato OBJ, con le relative texture. Vuoto per esecuzioni solo geometria. | FILE3DOBJ |
| `texture_image` | La texture del colore di base. | IMAGE |
| `metallic` | La mappa metallica. Un'immagine nera 1x1 quando il risultato non ne contiene una. | IMAGE |
| `normal` | La mappa delle normali. Un'immagine nera 1x1 quando il risultato non ne contiene una. | IMAGE |
| `roughness` | La mappa di rugosità. Un'immagine nera 1x1 quando il risultato non ne contiene una. | IMAGE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36ImageToModelNode/it.md)

---
**Source fingerprint (SHA-256):** `0e256e70748dd22eeae7c89c2d9b3cfaf391631301d31d011913b27a5f5f2407`
