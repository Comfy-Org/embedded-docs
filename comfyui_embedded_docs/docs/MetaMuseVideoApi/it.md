# Meta Muse Video

Meta Muse Video genera un video con audio a partire da un prompt testuale utilizzando il modello Meta Muse Video. Le immagini di riferimento e le clip audio sono facoltative: una singola immagine di riferimento viene utilizzata come primo fotogramma e il prompt può fare riferimento agli input collegati come @Image1, @Audio1 e così via.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `modello` | Modello da utilizzare. | DYNAMIC_COMBO | Sì | `"muse-video-2.0"` |

Selezionando un modello nell'elenco vengono visualizzate le impostazioni supportate dal modello. L'unico modello disponibile è `muse-video-2.0`; le sue impostazioni sono elencate di seguito.

### Input di muse-video-2.0

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `reference_images` | Fino a 20 immagini di riferimento. Una singola immagine viene utilizzata come primo fotogramma. Slot espandibile: collegare le immagini da `image_1` a `image_20`. | AUTOGROW | Sì | Fino a 20 immagini |
| `reference_audios` | Fino a 5 clip audio di riferimento. Slot espandibile: collegare le clip audio da `audio_1` a `audio_5`. | AUTOGROW | Sì | Fino a 5 clip audio |
| `prompt` | Descrive il video. Fare riferimento agli input collegati come @Image1, @Audio1, ..., numerati nell'ordine di input (almeno 1 carattere). | STRING | Sì | Testo multiriga (almeno 1 carattere) |
| `ratio` | Proporzioni del video di output. | COMBO | Sì | `"16:9"`<br>`"9:16"`<br>`"4:3"`<br>`"3:4"`<br>`"1:1"`<br>`"21:9"` |
| `duration` | Durata del video di output in secondi (predefinito: 10). | INT | Sì | 4 a 30 |
| `seed` | Seed per determinare se il nodo deve essere rieseguito; l'API non ha un seed, quindi i risultati effettivi sono non deterministici indipendentemente da questo valore (predefinito: 42). | INT | Sì | 0 a 2147483647 |

**Nota:** Il prompt deve contenere almeno un carattere. Il parametro `seed` controlla solo quando il nodo viene rieseguito; non viene inviato all'API, quindi i risultati generati sono non deterministici.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `VIDEO` | Il video generato con audio. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MetaMuseVideoApi/it.md)

---
**Source fingerprint (SHA-256):** `a5a4706c27a9c39f4441c0017a294efdf8ee9354b6becf3234aa7964f8e6eda8`
