# Hi3D: Dividi modello

Taglia un modello in parti stampabili con Hi3D. Ogni parte viene restituita come mesh separata in un unico file GLB, così si apre come kit in un visualizzatore 3D o in uno slicer.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `model_3d` | Modello da dividere. GLB, STL o OBJ, fino a 200 MB. | FILE3D | Sì | GLB<br>STL<br>OBJ |
| `modalità` | `"character"` divide una figura secondo un layout di parti, `"general"` divide qualsiasi modello in parti in base alla forma. Selezionando una modalità vengono mostrati i relativi input. | DYNAMIC_COMBO | Sì | `"character"`<br>`"general"` |
| `seed` | Seed che controlla se il nodo viene rieseguito; i risultati non sono deterministici indipendentemente dal seed (predefinito: 42). | INT | Sì | 0 a 2147483647 |

### Input di Character

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `template` | Layout delle parti lungo cui tagliare la figura (predefinito: `"6 parts: head, torso, 2 arms, 2 legs"`). | COMBO | Sì | `"2 parts: head, body"`<br>`"3 parts: head, torso with arms, legs"`<br>`"4 parts: head, torso with arms, 2 legs"`<br>`"4 parts: head with torso, 2 arms, legs"`<br>`"5 parts: head with torso, 2 arms, 2 legs"`<br>`"6 parts: head, torso, 2 arms, 2 legs"` |
| `joint` | Stile di connessione tra le parti (predefinito: `"ball"`). | COMBO | Sì | `"none"`<br>`"ball"`<br>`"dovetail"`<br>`"pin"` |
| `merge_joints` | Collega i giunti alle parti invece di renderli pezzi separati (predefinito: True). Ignorato quando `joint` è `"none"`. | BOOLEAN | Sì | True / False |

### Input di General

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `detail` | Quanto finemente viene diviso il modello (predefinito: `"medium"`). | COMBO | Sì | `"low"`<br>`"medium"`<br>`"high"` |

**Nota:** L'input deve essere GLB, STL o OBJ. Il nodo controlla il formato prima del caricamento e rifiuta gli altri formati.

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|--------------|
| `GLB` | Un file GLB con ciascuna parte come mesh separata. | FILE3DGLB |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DSplitModelNode/it.md)

---
**Source fingerprint (SHA-256):** `d1f50abfffe008c836d4d58146494d8cdd42ba89c130f51b62305032b6851e20`
