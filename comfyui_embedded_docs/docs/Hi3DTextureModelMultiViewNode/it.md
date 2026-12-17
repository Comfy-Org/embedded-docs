# Hi3D: Modello con texture (viste multiple)

Dipingi un modello GLB esistente da una vista frontale e, facoltativamente, da viste posteriore, sinistra e destra con Hi3D. La geometria viene mantenuta; le viste guidano solo la texture.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `model_3d` | Qualsiasi modello GLB, con o senza texture. La geometria viene mantenuta. | FILE3D | Sì | GLB |
| `frontale` | Vista frontale del modello che fornisce i nuovi colori. Obbligatoria. | IMAGE | Sì | Immagine singola |
| `posteriore` | Vista posteriore opzionale del modello. | IMAGE | No | Immagine singola |
| `sinistra` | Vista opzionale del lato sinistro del modello. | IMAGE | No | Immagine singola |
| `destra` | Vista opzionale del lato destro del modello. | IMAGE | No | Immagine singola |
| `pbr` | Aggiunge una mappa metallic-roughness (predefinito: True). | BOOLEAN | Sì | True o False |
| `seed` | Seed che controlla se il nodo viene rieseguito; i risultati non sono deterministici indipendentemente dal seed (predefinito: 42). | INT | Sì | 0 a 2147483647 |

**Nota:** L'input deve essere un file GLB. Il nodo controlla il formato prima del caricamento e rifiuta qualsiasi altro formato. Solo `front` è obbligatorio; collega qualsiasi combinazione di `back`, `left` e `right`.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `GLB` | Il modello ridipinto in formato GLB. | FILE3DGLB |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DTextureModelMultiViewNode/it.md)

---
**Source fingerprint (SHA-256):** `6de4c671c100724b5c7a46483f559133adef1543045c37bff7d83f607ad8fb47`
