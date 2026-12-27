# ByteDance Seedance 2.6 Da primo e ultimo fotogramma a video

Questo nodo genera un video a partire da un'immagine del primo fotogramma obbligatoria e un'immagine dell'ultimo fotogramma opzionale, utilizzando i modelli ByteDance Seedance. Descrivi il video con un prompt testuale; il primo fotogramma guida l'inizio del video e l'ultimo fotogramma ne guida la fine. Supporta Seedance 2.6, Seedance 2.5 e la famiglia Seedance 2.0 (Seedance 2.0, Seedance 2.0 Fast e Seedance 2.0 Mini). Selezionando il modello `Seedance 2.5 Draft` si ottiene invece un'anteprima rapida a 480p; collega il `draft_task_id` risultante al nodo ByteDance Seedance 2.5 Draft to Final Video per eseguire il rendering della versione finale a 1080p o 4k.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `modello` | Seedance 2.6 per il modello più recente, video da 720p a 4k fino a 30 secondi; Seedance 2.6 Flash per video da 480p a 1080p a costi inferiori fino a 30 secondi; Seedance 2.5 per video da 480p a 4k fino a 30 secondi; Seedance 2.5 Draft per un'anteprima rapida a 480p il cui output `draft_task_id` esegue il rendering della versione finale a 1080p o 4k nel nodo ByteDance Seedance 2.5 Draft to Final Video; Seedance 2.5 Flash per video 480p e 720p fino a 30 secondi; Seedance 2.0 per la massima qualità e il 4k; Fast per l'ottimizzazione della velocità; Mini per la generazione più rapida e a basso costo. Selezionando un modello vengono mostrati di seguito gli input specifici del modello. | DYNAMIC_COMBO | Sì | `"Seedance 2.6"`<br>`"Seedance 2.6 Flash"`<br>`"Seedance 2.5"`<br>`"Seedance 2.5 Draft"`<br>`"Seedance 2.5 Flash"`<br>`"Seedance 2.0"`<br>`"Seedance 2.0 Fast"`<br>`"Seedance 2.0 Mini"` |
| `primo frame` | Immagine del primo fotogramma per il video. | IMAGE | No | - |
| `ultimo frame` | Immagine dell'ultimo fotogramma per il video. | IMAGE | No | - |
| `ID asset primo frame` | asset_id Seedance da utilizzare come primo fotogramma. Mutuamente esclusivo con l'input immagine `first_frame`. Il valore predefinito è una stringa vuota. | STRING | No | - |
| `ID asset ultimo frame` | asset_id Seedance da utilizzare come ultimo fotogramma. Mutuamente esclusivo con l'input immagine `last_frame`. Il valore predefinito è una stringa vuota. | STRING | No | - |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. Il valore predefinito è 0. | INT | Sì | 0 a 2147483647 |
| `filigrana` | Indica se aggiungere una filigrana al video. Il valore predefinito è False. | BOOLEAN | Sì | False<br>True |

### Input di Seedance 2.6

Questi input vengono mostrati quando è selezionato `Seedance 2.6`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `prompt` | Prompt testuale per la generazione del video. Inserisci le battute parlate tra virgolette doppie per orientare il dialogo generato. | STRING | Sì | - |
| `resolution` | Risoluzione del video di output. Usa il valore esatto in minuscolo `"4k"` per il rendering a 4k. Il valore predefinito è 720p. | COMBO | Sì | `"720p"`<br>`"1080p"`<br>`"4k"` |
| `duration` | Durata del video di output in secondi (4-30). Il valore predefinito è 5. | INT | Sì | 4 a 30 |
| `generate_audio` | Abilita la generazione dell'audio per il video di output. Il valore predefinito è True. | BOOLEAN | Sì | False<br>True |
| `output_format` | Formato contenitore del video di output. Il valore predefinito è mp4. | COMBO | Sì | `"mp4"` |

### Input di Seedance 2.6 Flash

Questi input vengono mostrati quando è selezionato `Seedance 2.6 Flash`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `prompt` | Prompt testuale per la generazione del video. Inserisci le battute parlate tra virgolette doppie per orientare il dialogo generato. | STRING | Sì | - |
| `resolution` | Risoluzione del video di output. (predefinito: `"720p"`) | COMBO | Sì | `"480p"`<br>`"720p"`<br>`"1080p"` |
| `duration` | Durata del video di output in secondi (4-30). Il valore predefinito è 5. | INT | Sì | 4 a 30 |
| `generate_audio` | Abilita la generazione dell'audio per il video di output. Il valore predefinito è True. | BOOLEAN | Sì | False<br>True |
| `output_format` | Formato contenitore del video di output. Il valore predefinito è mp4. | COMBO | Sì | `"mp4"` |

### Input di Seedance 2.5

Questi input vengono mostrati quando è selezionato `Seedance 2.5`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `prompt` | Prompt testuale per la generazione del video. Inserisci le battute parlate tra virgolette doppie per orientare il dialogo generato. | STRING | Sì | - |
| `resolution` | Risoluzione del video di output. Il valore predefinito è 720p. Usa il valore esatto in minuscolo `"4k"` per il rendering a 4k. Il modello Seedance 2.5 Draft esegue il rendering solo a 480p; per ottenere il 4k, esegui il rendering della versione finale della bozza con il nodo ByteDance Seedance 2.5 Draft to Final Video e imposta la `resolution` di quel nodo su `"4k"` (il valore predefinito è `"1080p"`). Se riesegui la Draft, imposta prima il controllo del seed su fisso (oppure incolla il `draft_task_id` della bozza che hai revisionato in quel nodo); altrimenti la nuova esecuzione crea una nuova bozza e la versione finale non corrisponderà a quella revisionata. | COMBO | Sì | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"4k"` |
| `duration` | Durata del video di output in secondi (4-30). Il valore predefinito è 5. | INT | Sì | 4 a 30 |
| `generate_audio` | Abilita la generazione dell'audio per il video di output. Il valore predefinito è True. | BOOLEAN | Sì | False<br>True |
| `output_format` | Formato contenitore del video di output. Il valore predefinito è mp4. | COMBO | Sì | `"mp4"` |

### Input di Seedance 2.5 Draft

Questi input vengono mostrati quando è selezionato `Seedance 2.5 Draft`. L'insieme dei parametri corrisponde a Seedance 2.5 sopra riportato, tranne per il fatto che `resolution` offre solo `"480p"` (predefinito `"480p"`).

### Input di Seedance 2.5 Flash

Questi input vengono mostrati quando è selezionato `Seedance 2.5 Flash`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `prompt` | Prompt testuale per la generazione del video. Inserisci le battute parlate tra virgolette doppie per orientare il dialogo generato. | STRING | Sì | - |
| `resolution` | Risoluzione del video di output. (predefinito: `"720p"`) | COMBO | Sì | `"480p"`<br>`"720p"` |
| `duration` | Durata del video di output in secondi (4-30). Il valore predefinito è 5. | INT | Sì | 4 a 30 |
| `generate_audio` | Abilita la generazione dell'audio per il video di output. Il valore predefinito è True. | BOOLEAN | Sì | False<br>True |
| `output_format` | Formato contenitore del video di output. Il valore predefinito è mp4. | COMBO | Sì | `"mp4"` |

### Input di Seedance 2.0

Questi input vengono mostrati quando è selezionato `Seedance 2.0`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `prompt` | Prompt testuale per la generazione del video. | STRING | Sì | - |
| `resolution` | Risoluzione del video di output. | COMBO | Sì | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"4k"` |
| `ratio` | Proporzioni del video di output. Il valore predefinito è `adaptive`, che utilizza le proporzioni supportate più vicine alle proporzioni del fotogramma di input. | COMBO | Sì | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Durata del video di output in secondi (4-15). Il valore predefinito è 7. | INT | Sì | 4 a 15 |
| `generate_audio` | Abilita la generazione dell'audio per il video di output. Il valore predefinito è True. | BOOLEAN | Sì | False<br>True |

### Input di Seedance 2.0 Fast e Seedance 2.0 Mini

Condivisi da `Seedance 2.0 Fast` e `Seedance 2.0 Mini`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `prompt` | Prompt testuale per la generazione del video. | STRING | Sì | - |
| `resolution` | Risoluzione del video di output. | COMBO | Sì | `"480p"`<br>`"720p"` |
| `ratio` | Proporzioni del video di output. Il valore predefinito è `adaptive`, che utilizza le proporzioni supportate più vicine alle proporzioni del fotogramma di input. | COMBO | Sì | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Durata del video di output in secondi (4-15). Il valore predefinito è 7. | INT | Sì | 4 a 15 |
| `generate_audio` | Abilita la generazione dell'audio per il video di output. Il valore predefinito è True. | BOOLEAN | Sì | False<br>True |

**Vincoli sui parametri**

- Devi fornire il primo fotogramma come immagine `first_frame` oppure come `first_frame_asset_id`. Fornire entrambi genera un errore; anche non fornirne nessuno genera un errore.
- Gli input `last_frame` e `last_frame_asset_id` sono opzionali, ma non puoi fornirli entrambi per lo stesso fotogramma.
- Gli asset ID devono fare riferimento ad asset immagine Seedance esistenti e attivi.
- L'input `prompt` è obbligatorio e non può essere vuoto.
- Ogni esecuzione restituisce il proprio task ID come `draft_task_id`, ma solo l'ID di un'esecuzione `Seedance 2.5 Draft` può essere renderizzato dal nodo ByteDance Seedance 2.5 Draft to Final Video. Con qualsiasi altro modello l'output deve essere lasciato scollegato, altrimenti l'esecuzione non riesce.
- Con `Seedance 2.6`, `Seedance 2.6 Flash`, `Seedance 2.5` e `Seedance 2.5 Flash`, le proporzioni del video di output sono sempre adattive e seguono le proporzioni del primo fotogramma stesso, pertanto non viene mostrato alcun input `ratio`.
- Con i modelli della famiglia Seedance 2.0 e le immagini dei fotogrammi locali, le immagini vengono ritagliate al centro e ridimensionate alla risoluzione e alle proporzioni di output target prima della generazione. Quando `ratio` è `adaptive`, viene utilizzata la proporzione supportata più vicina all'immagine di input.
- Le immagini dei fotogrammi locali vengono validate per proporzioni e dimensioni supportate; le immagini troppo grandi vengono ridimensionate verso il basso.

## Output

| Nome dell'output | Descrizione | Tipo di dati |
|------------------|-------------|--------------|
| `output` | Il video generato. | VIDEO |
| `draft_task_id` | Task ID restituito dall'esecuzione. Solo un'esecuzione `Seedance 2.5 Draft` produce una bozza che il nodo ByteDance Seedance 2.5 Draft to Final Video può renderizzare; con qualsiasi altro modello l'output deve essere lasciato scollegato, altrimenti l'esecuzione non riesce. | STRING |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDance2FirstLastFrameNode/it.md)

---
**Source fingerprint (SHA-256):** `90cf628c73db983cab8930e6a57cb0055a16664d9eb64d7655f6484c8fdd51b9`
