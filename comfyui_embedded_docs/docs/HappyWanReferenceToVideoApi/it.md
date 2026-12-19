# HappyWan da riferimento a video

Questo nodo genera un video a partire da un prompt testuale e da immagini, video e audio di riferimento facoltativi utilizzando il modello HappyWan. I media di riferimento possono essere combinati liberamente e citati nel prompt come `@Image1`, `@Video1` e `@Audio1`, consentendo al modello di trasferire un personaggio, uno stile o una colonna sonora dai riferimenti al nuovo clip.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `modello` | La variante del modello HappyWan da utilizzare. `happywan-prime` è la variante a maggiore fedeltà e ha un costo maggiore. | DYNAMIC_COMBO | Sì | `"happywan"`<br>`"happywan-prime"` |

### Input di happywan e happywan-prime

Entrambe le varianti del modello espongono lo stesso insieme di parametri, tranne `resolution`: `happywan-prime` offre anche `"4K"` e `"4K HDR"`, e `"4K HDR"` genera un output HDR.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `prompt` | Descrive il video. Fai riferimento ai media di riferimento collegati come `@Image1`, `@Video1`, `@Audio1`, numerati per tipo nell'ordine di input. Può essere lasciato vuoto. | STRING | Sì | Fino a 25000 caratteri |
| `resolution` | Risoluzione dell'output. (predefinito: `"720P"`) | COMBO | Sì | `"480P"`<br>`"720P"`<br>`"1080P"`<br>`"4K"`<br>`"4K HDR"` |
| `ratio` | Proporzioni dell'output. Con `"adaptive"`, la forma dell'output è derivata dalle immagini e dai video di riferimento collegati ed è 16:9 quando nessuno dei due è collegato; i riferimenti solo audio non modificano la forma. | COMBO | Sì | `"adaptive"`<br>`"16:9"`<br>`"9:16"`<br>`"1:1"`<br>`"4:3"`<br>`"3:4"`<br>`"21:9"` |
| `duration` | Durata dell'output in secondi. Con `"auto"`, il modello sceglie la lunghezza, fino a 45 secondi. (predefinito: `"5"`) | COMBO | Sì | `"auto"`<br>`"2"` a `"45"` (secondi interi) |
| `audio` | Indica se il video di output contiene una traccia audio. (predefinito: true) | BOOLEAN | Sì | true<br>false |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 2147483647 |
| `watermark` | Indica se aggiungere un watermark generato dall'IA al risultato. Opzione avanzata. (predefinito: false) | BOOLEAN | Sì | true<br>false |

### Input di riferimento

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `reference_images` | Slot espandibile: collega fino a 50 immagini di riferimento. I riferimenti sono numerati da image1 a image50 nell'ordine di input. | IMAGE | No | 0 a 50 immagini |
| `reference_videos` | Slot espandibile: collega fino a 10 video di riferimento. I riferimenti sono numerati da video1 a video10 nell'ordine di input. | VIDEO | No | 0 a 10 video |
| `reference_audios` | Slot espandibile: collega fino a 10 clip audio di riferimento. I riferimenti sono numerati da audio1 a audio10 nell'ordine di input. | AUDIO | No | 0 a 10 clip audio |

**Vincoli:**

- Fornisci un prompt o almeno un input di riferimento, altrimenti il nodo restituisce un errore.
- I tag di riferimento nel prompt devono corrispondere agli input collegati. Ad esempio, `@Image1` è la prima immagine di riferimento collegata e `@Video2` è il secondo video di riferimento collegato; i tag sono numerati separatamente per tipo nell'ordine di input e un tag che punta oltre il numero di input collegati viene rifiutato.
- Ogni immagine di riferimento deve contenere esattamente un'immagine, non un batch, deve essere di almeno 240×240 pixel e non deve superare un rapporto di 8:1 in nessuna direzione.
- Ogni video di riferimento deve durare da 2 a 45 secondi, avere da 24 a 60 fps, da 240 a 4096 pixel su ciascun lato e un rapporto massimo di 8:1 in entrambe le direzioni. Il nodo lo ricodifica in H.264 MP4 prima del caricamento e quella copia codificata deve rimanere sotto i 200 MB, quindi un file sorgente sotto i 200 MB può comunque essere rifiutato. La durata combinata di tutti i video di riferimento non deve superare i 45 secondi. I video HDR (HDR o HDR PQ) non sono accettati; collega un video SDR.
- Ogni clip audio di riferimento deve durare da 2 a 45 secondi e la durata combinata di tutte le clip audio di riferimento non deve superare i 45 secondi.

## Output

| Nome output | Descrizione | Tipo di dati |
| --- | --- | --- |
| `video` | Il video generato. Include una traccia audio quando `audio` è abilitato. | VIDEO |
| `last_frame` | L'ultimo fotogramma del video generato, utilizzabile come primo fotogramma di un'inquadratura successiva. | IMAGE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanReferenceToVideoApi/it.md)

---
**Source fingerprint (SHA-256):** `83789b49acec94bb46b7e6ecda7e89f638ed568d5c2cfa48576a0f96b57afbf3`
