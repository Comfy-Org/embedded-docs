# Estendi video HappyWan

Questo nodo estende un video in avanti o all'indietro utilizzando il modello HappyWan. Collegare la clip e descrivere cosa accade dopo, o cosa è accaduto prima, e il nodo restituisce solo la parte appena generata. Unire la parte originale e quella nuova con il nodo Concatenate Video per ottenere una clip più lunga.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `modello` | La variante del modello HappyWan da utilizzare. `happywan-prime` è la variante a maggiore fedeltà e ha un prezzo più elevato. | DYNAMIC_COMBO | Sì | `"happywan"`<br>`"happywan-prime"` |

### Input di happywan e happywan-prime

Entrambe le varianti del modello espongono lo stesso insieme di parametri tranne `resolution`: `happywan-prime` offre anche `"4K"` e `"4K HDR"`, e `"4K HDR"` genera un output HDR.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `video` | Il video da estendere. Scrivere il prompt come continuazione di questa clip. | VIDEO | Sì | 2 a 45 secondi, 24 a 60 fps, 240 a 4096 px per lato, al massimo 8:1, max 200 MB dopo la codifica H.264 MP4 |
| `prompt` | Descrive cosa accade dopo il video. Per estendere all'indietro, descrivere cosa accade prima, ad esempio "Prima di questa clip, ...". Può essere lasciato vuoto. | STRING | Sì | Fino a 25000 caratteri |
| `resolution` | Risoluzione di output. (predefinito: `"720P"`) | COMBO | Sì | `"480P"`<br>`"720P"`<br>`"1080P"`<br>`"4K"`<br>`"4K HDR"` |
| `duration` | Durata della nuova parte in secondi. Con `"auto"`, il modello sceglie la lunghezza, fino a 45 secondi. (predefinito: `"5"`) | COMBO | Sì | `"auto"`<br>`"2"` a `"45"` (secondi interi) |
| `audio` | Indica se il video di output contiene una traccia audio. (predefinito: true) | BOOLEAN | Sì | true<br>false |
| `seed` | Il parametro `seed` controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 2147483647 |
| `watermark` | Indica se aggiungere al risultato una filigrana generata dall'IA. Opzione avanzata. (predefinito: false) | BOOLEAN | Sì | true<br>false |

**Vincoli:**

- Il video di input deve durare da 2 a 45 secondi, avere 24 a 60 fps, 240 a 4096 pixel su ciascun lato e un rapporto massimo di 8:1 in una qualsiasi delle due direzioni. Il nodo lo ricodifica in H.264 MP4 prima del caricamento e tale copia codificata deve rimanere sotto i 200 MB, quindi un file sorgente inferiore a 200 MB può comunque essere rifiutato. I video HDR (HDR o HDR PQ) non sono accettati; collegare un video SDR.
- L'output contiene solo la nuova parte; il video sorgente non è incluso. Usare Concatenate Video per unire le due parti.
- L'output mantiene le proporzioni del video di input e la sua durata corrisponde alla `duration` selezionata.

## Output

| Nome output | Descrizione | Tipo di dati |
| --- | --- | --- |
| `video` | La continuazione appena generata. Non include il video di input. | VIDEO |
| `last_frame` | L'ultimo fotogramma della continuazione, utilizzabile come primo fotogramma di un'inquadratura successiva. | IMAGE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanVideoExtendApi/it.md)

---
**Source fingerprint (SHA-256):** `0b718a4335db41e192ea022a1f248beb4c82e7eac56428ab9be6127aa138923b`
