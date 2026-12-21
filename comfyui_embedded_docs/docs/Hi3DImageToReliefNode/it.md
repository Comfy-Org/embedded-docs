# Hi3D: Da immagine a rilievo

Trasforma un'immagine in una mesh di rilievo stampabile con Hi3D. Le dimensioni sono in millimetri, quindi il risultato può essere inviato direttamente a uno slicer.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `immagine` | Immagine da trasformare in un rilievo. | IMAGE | Sì | Immagine singola |
| `modello` | Versione del modello di rilievo Hi3D (predefinito: `"pro"`). | COMBO | Sì | `"base"`<br>`"pro"` |
| `width_mm` | Larghezza dell'intera immagine, compresi i margini trasparenti, in millimetri (predefinito: 40). | INT | Sì | 20 a 600 |
| `height_mm` | Altezza del rilievo in millimetri (predefinito: 1.3). | FLOAT | Sì | 0.1 a 50.0 (passo 0.1) |
| `stile` | `"emboss"` solleva il soggetto, `"engrave"` lo incide (predefinito: `"emboss"`). | COMBO | Sì | `"emboss"`<br>`"engrave"` |
| `sfondo` | `"remove"` ritaglia il rilievo sul contorno del soggetto, `"keep"` lo costruisce su una piastra di base. Selezionando un'opzione vengono mostrati i relativi input. | DYNAMIC_COMBO | Sì | `"remove"`<br>`"keep"` |
| `formato` | Formato del file di output (predefinito: `"GLB"`). STL non ha colore. | COMBO | Sì | `"GLB"`<br>`"STL"` |
| `seme` | Seed che controlla se il nodo viene eseguito nuovamente; i risultati non sono deterministici indipendentemente dal seed (predefinito: 42). | INT | Sì | 0 a 2147483647 |

### Input di Remove

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `strength` | Quanta parte dell'immagine attorno al soggetto viene eliminata. Valori più alti rimuovono di più (predefinito: 0.02). | FLOAT | Sì | 0.0 a 1.0 (passo 0.01) |

### Input di Keep

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `base_shape` | Forma della piastra di base (predefinito: `"square"`). | COMBO | Sì | `"square"`<br>`"circle"` |
| `base_thickness_mm` | Spessore della piastra di base in millimetri (predefinito: 1.0). | FLOAT | Sì | 0.1 a 20.0 (passo 0.1) |

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `model_3d` | La mesh di rilievo nel formato selezionato. | FILE3D |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DImageToReliefNode/it.md)

---
**Source fingerprint (SHA-256):** `3ea79075f2625299aa590829c1694948dc1040c3b634c74399d2ad91f264535e`
