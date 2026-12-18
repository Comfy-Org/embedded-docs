# Rodin 3D Gen-2.5 - Testo a 3D

## Panoramica

Genera un modello 3D da un prompt testuale utilizzando l'API Rodin Gen-2.5. Puoi scegliere tra diverse modalità di qualità (Fast, Regular o Extreme-High) per bilanciare velocità di generazione e qualità dell'output.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `prompt` | Prompt testuale per il modello 3D. | STRING | Sì | 1 a 1024 caratteri |
| `modalità` | La modalità di qualità e velocità di generazione. `"Fast"` è la più veloce, `"Extreme-High"` produce la qualità più alta ma richiede più tempo. | COMBO | Sì | `"Fast"`<br>`"Regular"`<br>`"Extreme-High"` |
| `materiale` | Lo stile del materiale per il modello 3D generato. | COMBO | Sì | `"PBR"`<br>`"Matte"`<br>`"Shiny"` |
| `formato_file_geometria` | Il formato file per il modello 3D di output. | COMBO | Sì | `"glb"`<br>`"obj"`<br>`"stl"`<br>`"usdz"` |
| `modalità_texture` | Modalità di generazione delle texture. `"None"` non produce texture, `"Generated"` crea texture standard, `"Generated+HD"` crea texture ad alta definizione. | COMBO | Sì | `"None"`<br>`"Generated"`<br>`"Generated+HD"` |
| `seed` | Seed casuale per risultati riproducibili. Utilizzando lo stesso seed con gli stessi input si otterrà lo stesso output. | INT | Sì | 0 a 2147483647 |
| `TAPose` | Indica se applicare la posa a T (braccia distese) al modello generato. | BOOLEAN | Sì | True / False |
| `texture_hd` | Indica se generare texture ad alta definizione per il modello. | BOOLEAN | Sì | True / False |
| `texture_delight` | Indica se applicare texture delight (qualità della texture migliorata) al modello. | BOOLEAN | Sì | True / False |
| `addon_highpack` | Indica se generare una versione ad alto numero di poligoni del modello in aggiunta a quella standard. | BOOLEAN | Sì | True / False |
| `larghezza_bbox` | La larghezza del bounding box in unità mondo. | INT | Sì | 1 a 1000 |
| `altezza_bbox` | L'altezza del bounding box in unità mondo. | INT | Sì | 1 a 1000 |
| `lunghezza_bbox` | La lunghezza del bounding box in unità mondo. | INT | Sì | 1 a 1000 |
| `altezza_cm` | L'altezza del modello generato in centimetri. | INT | Sì | 1 a 300 |

**Nota:** Il parametro `prompt` deve avere una lunghezza compresa tra 1 e 1024 caratteri. Il parametro `seed` assume il valore predefinito 0 (casuale) se non specificato.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `file_modello` | Il file del modello 3D generato nel formato specificato. | FILE3DANY |
| `rodin_task_id` | L'ID attività di questa generazione. Passalo a un nodo Rodin successivo che accetta un `rodin_task_id` invece di caricare nuovamente il file del modello. | RODIN_TASK_ID, STRING |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Rodin3D_Gen25_Text/it.md)

---
**Source fingerprint (SHA-256):** `906963b189eb1088346644e350079796874d1d1ddc4ae6ef00395a47582ac173`
