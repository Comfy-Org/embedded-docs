# HappyWan Video Edit

Questo nodo modifica un video esistente con istruzioni testuali utilizzando il modello HappyWan. Collega la clip da modificare e descrivi la modifica; immagini, video e audio di riferimento possono essere allegati come contesto aggiuntivo e citati nel prompt come `@Image1`, `@Video2` e `@Audio1`. L'output mantiene la lunghezza e la forma del video di input.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `model` | La variante del modello HappyWan da utilizzare. `happywan-prime` è la variante a fedeltà più elevata e ha un costo superiore. | DYNAMIC_COMBO | Sì | `"happywan"`<br>`"happywan-prime"` |

### Input di happywan e happywan-prime

Entrambe le varianti del modello espongono lo stesso set di parametri.

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `video` | Il video da modificare. | VIDEO | Sì | da 2 a 45 secondi, da 24 a 60 fps, da 240 a 4096 px per lato, al massimo 8:1, max 100 MB dopo codifica H.264 MP4 |
| `prompt` | Descrive la modifica. Il video da modificare è `@Video1`; fai riferimento agli altri media collegati come `@Image1`, `@Video2`, `@Audio1`. Può essere lasciato vuoto. | STRING | Sì | Fino a 25000 caratteri |
| `resolution` | Risoluzione di output. (predefinito: `"720P"`) | COMBO | Sì | `"480P"`<br>`"720P"`<br>`"1080P"` |
| `audio` | Indica se il video di output contiene una traccia audio. (predefinito: true) | BOOLEAN | Sì | true<br>false |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | da 0 a 2147483647 |
| `watermark` | Indica se aggiungere al risultato una filigrana generata dall'IA. Opzione avanzata. (predefinito: false) | BOOLEAN | Sì | true<br>false |

### Input di riferimento

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `reference_images` | Slot espandibile: collega fino a 50 immagini di riferimento. I riferimenti sono numerati da image1 a image50 nell'ordine di input. | IMAGE | No | da 0 a 50 immagini |
| `reference_videos` | Slot espandibile: collega fino a 9 video di riferimento aggiuntivi. Sono numerati da video2 a video10 perché il video modificato occupa il tag `@Video1`. | VIDEO | No | da 0 a 9 video |
| `reference_audios` | Slot espandibile: collega fino a 10 clip audio di riferimento. I riferimenti sono numerati da audio1 a audio10 nell'ordine di input. | AUDIO | No | da 0 a 10 clip audio |

**Vincoli:**

- Il video da modificare è sempre `@Video1` nel prompt, e i video di riferimento aggiuntivi iniziano da `@Video2`.
- Ogni immagine di riferimento deve contenere esattamente un'immagine, non un batch, deve essere di almeno 240×240 pixel e non deve superare un rapporto di 8:1 in nessuna delle due direzioni.
- Ogni video di riferimento deve durare da 2 a 45 secondi, avere da 24 a 60 fps, da 240 a 4096 pixel su ciascun lato e non deve superare 8:1 in nessuna delle due direzioni. Il nodo lo ricodifica in H.264 MP4 prima del caricamento, e quella copia codificata deve rimanere sotto i 100 MB, quindi un file sorgente inferiore a 100 MB può comunque essere rifiutato. La durata combinata del video modificato e di tutti i video di riferimento non deve superare i 45 secondi.
- Ogni clip audio di riferimento deve durare da 2 a 45 secondi, e la durata combinata di tutte le clip audio di riferimento non deve superare i 45 secondi.
- L'output utilizza le proporzioni e la durata del video di input; non esiste un'impostazione per modificarle.

## Output

| Nome output | Descrizione | Tipo di dato |
| --- | --- | --- |
| `video` | Il video modificato, con la stessa lunghezza e forma dell'input. | VIDEO |
| `last_frame` | L'ultimo fotogramma del video modificato, utilizzabile come primo fotogramma di un'inquadratura successiva. | IMAGE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanVideoEditApi/it.md)

---
**Source fingerprint (SHA-256):** `91a200ba34695eb53fc4d30d92f216878abf0dbbfbb2a4544cd63cdc6e82e80b`
