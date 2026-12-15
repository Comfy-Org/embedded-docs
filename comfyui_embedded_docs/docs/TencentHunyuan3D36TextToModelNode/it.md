# Hy3D 3.6: Text to Model

Genera un modello 3D texturizzato da un prompt testuale con Hunyuan3D 3.6 (Hy3D 3.6). Scegli uno stile e un budget di facce e, facoltativamente, restituisci una mesh solo geometrica non texturizzata.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Descrizione testuale del modello da generare. Fino a 1024 caratteri. | STRING | Sì | 1 a 1024 caratteri |
| `style` | Stile del modello generato. `qinghuaci` è porcellana blu e bianca. (predefinito: `"none"`) | COMBO | Sì | `"none"`<br>`"cartoon"`<br>`"china_style"`<br>`"cyberpunk"`<br>`"qinghuaci"`<br>`"sculpture"` |
| `face_count` | Numero target approssimativo di facce; il risultato può variare. (predefinito: 500000) | INT | Sì | 1000 a 2000000 |
| `generate_type` | Cosa genera il nodo. `"Geometry"` restituisce una mesh non texturizzata solo come GLB. | DYNAMIC_COMBO | Sì | `"Normal"`<br>`"Geometry"` |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 2147483647 |

### Input di "Normal"

Questi input compaiono quando `generate_type` è impostato su `"Normal"`.

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | Risoluzione delle texture generate. (predefinito: `"4k"`) | COMBO | Sì | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Genera mappe dei materiali per il rendering fisicamente basato. (predefinito: False) | BOOLEAN | Sì | True<br>False |
| `bake_lighting` | Incorpora illuminazione e ombre nella texture. Se disattivato, mantiene colori di base piatti che si illuminano correttamente nelle app 3D. (predefinito: False) | BOOLEAN | Sì | True<br>False |

**Vincoli:**

* Il prompt deve contenere almeno 1 carattere e al massimo 1024 caratteri.
* `face_count` è solo un obiettivo approssimativo; la mesh restituita può avere un numero di facce diverso.
* Con `generate_type` impostato su `"Geometry"`, viene popolato solo l'output GLB; gli output OBJ e texture restano vuoti.

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|-----------|
| `GLB` | Il modello generato in formato GLB. | FILE3DGLB |
| `OBJ` | Il modello generato in formato OBJ. Le texture arrivano tramite gli output texture separati e l'output è vuoto per le esecuzioni solo geometriche. | FILE3DOBJ |
| `texture_image` | La texture del colore di base. | IMAGE |
| `metallic` | La mappa metallica. Vuota per le esecuzioni solo geometriche; un'immagine nera 1x1 quando un risultato OBJ non ha una mappa metallica. | IMAGE |
| `normal` | La mappa normale. Vuota per le esecuzioni solo geometriche; un'immagine nera 1x1 quando un risultato OBJ non ha una mappa normale. | IMAGE |
| `roughness` | La mappa di rugosità. Vuota per le esecuzioni solo geometriche; un'immagine nera 1x1 quando un risultato OBJ non ha una mappa di rugosità. | IMAGE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36TextToModelNode/it.md)

---
**Source fingerprint (SHA-256):** `491a89d621e01e1e7bbb3d3eeb68b4a92e97576878c67bebd572451c8efca081`
