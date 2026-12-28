# Estensione video Meta Muse

Meta Muse Video Extend estende un video esistente guidato da un prompt testuale, utilizzando il modello Meta Muse Video.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `modello` | Modello da utilizzare. | DYNAMIC_COMBO | Sì | `"muse-video-2.0"` |

Selezionando un modello nell'elenco vengono visualizzate le impostazioni supportate dal modello. L'unico modello disponibile è `muse-video-2.0`; le sue impostazioni sono elencate di seguito.

### Input di muse-video-2.0

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `video` | Video da estendere. Addebitato per secondo di video di input. | VIDEO | Sì | 4 a 30 secondi |
| `prompt` | Descrive come continua il video (almeno 1 carattere). | STRING | Sì | Testo multiriga (almeno 1 carattere) |
| `ratio` | Proporzioni del video di output. | COMBO | Sì | `"16:9"`<br>`"9:16"`<br>`"4:3"`<br>`"3:4"`<br>`"1:1"`<br>`"21:9"` |
| `duration` | Durata del video aggiunto in secondi (predefinito: 10). | INT | Sì | 4 a 30 |
| `seed` | Seed per determinare se il nodo deve essere rieseguito; l'API non dispone di un seed, quindi i risultati effettivi sono non deterministici indipendentemente da questo valore (predefinito: 42). | INT | Sì | 0 a 2147483647 |

**Nota:** il video di input deve essere a 24 fps, lungo almeno 4 secondi, di al massimo 50 MB se codificato come MP4 e di una di queste dimensioni: 1280x720, 720x1280, 960x720, 720x960, 720x720 o 1680x720. Il prompt deve contenere almeno un carattere.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `VIDEO` | Il video esteso con audio. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MetaMuseVideoExtendApi/it.md)

---
**Source fingerprint (SHA-256):** `8a770cf07270fb8e00b48470ff2f516434603cf9fafd0b3cfc57071cf89c05ef`
