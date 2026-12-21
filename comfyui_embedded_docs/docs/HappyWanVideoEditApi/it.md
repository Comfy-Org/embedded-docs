# Modifica video HappyWan

Questo nodo modifica un video esistente con istruzioni testuali utilizzando il modello HappyWan. Collega la clip da modificare e descrivi la modifica; immagini, video e audio di riferimento possono essere allegati come contesto aggiuntivo e citati nel prompt come `@Image1`, `@Video2` e `@Audio1`. L'output mantiene la durata e la forma del video di input.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `modello` | La variante del modello HappyWan da utilizzare. `happywan-prime` è la variante a fedeltà superiore e ha un prezzo più alto. | DYNAMIC_COMBO | Sì | `"happywan"`<br>`"happywan-prime"` |

### Input di happywan e happywan-prime

Entrambe le varianti del modello espongono lo stesso insieme di parametri, tranne `resolution`: `happywan-prime` offre anche `"4K"` e `"4K HDR"`, e `"4K HDR"` genera un output HDR.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `video` | Il video da modificare. | VIDEO | Sì | 2 a 45 secondi, 24 a 60 fps, 240 a 4096 px per lato, al massimo 8:1, massimo 200 MB dopo la codifica H.264 MP4 |
| `prompt` | Descrive la modifica. Il video da modificare è `@Video1`; fai riferimento agli altri contenuti multimediali collegati come `@Image1`, `@Video2`, `@Audio1`. Può essere lasciato vuoto. | STRING | Sì | Fino a 25000 caratteri |
| `resolution` | Risoluzione di output. (predefinito: `"720P"`) | COMBO | Sì | `"480P"`<br>`"720P"`<br>`"1080P"`<br>`"4K"`<br>`"4K HDR"` |
| `audio` | Indica se il video di output contiene una traccia audio. (predefinito: true) | BOOLEAN | Sì | true<br>false |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 2147483647 |
| `watermark` | Indica se aggiungere al risultato una filigrana generata dall'IA. Opzione avanzata. (predefinito: false) | BOOLEAN | Sì | true<br>false |

### Input di riferimento

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `reference_images` | Slot espandibile: collega fino a 50 immagini di riferimento. I riferimenti sono numerati da image1 a image50 nell'ordine di input. | IMAGE | No | 0 a 50 immagini |
| `reference_videos` | Slot espandibile: collega fino a 9 video di riferimento aggiuntivi. Sono numerati da video2 a video10 perché il video modificato occupa il tag `@Video1`. | VIDEO | No | 0 a 9 video |
| `reference_audios` | Slot espandibile: collega fino a 10 clip audio di riferimento. I riferimenti sono numerati da audio1 a audio10 nell'ordine di input. | AUDIO | No | 0 a 10 clip audio |

**Vincoli:**

- Il video da modificare è sempre `@Video1` nel prompt, e i video di riferimento aggiuntivi iniziano da `@Video2`.
- Ogni immagine di riferimento deve contenere esattamente un'immagine, non un batch, deve essere di almeno 240×240 pixel e non deve avere un rapporto più estremo di 8:1 in nessuna direzione.
- Ogni video di riferimento deve durare da 2 a 45 secondi, avere 24 a 60 fps, 240 a 4096 pixel su ciascun lato e al massimo 8:1 in una delle due direzioni. Il nodo lo ricodifica in H.264 MP4 prima del caricamento, e quella copia codificata deve rimanere sotto 200 MB, quindi un file sorgente sotto 200 MB può comunque essere rifiutato. La durata combinata del video modificato e di tutti i video di riferimento non deve superare 45 secondi. I video HDR (HDR o HDR PQ) non sono accettati; collega video SDR.
- Ogni clip audio di riferimento deve durare da 2 a 45 secondi e la durata combinata di tutte le clip audio di riferimento non deve superare 45 secondi.
- L'output utilizza il rapporto d'aspetto e la durata del video di input; non esiste un'impostazione per modificarli.

## Output

| Nome output | Descrizione | Tipo di dati |
| --- | --- | --- |
| `video` | Il video modificato, con la stessa durata e forma dell'input. | VIDEO |
| `last_frame` | L'ultimo fotogramma del video modificato, utilizzabile come primo fotogramma di un'inquadratura successiva. | IMAGE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanVideoEditApi/it.md)

---
**Source fingerprint (SHA-256):** `1ed4e3b6e138d05d63977008a19964f2496dcadfc44304d17b3f5d5203426b37`
