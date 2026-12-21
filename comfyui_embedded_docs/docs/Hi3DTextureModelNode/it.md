# Hi3D: Modello con texture

Ridipingi un modello GLB esistente a partire da un'immagine di riferimento con Hi3D. La geometria viene mantenuta e cambia solo la superficie: in questo modo è possibile rivestire nuovamente una scansione o un modello in argilla senza remeshing.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `model_3d` | Qualsiasi modello GLB, con o senza texture. La geometria viene mantenuta. | FILE3D | Sì | GLB |
| `immagine` | Immagine di riferimento che fornisce i nuovi colori. | IMAGE | Sì | Immagine singola |
| `modello` | Livello di texture. `"Flash"` genera una texture da 4096 px, `"Quality"` 8192 px (predefinito: `"Quality"`). | COMBO | Sì | `"Flash"`<br>`"Quality"` |
| `pbr` | Aggiunge una mappa metallic-roughness (predefinito: True). | BOOLEAN | Sì | True / False |
| `seed` | Seed che controlla se il nodo viene rieseguito; i risultati non sono deterministici indipendentemente dal seed (predefinito: 42). | INT | Sì | 0 a 2147483647 |

**Nota:** L'input deve essere un file GLB. Il nodo controlla il formato prima del caricamento e rifiuta qualsiasi altro file.

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|--------------|
| `GLB` | Il modello ridipinto in formato GLB. | FILE3DGLB |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DTextureModelNode/it.md)

---
**Source fingerprint (SHA-256):** `50dad7242d6389d6dc99b4fbbb1ec3d750efb3d6d71a279ebe3ea9f7e3fa0cc3`
