# Hi3D: Modello multicolore

Riduce un modello texturizzato a pochi colori piatti per la stampa 3D multimateriale con Hi3D. Ogni regione di colore viene restituita come una mesh separata, così uno slicer può assegnarle un filamento.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `model_3d` | Un modello GLB texturizzato. | FILE3D | Sì | GLB |
| `colori` | Numero di colori piatti da mantenere; 0 usa tutti i colori necessari al modello (predefinito: 4). | INT | Sì | 0 a 8 |
| `formato` | Formato del file di output. 3MF si apre negli slicer; non ha anteprima (predefinito: `"GLB"`). | COMBO | Sì | `"GLB"`<br>`"3MF"` |
| `seed` | Seed che controlla se il nodo viene rieseguito; i risultati non sono deterministici indipendentemente dal seed (predefinito: 42). | INT | Sì | 0 a 2147483647 |

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `model_3d` | Il modello ricolorato nel formato selezionato. | FILE3D |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DMulticolorModelNode/it.md)

---
**Source fingerprint (SHA-256):** `6726661a97b5b66d0c8323c0977fb8ca69fc1493e6ea0cfd6405f5c673099988`
