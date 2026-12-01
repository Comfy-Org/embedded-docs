# Hy3D 3.6: Image(s) to Model

Genera un modello 3D texturizzato da una o più immagini con Hunyuan3D 3.6 (Hy3D 3.6). È richiesta una vista frontale e possono essere collegate fino a tre viste aggiuntive per migliorare il risultato.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Richiesto | Intervallo |
|-----------|-------------|--------------|-----------|------------|
| `image` | Vista frontale del soggetto. | IMAGE | Sì | - |
| `image_left` | Vista sinistra del soggetto. Opzionale. | IMAGE | No | - |
| `image_right` | Vista destra del soggetto. Opzionale. | IMAGE | No | - |
| `image_back` | Vista posteriore del soggetto. Opzionale. | IMAGE | No | - |
| `face_count` | Numero approssimativo di facce target; il risultato può differire. (predefinito: 500000) | INT | Sì | 1000 a 2000000 |
| `generate_type` | Ciò che il nodo genera. `"Geometry"` restituisce solo una mesh non texturizzata in formato GLB. | DYNAMIC_COMBO | Sì | `"Normal"`<br>`"Geometry"` |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 2147483647 |

### Input di "Normal"

Questi input compaiono quando `generate_type` è impostato su `"Normal"`.

| Parametro | Descrizione | Tipo di dati | Richiesto | Intervallo |
|-----------|-------------|--------------|-----------|------------|
| `texture_resolution` | Risoluzione delle texture generate. (predefinito: `"4k"`) | COMBO | Sì | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Genera mappe dei materiali per il rendering fisicamente basato. (predefinito: False) | BOOLEAN | Sì | True<br>False |
| `bake_lighting` | Incorpora illuminazione e ombre nella texture. Disattivato mantiene colori di base piatti che vengono riilluminati correttamente nelle app 3D. (predefinito: False) | BOOLEAN | Sì | True<br>False |

**Vincoli:**

* Ogni immagine collegata deve essere di almeno 128 pixel per lato.
* Le immagini vengono ridimensionate a un massimo di 4900 pixel sul lato lungo prima del caricamento.
* Il collegamento di uno qualsiasi tra `image_left`, `image_right` o `image_back` commuta la richiesta in modalità multivista.
* `face_count` è solo un obiettivo approssimativo; il servizio può restituire una mesh con un conteggio diverso.
* Con `generate_type` impostato su `"Geometry"`, viene popolato solo l'output GLB; gli output OBJ e texture restano vuoti.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `GLB` | Il modello generato in formato GLB. | FILE3DGLB |
| `OBJ` | Il modello generato in formato OBJ, con le sue texture. Vuoto per le esecuzioni di sola geometria. | FILE3DOBJ |
| `texture_image` | La texture del colore di base. | IMAGE |
| `metallic` | La mappa metallica. | IMAGE |
| `normal` | La mappa delle normali. | IMAGE |
| `roughness` | La mappa della rugosità. | IMAGE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36ImageToModelNode/it.md)

---
**Source fingerprint (SHA-256):** `0e256e70748dd22eeae7c89c2d9b3cfaf391631301d31d011913b27a5f5f2407`
