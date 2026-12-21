# Hi3D: Da viste multiple a modello

Crea un modello 3D da una vista frontale più viste opzionali posteriore, sinistra e destra con Hi3D v3.0. Le angolazioni aggiuntive completano le superfici che una singola immagine non può mostrare. I livelli Quality e Master stabiliscono quanti poligoni avrà la mesh finale e il risultato è un singolo file GLB o STL.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `fronte` | Vista frontale dell'oggetto. Obbligatoria. | IMAGE | Sì | Immagine singola |
| `retro` | Vista posteriore opzionale dell'oggetto. | IMAGE | No | Immagine singola |
| `sinistra` | Vista opzionale del lato sinistro dell'oggetto. | IMAGE | No | Immagine singola |
| `destra` | Vista opzionale del lato destro dell'oggetto. | IMAGE | No | Immagine singola |
| `modello` | Livello di qualità. `"Quality"` consente di impostare `face_count` fino a 2.000.000 di poligoni, `"Master"` fino a 5.000.000. Selezionando un livello vengono mostrati i relativi input `texture`, `face_count`, `remove_background`, `format` e `seed`. | DYNAMIC_COMBO | Sì | `"Quality"`<br>`"Master"` |

### Input di Quality

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `texture` | `"geometry only"` salta la texturizzazione, `"texture"` aggiunge la mappa colore, `"texture + PBR"` aggiunge una mappa metallic-roughness (predefinito: `"texture + PBR"`). | COMBO | Sì | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `face_count` | Numero di poligoni nella mesh generata (predefinito: 2000000). | INT | Sì | 100000 a 2000000 (passo 10000) |
| `remove_background` | Ritaglia il soggetto dallo sfondo (predefinito: True). Disattiva per generare l'intera scena, sfondo incluso. | BOOLEAN | Sì | True / False |
| `format` | Formato del file di output (predefinito: `"GLB"`). STL non ha texture. | COMBO | Sì | `"GLB"`<br>`"STL"` |
| `seed` | Seed che controlla se il nodo viene rieseguito; i risultati sono non deterministici indipendentemente dal seed (predefinito: 42). | INT | Sì | 0 a 2147483647 |

### Input di Master

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `texture` | `"geometry only"` salta la texturizzazione, `"texture"` aggiunge la mappa colore, `"texture + PBR"` aggiunge una mappa metallic-roughness (predefinito: `"texture + PBR"`). | COMBO | Sì | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `face_count` | Numero di poligoni nella mesh generata (predefinito: 5000000). | INT | Sì | 100000 a 5000000 (passo 10000) |
| `remove_background` | Ritaglia il soggetto dallo sfondo (predefinito: True). Disattiva per generare l'intera scena, sfondo incluso. | BOOLEAN | Sì | True / False |
| `format` | Formato del file di output (predefinito: `"GLB"`). STL non ha texture. | COMBO | Sì | `"GLB"`<br>`"STL"` |
| `seed` | Seed che controlla se il nodo viene rieseguito; i risultati sono non deterministici indipendentemente dal seed (predefinito: 42). | INT | Sì | 0 a 2147483647 |

**Nota:** Solo `front` è obbligatorio. Collega qualsiasi combinazione di `back`, `left` e `right`, oppure lasciali vuoti.

## Output

| Nome dell'output | Descrizione | Tipo di dato |
|------------------|-------------|--------------|
| `model_3d` | Il modello 3D generato nel formato selezionato. | FILE3D |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DMultiViewToModelNode/it.md)

---
**Source fingerprint (SHA-256):** `76ffb4b80bd3c47e7d32a3a59c10f284ed756083342115194097bae93a459cd5`
