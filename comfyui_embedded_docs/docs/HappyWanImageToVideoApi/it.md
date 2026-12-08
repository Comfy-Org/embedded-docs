# HappyWan Image to Video

Questo nodo genera un video da un primo frame, un ultimo frame o entrambi utilizzando il modello HappyWan. Collega almeno uno dei due frame e descrivi il movimento desiderato; il nodo invia la richiesta all'API Wan e restituisce la clip completata insieme al suo frame finale, così puoi concatenare ulteriori inquadrature da dove è terminato il video.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `model` | La variante del modello HappyWan da utilizzare. `happywan-prime` è la variante con maggiore fedeltà e ha un costo più alto. | DYNAMIC_COMBO | Sì | `"happywan"`<br>`"happywan-prime"` |

### Input di happywan e happywan-prime

Entrambe le varianti del modello espongono lo stesso set di parametri.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `first_frame` | Il frame da cui inizia il video. Collega `first_frame`, `last_frame` o entrambi; il nodo restituisce un errore quando nessuno dei due è collegato. | IMAGE | No | Immagine singola, almeno 240×240 px, proporzioni fino a 8:1 |
| `last_frame` | Il frame su cui termina il video. Collega `first_frame`, `last_frame` o entrambi. | IMAGE | No | Immagine singola, almeno 240×240 px, proporzioni fino a 8:1 |
| `prompt` | Descrive il movimento e la scena. Può essere lasciato vuoto. | STRING | Sì | Fino a 25000 caratteri |
| `resolution` | Risoluzione dell'output. (predefinito: `"720P"`) | COMBO | Sì | `"480P"`<br>`"720P"`<br>`"1080P"` |
| `ratio` | Proporzioni dell'output. Con `"adaptive"`, l'output mantiene la forma del primo frame, oppure dell'ultimo frame quando è l'unico collegato; gli altri valori ritagliano il frame. | COMBO | Sì | `"adaptive"`<br>`"16:9"`<br>`"9:16"`<br>`"1:1"`<br>`"4:3"`<br>`"3:4"`<br>`"21:9"` |
| `duration` | Durata dell'output in secondi. Con `"auto"`, il modello sceglie la lunghezza, fino a 45 secondi. (predefinito: `"5"`) | COMBO | Sì | `"auto"`<br>`"2"` fino a `"45"` (secondi interi) |
| `audio` | Indica se il video di output contiene una traccia audio. (predefinito: true) | BOOLEAN | Sì | true<br>false |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 2147483647 |
| `watermark` | Indica se aggiungere al risultato una filigrana generata dall'IA. Opzione avanzata. (predefinito: false) | BOOLEAN | Sì | true<br>false |

**Vincoli:**

- Almeno uno tra `first_frame` e `last_frame` deve essere collegato; in caso contrario il nodo restituisce un errore.
- Ogni frame collegato deve essere un'immagine singola, non un batch, deve essere di almeno 240×240 pixel e non deve avere un rapporto più estremo di 8:1 in nessuna delle due direzioni.
- Con `ratio` impostato su `"adaptive"`, l'output assume la forma del frame collegato. Qualsiasi altro valore ritaglia il frame a quel rapporto.

## Output

| Nome output | Descrizione | Tipo di dati |
| --- | --- | --- |
| `video` | Il video generato. Include una traccia audio quando `audio` è abilitato. | VIDEO |
| `last_frame` | Il frame finale del video generato, utilizzabile come primo frame di un'inquadratura successiva. | IMAGE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/HappyWanImageToVideoApi/it.md)

---
**Source fingerprint (SHA-256):** `928c14867756775354005e942ef7a21d1cec54b1d9d93faf068dc614eaedd354`
