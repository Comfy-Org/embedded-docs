# ByteDance Seed3D 3.0: Image(s) to Model

Trasforma le foto di un oggetto in un modello 3D texturizzato con ByteDance Seed3D 3.0. La vista frontale è obbligatoria; una vista posteriore definisce il lato che la vista frontale non può mostrare. Il nodo restituisce anche le mappe del colore di base, della metallicità e della rugosità della texture generata.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `image_front` | Vista frontale dell'oggetto. Obbligatoria. | IMAGE | Sì | — |
| `image_back` | Vista posteriore facoltativa dell'oggetto. Una vista posteriore definisce il lato che la vista frontale non può mostrare. | IMAGE | No | — |
| `image_left` | Vista sinistra facoltativa dell'oggetto. | IMAGE | No | — |
| `image_right` | Vista destra facoltativa dell'oggetto. | IMAGE | No | — |
| `image_top` | Vista dall'alto facoltativa dell'oggetto. | IMAGE | No | — |
| `image_bottom` | Vista dal basso facoltativa dell'oggetto. | IMAGE | No | — |
| `geometry_quality` | Livello di dettaglio della mesh. Il rilievo fine della superficie inizia da `high`; i modelli `low` e `medium` hanno circa 2 unità di ampiezza, `high` e superiori circa 1. Selezionando un livello vengono mostrati `face_count` e, per `high` e superiori, `geometry_detail`. (predefinito: `"low"`) | DYNAMIC_COMBO | Sì | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"`<br>`"ultra"` |
| `texture_resolution` | Risoluzione delle mappe di texture generate. (predefinito: `"4k"`) | COMBO | Sì | `"4k"`<br>`"8k"` |
| `file_format` | Formato del file del modello 3D. (predefinito: `"glb"`) | COMBO | Sì | `"glb"`<br>`"usdz"` |
| `seed` | Il seed determina se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 2147483647 |

### Input di qualità della geometria

Questi input compaiono sotto `geometry_quality`; `geometry_detail` viene mostrato solo per `high`, `xhigh` e `ultra`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `face_count` | Numero di facce da generare. I limiti dipendono da `geometry_quality`: low da 10.000 a 500.000 (predefinito 300.000), medium da 30.000 a 1.000.000 (predefinito 500.000), high da 30.000 a 2.000.000 (predefinito 1.500.000), xhigh da 1.500.000 a 2.500.000 (predefinito 2.000.000), ultra da 2.000.000 a 3.500.000 (predefinito 2.500.000). Passo 1000. | INT | Sì | Dipende da `geometry_quality` |
| `geometry_detail` | `micro` mantiene i dettagli fini della superficie; `smooth` favorisce superfici più lisce. (predefinito: `"micro"`) | COMBO | Sì | `"micro"`<br>`"smooth"` |

**Nota:** Ogni immagine viene riempita di bianco fino a un rapporto d'aspetto massimo di 2,5:1 e ingrandita quando il suo lato corto è inferiore a 300 pixel prima del caricamento. Un batch di immagini viene considerato come la sua prima immagine.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `model_3d` | Il modello 3D texturizzato generato nel formato file selezionato. | FILE3DANY |
| `base_color` | La mappa del colore di base della texture generata. | IMAGE |
| `metallic` | La mappa di metallicità, ricavata dalla texture metallic-roughness. | IMAGE |
| `roughness` | La mappa di rugosità, ricavata dalla texture metallic-roughness. | IMAGE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeed3DImageToModel/it.md)

---
**Source fingerprint (SHA-256):** `6df8810b9a8e84b3a9c9b596bbdebb3ec027add1d2db5b45d7add2b556513077`
