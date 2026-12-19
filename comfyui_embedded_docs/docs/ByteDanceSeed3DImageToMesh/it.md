# ByteDance Seed3D 3.0: Image(s) to Mesh

Trasforma le foto di un oggetto in una mesh 3D non texturizzata con ByteDance Seed3D 3.0, per la stampa 3D o come modello di base. La vista frontale è obbligatoria; una vista posteriore definisce il lato che la vista frontale non può mostrare.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `image_front` | Vista frontale dell'oggetto. Obbligatoria. | IMAGE | Sì | — |
| `image_back` | Vista posteriore opzionale dell'oggetto. Una vista posteriore definisce il lato che la vista frontale non può mostrare. | IMAGE | No | — |
| `image_left` | Vista sinistra opzionale dell'oggetto. | IMAGE | No | — |
| `image_right` | Vista destra opzionale dell'oggetto. | IMAGE | No | — |
| `image_top` | Vista dall'alto opzionale dell'oggetto. | IMAGE | No | — |
| `image_bottom` | Vista dal basso opzionale dell'oggetto. | IMAGE | No | — |
| `geometry_quality` | Livello di dettaglio della mesh. I dettagli superficiali fini iniziano da `high`; i modelli `low` e `medium` misurano circa 2 unità di lato, mentre `high` e superiori circa 1. Selezionando un livello vengono visualizzati `face_count` e, per `high` e superiori, `geometry_detail`. (predefinito: `"low"`) | DYNAMIC_COMBO | Sì | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"`<br>`"ultra"` |
| `file_format` | Formato della mesh di output. `glb` restituisce una mesh GLB; `stl` e `3mf` restituiscono un file pronto per la stampa scalato su `size_mm`. (predefinito: `"glb"`) | DYNAMIC_COMBO | Sì | `"glb"`<br>`"stl"`<br>`"3mf"` |
| `seed` | Il seed determina se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 2147483647 |

### Input di qualità geometrica

Questi input compaiono sotto `geometry_quality`; `geometry_detail` viene mostrato solo per `high`, `xhigh` e `ultra`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `face_count` | Numero di facce da generare. I limiti dipendono da `geometry_quality`: low da 10.000 a 500.000 (predefinito 300.000), medium da 30.000 a 1.000.000 (predefinito 500.000), high da 30.000 a 2.000.000 (predefinito 1.500.000), xhigh da 1.500.000 a 2.500.000 (predefinito 2.000.000), ultra da 2.000.000 a 3.500.000 (predefinito 2.500.000). Passo 1000. | INT | Sì | Dipende da `geometry_quality` |
| `geometry_detail` | `micro` mantiene i dettagli superficiali fini; `smooth` privilegia superfici più lisce. (predefinito: `"micro"`) | COMBO | Sì | `"micro"`<br>`"smooth"` |

### Input di formato file

Questi input compaiono quando `file_format` è impostato su `stl` o `3mf`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `size_mm` | Lunghezza del lato più lungo del modello in millimetri. (predefinito: 100) | INT | Sì | 1 a 1000 |

**Nota:** Prima del caricamento, ogni immagine viene riempita di bianco fino a un rapporto d'aspetto massimo di 2.5:1 e ingrandita quando il suo lato corto è inferiore a 300 pixel. Un batch di immagini conta come la sua prima immagine.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|-----------|
| `model_3d` | La mesh 3D generata nel formato file selezionato. | FILE3DANY |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeed3DImageToMesh/it.md)

---
**Source fingerprint (SHA-256):** `a712e922acbb26b117e690864d947995ad7a4e9750194223d77591a1917fb4c1`
