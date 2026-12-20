# Hy3D 3.6: Image(s) to Model

Genera un modello 3D texturizzato da una o più immagini con Hunyuan3D 3.6 (Hy3D 3.6). È richiesta una vista frontale e si possono collegare fino a tre ulteriori viste per migliorare il risultato.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `immagine` | Vista frontale del soggetto. | IMAGE | Sì | - |
| `immagine_sinistra` | Vista sinistra del soggetto. Opzionale. | IMAGE | No | - |
| `immagine_destra` | Vista destra del soggetto. Opzionale. | IMAGE | No | - |
| `immagine_posteriore` | Vista posteriore del soggetto. Opzionale. | IMAGE | No | - |
| `numero_facce` | Numero approssimativo di facce desiderato; il risultato può differire. (predefinito: 500000) | INT | Sì | 1000 a 2000000 |
| `tipo_generazione` | Cosa genera il nodo. `"Geometry"` restituisce una mesh senza texture solo come GLB, che viene poi riportata anche dall'output OBJ. | DYNAMIC_COMBO | Sì | `"Normal"`<br>`"Geometry"` |
| `seme` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 2147483647 |

### Input di "Normal"

Questi input compaiono quando `tipo_generazione` è impostato su `"Normal"`.

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `texture_resolution` | Risoluzione delle texture generate. (predefinito: `"4k"`) | COMBO | Sì | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Genera mappe dei materiali PBR (rendering basato sulla fisica). (predefinito: False) | BOOLEAN | Sì | True<br>False |
| `bake_lighting` | Esegue il bake di illuminazione e ombre nella texture. Se disattivato, mantiene colori di base piatti che si riilluminano correttamente nelle applicazioni 3D. (predefinito: False) | BOOLEAN | Sì | True<br>False |

**Vincoli:**

* Ogni immagine viene ridimensionata verso il basso a un massimo di 4900 pixel sul lato lungo prima del caricamento e, dopo, deve comunque avere almeno 128 pixel su ciascun lato.
* Il collegamento di uno qualsiasi tra `immagine_sinistra`, `immagine_destra` o `immagine_posteriore` commuta la richiesta in modalità multi-vista.
* `numero_facce` è solo un obiettivo approssimativo; la mesh restituita può avere un numero di facce diverso.
* L'output OBJ contiene lo stesso file GLB ogni volta che la risposta dell'API non include alcun file OBJ; le esecuzioni `"Geometry"` non ne restituiscono mai uno, quindi l'output GLB contiene la mesh e gli output delle texture restano vuoti.

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|--------------|
| `GLB` | Il modello generato in formato GLB. | FILE3DGLB |
| `OBJ` | Il modello generato in formato OBJ, con le sue texture. Quando la risposta non include un file OBJ, questo output contiene lo stesso file GLB dell'output GLB. | FILE3DOBJ |
| `immagine_texture` | La texture del colore di base. | IMAGE |
| `metallico` | La mappa metallica. Vuota per le esecuzioni di sola geometria; un'immagine nera 1x1 quando un risultato OBJ non ha una mappa metallica. | IMAGE |
| `normale` | La mappa delle normali. Vuota per le esecuzioni di sola geometria; un'immagine nera 1x1 quando un risultato OBJ non ha una mappa delle normali. | IMAGE |
| `ruvidità` | La mappa di rugosità. Vuota per le esecuzioni di sola geometria; un'immagine nera 1x1 quando un risultato OBJ non ha una mappa di rugosità. | IMAGE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36ImageToModelNode/it.md)

---
**Source fingerprint (SHA-256):** `de674017776b7371d1cef882a787c361a7a71cd1d2b0592388c163738afa4710`
