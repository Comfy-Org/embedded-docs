# HappyWan da immagine a video

Questo nodo genera un video a partire da un primo fotogramma, un fotogramma finale o entrambi, utilizzando il modello HappyWan. Collega almeno uno dei due fotogrammi e descrivi il movimento desiderato; il nodo invia la richiesta all'API Wan e restituisce la clip completata insieme al relativo fotogramma finale, così puoi concatenare ulteriori inquadrature dal punto in cui il video è terminato.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `modello` | La variante del modello HappyWan da utilizzare. `happywan-prime` è la variante a maggiore fedeltà e ha un costo maggiore. | DYNAMIC_COMBO | Sì | `"happywan"`<br>`"happywan-prime"` |

### Input di happywan e happywan-prime

Entrambe le varianti del modello espongono lo stesso insieme di parametri, tranne `resolution`: `happywan-prime` offre anche `"4K"` e `"4K HDR"`, e `"4K HDR"` genera un output HDR.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `first_frame` | Il fotogramma da cui inizia il video. Collega `first_frame`, `last_frame` o entrambi; il nodo genera un errore se nessuno dei due è collegato. | IMAGE | No | Immagine singola, da 240 a 8000 px per lato, rapporto d'aspetto fino a 8:1 |
| `last_frame` | Il fotogramma su cui termina il video. Collega `first_frame`, `last_frame` o entrambi. | IMAGE | No | Immagine singola, da 240 a 8000 px per lato, rapporto d'aspetto fino a 8:1 |
| `prompt` | Descrive il movimento e la scena. Può essere lasciato vuoto. | STRING | Sì | Fino a 25000 caratteri |
| `resolution` | Risoluzione dell'output. (predefinito: `"720P"`) | COMBO | Sì | `"480P"`<br>`"720P"`<br>`"1080P"`<br>`"4K"`<br>`"4K HDR"` |
| `ratio` | Rapporto d'aspetto dell'output. Con `"adaptive"`, l'output mantiene la forma del primo fotogramma, oppure del fotogramma finale quando è l'unico collegato; gli altri valori ritagliano il fotogramma. | COMBO | Sì | `"adaptive"`<br>`"16:9"`<br>`"9:16"`<br>`"1:1"`<br>`"4:3"`<br>`"3:4"`<br>`"21:9"` |
| `duration` | Durata dell'output in secondi. Con `"auto"`, il modello sceglie la lunghezza, fino a 45 secondi. (predefinito: `"5"`) | COMBO | Sì | `"auto"`<br>`"2"` fino a `"45"` (secondi interi) |
| `audio` | Indica se il video di output contiene una traccia audio. (predefinito: true) | BOOLEAN | Sì | true<br>false |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | Da 0 a 2147483647 |
| `watermark` | Indica se aggiungere al risultato una filigrana generata dall'IA. Opzione avanzata. (predefinito: false) | BOOLEAN | Sì | true<br>false |

**Vincoli:**

- Almeno uno tra `first_frame` e `last_frame` deve essere collegato, altrimenti il nodo genera un errore.
- Ogni fotogramma collegato deve essere un'immagine singola, non un batch, deve avere da 240 a 8000 pixel per lato e non deve superare un rapporto di 8:1 in nessuna delle due direzioni.
- Con `ratio` impostato su `"adaptive"`, l'output assume la forma del fotogramma collegato. Qualsiasi altro valore ritaglia il fotogramma a quel rapporto.

## Output

| Nome output | Descrizione | Tipo di dati |
| --- | --- | --- |
| `video` | Il video generato. Include una traccia audio quando `audio` è abilitato. | VIDEO |
| `last_frame` | Il fotogramma finale del video generato, utilizzabile come primo fotogramma di un'inquadratura successiva. | IMAGE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanImageToVideoApi/it.md)

---
**Source fingerprint (SHA-256):** `23527e4ff2e46ecbc7bdb0d8bb25980d9b3806691bcf2c08998b0eec0e13b7bc`
