# Modifica video Meta Muse

Meta Muse Video Edit modifica o segue video esistenti guidato da un prompt testuale, utilizzando il modello Meta Muse Video. Le immagini di riferimento e le clip audio sono facoltative e il prompt può fare riferimento agli input collegati come @Video1, @Image1, @Audio1 e così via.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `modello` | Modello da utilizzare. | DYNAMIC_COMBO | Sì | `"muse-video-2.0"` |

La selezione di un modello nell'elenco mostra le impostazioni supportate dal modello. L'unico modello disponibile è `muse-video-2.0`; le relative impostazioni sono elencate di seguito.

### Input di muse-video-2.0

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `reference_videos` | 1-5 video da modificare o seguire. Assegna a quello su cui intervenire il nome @Video1, @Video2, ...; i video che il prompt non nomina vengono usati tutti in ordine. Addebitato al secondo di video di input. Slot espandibile: collega i video a `video_1` fino a `video_5`. | AUTOGROW | Sì | 1 a 5 video |
| `reference_images` | Fino a 20 immagini di riferimento. Una singola immagine viene utilizzata come primo fotogramma. Slot espandibile: collega le immagini a `image_1` fino a `image_20`. | AUTOGROW | Sì | Fino a 20 immagini |
| `reference_audios` | Fino a 5 clip audio di riferimento. Slot espandibile: collega le clip audio a `audio_1` fino a `audio_5`. | AUTOGROW | Sì | Fino a 5 clip audio |
| `prompt` | Descrive il video. Fai riferimento agli input collegati come @Image1, @Video1, @Audio1, ..., numerati nell'ordine degli input (almeno 1 carattere). | STRING | Sì | Testo multiriga (almeno 1 carattere) |
| `ratio` | Rapporto d'aspetto del video di output. | COMBO | Sì | `"16:9"`<br>`"9:16"`<br>`"4:3"`<br>`"3:4"`<br>`"1:1"`<br>`"21:9"` |
| `duration` | Durata del video di output in secondi (predefinito: 10). | INT | Sì | 4 a 30 |
| `seed` | Seed per determinare se il nodo deve essere rieseguito; l'API non dispone di un seed, quindi i risultati effettivi non sono deterministici indipendentemente da questo valore (predefinito: 42). | INT | Sì | 0 a 2147483647 |

**Nota:** Ogni video di input deve essere a 24 fps, durare almeno 4 secondi, avere al massimo 50 MB se codificato come MP4 e avere una di queste dimensioni: 1280x720, 720x1280, 960x720, 720x960, 720x720 o 1680x720. I video di input nel loro insieme devono durare al massimo 30 secondi. Il prompt deve contenere almeno un carattere.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `VIDEO` | Il video modificato o generato con audio. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MetaMuseVideoEditApi/it.md)

---
**Source fingerprint (SHA-256):** `cc824af2ee7d98d903b56e68d0a739e193b4929b3e49739ef4604b95282a1cb6`
