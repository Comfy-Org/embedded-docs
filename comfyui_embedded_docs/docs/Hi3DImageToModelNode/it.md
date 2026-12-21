# Hi3D: Da immagine a modello

Genera un modello 3D da una singola immagine con Hi3D v3.0. Scegli un livello: Flash è il più veloce e sceglie autonomamente il numero di facce; Quality e Master consentono di impostare un budget di facce per la mesh finale. Il nodo restituisce un file, un GLB texturizzato o un STL semplice per la stampa.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `immagine` | Immagine dell'oggetto da trasformare in un modello 3D. | IMAGE | Sì | Immagine singola |
| `modello` | Livello di qualità. `"Flash"` è il più veloce e sceglie autonomamente il numero di facce; `"Quality"` e `"Master"` consentono di impostare `face_count` fino a 2.000.000 e 5.000.000 di facce. La selezione di un livello mostra i relativi input `texture`, `remove_background`, `format` e `seed`. | DYNAMIC_COMBO | Sì | `"Flash"`<br>`"Quality"`<br>`"Master"` |

### Input di Flash

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `texture` | `"geometry only"` salta la texturizzazione, `"texture"` aggiunge la mappa di colore, `"texture + PBR"` aggiunge una mappa metallic-roughness (predefinito: `"texture + PBR"`). | COMBO | Sì | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `remove_background` | Ritaglia il soggetto dallo sfondo (predefinito: True). Disattivalo per costruire l'intera scena, sfondo incluso. | BOOLEAN | Sì | True / False |
| `format` | Formato del file di output (predefinito: `"GLB"`). STL non ha texture. | COMBO | Sì | `"GLB"`<br>`"STL"` |
| `seed` | Seed che controlla se il nodo viene rieseguito; i risultati non sono deterministici a prescindere dal seed (predefinito: 42). | INT | Sì | 0 a 2147483647 |

### Input di Quality

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `texture` | `"geometry only"` salta la texturizzazione, `"texture"` aggiunge la mappa di colore, `"texture + PBR"` aggiunge una mappa metallic-roughness (predefinito: `"texture + PBR"`). | COMBO | Sì | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `face_count` | Numero di facce nella mesh generata (predefinito: 2000000). | INT | Sì | 100000 a 2000000 (passo 10000) |
| `remove_background` | Ritaglia il soggetto dallo sfondo (predefinito: True). Disattivalo per costruire l'intera scena, sfondo incluso. | BOOLEAN | Sì | True / False |
| `format` | Formato del file di output (predefinito: `"GLB"`). STL non ha texture. | COMBO | Sì | `"GLB"`<br>`"STL"` |
| `seed` | Seed che controlla se il nodo viene rieseguito; i risultati non sono deterministici a prescindere dal seed (predefinito: 42). | INT | Sì | 0 a 2147483647 |

### Input di Master

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `texture` | `"geometry only"` salta la texturizzazione, `"texture"` aggiunge la mappa di colore, `"texture + PBR"` aggiunge una mappa metallic-roughness (predefinito: `"texture + PBR"`). | COMBO | Sì | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `face_count` | Numero di facce nella mesh generata (predefinito: 5000000). | INT | Sì | 100000 a 5000000 (passo 10000) |
| `remove_background` | Ritaglia il soggetto dallo sfondo (predefinito: True). Disattivalo per costruire l'intera scena, sfondo incluso. | BOOLEAN | Sì | True / False |
| `format` | Formato del file di output (predefinito: `"GLB"`). STL non ha texture. | COMBO | Sì | `"GLB"`<br>`"STL"` |
| `seed` | Seed che controlla se il nodo viene rieseguito; i risultati non sono deterministici a prescindere dal seed (predefinito: 42). | INT | Sì | 0 a 2147483647 |

**Nota:** `"Flash"` non ha un input `face_count`; sceglie autonomamente il numero di facce.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `model_3d` | Il modello 3D generato nel formato selezionato. | FILE3D |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DImageToModelNode/it.md)

---
**Source fingerprint (SHA-256):** `df3a70b35d8d4d98ab0a7460e9aa7da697eca0a369b3fea9fc0762b92369e043`
