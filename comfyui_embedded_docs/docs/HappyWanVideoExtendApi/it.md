# HappyWan Video Extend

Questo nodo continua un video in avanti o all'indietro utilizzando il modello HappyWan. Collega la clip e descrivi cosa succede dopo, oppure cosa è successo prima, e il nodo restituisce solo la parte appena generata. Unisci la parte originale e quella nuova con il nodo Concatenate Video per ottenere un'unica clip più lunga.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `model` | La variante del modello HappyWan da utilizzare. `happywan-prime` è la variante con fedeltà superiore e ha un prezzo più alto. | DYNAMIC_COMBO | Sì | `"happywan"`<br>`"happywan-prime"` |

### Input di happywan e happywan-prime

Entrambe le varianti del modello presentano lo stesso set di parametri.

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `video` | Il video da estendere. Scrivi il prompt come continuazione di questa clip. | VIDEO | Sì | Da 2 a 45 secondi, da 24 a 60 fps, da 240 a 4096 px per lato, al massimo 8:1, massimo 100 MB dopo codifica H.264 MP4 |
| `prompt` | Descrive cosa succede dopo il video. Per estendere all'indietro, descrivi cosa è successo prima, ad esempio "Prima di questa clip, ...". Può essere lasciato vuoto. | STRING | Sì | Fino a 25000 caratteri |
| `resolution` | Risoluzione di output. (predefinito: `"720P"`) | COMBO | Sì | `"480P"`<br>`"720P"`<br>`"1080P"` |
| `duration` | Durata della nuova parte in secondi. Con `"auto"`, il modello sceglie la lunghezza, fino a 45 secondi. (predefinito: `"5"`) | COMBO | Sì | `"auto"`<br>da `"2"` a `"45"` (secondi interi) |
| `audio` | Indica se il video di output contiene una traccia audio. (predefinito: true) | BOOLEAN | Sì | true<br>false |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | Da 0 a 2147483647 |
| `watermark` | Indica se aggiungere una filigrana generata dall'IA al risultato. Opzione avanzata. (predefinito: false) | BOOLEAN | Sì | true<br>false |

**Vincoli:**

- Il video di input deve durare da 2 a 45 secondi, avere da 24 a 60 fps, da 240 a 4096 pixel per lato e un rapporto massimo di 8:1 in entrambe le direzioni. Il nodo lo ricodifica in H.264 MP4 prima del caricamento e la copia codificata deve rimanere sotto i 100 MB, quindi un file di origine sotto i 100 MB può comunque essere rifiutato.
- L'output contiene solo la nuova parte; il video di origine non è incluso. Usa Concatenate Video per unire le due parti.
- L'output mantiene le proporzioni del video di input e la sua durata corrisponde al valore `duration` selezionato.

## Output

| Nome output | Descrizione | Tipo di dato |
| --- | --- | --- |
| `video` | La continuazione appena generata. Non include il video di input. | VIDEO |
| `last_frame` | Il fotogramma finale della continuazione, utilizzabile come primo fotogramma di un'inquadratura successiva. | IMAGE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanVideoExtendApi/it.md)

---
**Source fingerprint (SHA-256):** `6e5708278abcb05759019201abc7a8118f88d883ba263701dd764db82a9216d8`
