# ByteDance Seedance 2.6 Da riferimenti a video

ByteDance Seedance 2.5 Reference to Video genera, modifica o estende video utilizzando i modelli ByteDance Seedance (Seedance 2.6, 2.5, 2.5 Draft, 2.0, 2.0 Fast e 2.0 Mini) guidati da un prompt testuale e da immagini, video, audio o risorse di libreria precedentemente caricate, facoltativi. Carica i riferimenti, invia un'attività di generazione, attende il completamento e restituisce il file video finale. Selezionando `Seedance 2.5 Draft` viene invece renderizzata un'anteprima veloce a 480p; collegare il risultante `draft_task_id` al nodo ByteDance Seedance 2.5 Draft to Final Video per renderizzare il final a 1080p o 4k.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Range |
|-----------|-------------|--------------|--------------|-------|
| `modello` | Selettore di modello. Seedance 2.6 per il modello più recente, video da 720p a 4k fino a 30 secondi; Seedance 2.6 Flash per video a costi inferiori da 480p a 1080p fino a 30 secondi; Seedance 2.5 per video da 480p a 4k fino a 30 secondi; Seedance 2.5 Draft per un'anteprima veloce a 480p il cui output `draft_task_id` renderizza il final a 1080p o 4k nel nodo ByteDance Seedance 2.5 Draft to Final Video; Seedance 2.5 Flash per video a 480p e 720p fino a 30 secondi; Seedance 2.0 per la massima qualità e 4k; Fast per l'ottimizzazione della velocità; Mini per la generazione più veloce e a costo più basso. La selezione di un modello modifica i widget di input mostrati di seguito. | DYNAMIC_COMBO | Sì | "Seedance 2.6"<br>"Seedance 2.6 Flash"<br>"Seedance 2.5"<br>"Seedance 2.5 Draft"<br>"Seedance 2.5 Flash"<br>"Seedance 2.0"<br>"Seedance 2.0 Fast"<br>"Seedance 2.0 Mini" |
| `seme` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. Predefinito: 0. | INT | Sì | 0 a 2147483647 |
| `filigrana` | Se aggiungere una filigrana al video. Predefinito: False. Impostazione avanzata. | BOOLEAN | Sì | true<br>false |

### Input di Seedance 2.6

Questi input compaiono quando `model` è impostato su "Seedance 2.6".

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Range |
|-----------|-------------|--------------|--------------|-------|
| `prompt` | Prompt testuale per la generazione del video. Inserire le battute tra virgolette doppie per guidare il dialogo generato. Predefinito: stringa vuota. | STRING | Sì | Testo multiriga |
| `resolution` | Risoluzione del video di output. Predefinito: 720p. Utilizzare il valore esatto in minuscolo `"4k"` per renderizzare a 4k. | COMBO | Sì | "720p"<br>"1080p"<br>"4k" |
| `ratio` | Proporzioni del video di output. Predefinito: 16:9. | COMBO | Sì | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | Durata del video di output in secondi (4-30). Predefinito: 5. | INT | Sì | 4 a 30 |
| `generate_audio` | Abilita la generazione audio per il video di output. Predefinito: True. | BOOLEAN | Sì | true<br>false |
| `task_type` | Cosa fare con i media di riferimento. Ogni valore eccetto auto viene convalidato al momento dell'invio dell'attività, quindi impostazioni non corrispondenti falliscono prima dell'inizio della generazione.<br>auto: il modello deduce l'attività dal prompt e dagli input, e le impostazioni in conflitto con la sua lettura falliscono solo dopo l'inizio della generazione.<br>reference: genera un nuovo video guidato dalle immagini, dai video e dall'audio di riferimento.<br>edit: modifica un video di riferimento collegato (aggiungi, rimuovi, sostituisci); l'output mantiene la lunghezza e le proporzioni del clip di origine, e i widget `duration` e `ratio` vengono ignorati.<br>extend: continua un video di riferimento collegato in avanti o indietro; il prompt deve dire "extend forward", "extend backward" o "continue", le proporzioni seguono il clip di origine, e l'output contiene solo il segmento appena generato della durata impostata, non il clip di origine. Predefinito: auto. | COMBO | Sì | "auto"<br>"reference"<br>"edit"<br>"extend" |
| `output_format` | Formato contenitore del video di output. Predefinito: mp4. | COMBO | Sì | "mp4" |

### Input di Seedance 2.6 Flash

Questi input compaiono quando `model` è impostato su "Seedance 2.6 Flash".

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Range |
|-----------|-------------|--------------|--------------|-------|
| `prompt` | Prompt testuale per la generazione del video. Inserire le battute tra virgolette doppie per guidare il dialogo generato. Predefinito: stringa vuota. | STRING | Sì | Testo multiriga |
| `resolution` | Risoluzione del video di output. (predefinito: `"720p"`) | COMBO | Sì | "480p"<br>"720p"<br>"1080p" |
| `ratio` | Proporzioni del video di output. Predefinito: 16:9. | COMBO | Sì | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | Durata del video di output in secondi (4-30). Predefinito: 5. | INT | Sì | 4 a 30 |
| `generate_audio` | Abilita la generazione audio per il video di output. Predefinito: True. | BOOLEAN | Sì | true<br>false |
| `task_type` | Cosa fare con i media di riferimento. Ogni valore eccetto auto viene convalidato al momento dell'invio dell'attività, quindi impostazioni non corrispondenti falliscono prima dell'inizio della generazione.<br>auto: il modello deduce l'attività dal prompt e dagli input, e le impostazioni in conflitto con la sua lettura falliscono solo dopo l'inizio della generazione.<br>reference: genera un nuovo video guidato dalle immagini, dai video e dall'audio di riferimento.<br>edit: modifica un video di riferimento collegato (aggiungi, rimuovi, sostituisci); l'output mantiene la lunghezza e le proporzioni del clip di origine, e i widget `duration` e `ratio` vengono ignorati.<br>extend: continua un video di riferimento collegato in avanti o indietro; il prompt deve dire "extend forward", "extend backward" o "continue", le proporzioni seguono il clip di origine, e l'output contiene solo il segmento appena generato della durata impostata, non il clip di origine. Predefinito: auto. | COMBO | Sì | "auto"<br>"reference"<br>"edit"<br>"extend" |
| `output_format` | Formato contenitore del video di output. Predefinito: mp4. | COMBO | Sì | "mp4" |

### Input di Seedance 2.5

Questi input compaiono quando `model` è impostato su "Seedance 2.5".

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Range |
|-----------|-------------|--------------|--------------|-------|
| `prompt` | Prompt testuale per la generazione del video. Inserire le battute tra virgolette doppie per guidare il dialogo generato. Predefinito: stringa vuota. | STRING | Sì | Testo multiriga |
| `resolution` | Risoluzione del video di output. Predefinito: 720p. Utilizzare il valore esatto in minuscolo `"4k"` per renderizzare a 4k. Il modello Seedance 2.5 Draft renderizza solo a 480p; per ottenere il 4k, renderizzare il final della bozza con il nodo ByteDance Seedance 2.5 Draft to Final Video e impostare il `resolution` di quel nodo su `"4k"` (il suo predefinito è `"1080p"`). Se si riesegue la Draft, impostare prima il controllo del seed su fisso (oppure incollare nel nodo il `draft_task_id` della bozza revisionata); altrimenti la riesecuzione crea una nuova bozza e il final non corrisponderà a quella revisionata. | COMBO | Sì | "480p"<br>"720p"<br>"1080p"<br>"4k" |
| `ratio` | Proporzioni del video di output. Predefinito: 16:9. | COMBO | Sì | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | Durata del video di output in secondi (4-30). Predefinito: 5. | INT | Sì | 4 a 30 |
| `generate_audio` | Abilita la generazione audio per il video di output. Predefinito: True. | BOOLEAN | Sì | true<br>false |
| `task_type` | Cosa fare con i media di riferimento. Ogni valore eccetto auto viene convalidato al momento dell'invio dell'attività, quindi impostazioni non corrispondenti falliscono prima dell'inizio della generazione.<br>auto: il modello deduce l'attività dal prompt e dagli input, e le impostazioni in conflitto con la sua lettura falliscono solo dopo l'inizio della generazione.<br>reference: genera un nuovo video guidato dalle immagini, dai video e dall'audio di riferimento.<br>edit: modifica un video di riferimento collegato (aggiungi, rimuovi, sostituisci); l'output mantiene la lunghezza e le proporzioni del clip di origine, e i widget `duration` e `ratio` vengono ignorati.<br>extend: continua un video di riferimento collegato in avanti o indietro; il prompt deve dire "extend forward", "extend backward" o "continue", le proporzioni seguono il clip di origine, e l'output contiene solo il segmento appena generato della durata impostata, non il clip di origine. Predefinito: auto. | COMBO | Sì | "auto"<br>"reference"<br>"edit"<br>"extend" |
| `output_format` | Formato contenitore del video di output. Predefinito: mp4. | COMBO | Sì | "mp4" |

### Input di Seedance 2.5 Draft

Questi input compaiono quando `model` è impostato su "Seedance 2.5 Draft". L'insieme di parametri corrisponde a Seedance 2.5 sopra, tranne che `resolution` offre solo `"480p"` (predefinito `"480p"`).

### Input di Seedance 2.5 Flash

Questi input compaiono quando `model` è impostato su "Seedance 2.5 Flash".

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Range |
|-----------|-------------|--------------|--------------|-------|
| `prompt` | Prompt testuale per la generazione del video. Inserire le battute tra virgolette doppie per guidare il dialogo generato. Predefinito: stringa vuota. | STRING | Sì | Testo multiriga |
| `resolution` | Risoluzione del video di output. (predefinito: `"720p"`) | COMBO | Sì | "480p"<br>"720p" |
| `ratio` | Proporzioni del video di output. Predefinito: 16:9. | COMBO | Sì | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | Durata del video di output in secondi (4-30). Predefinito: 5. | INT | Sì | 4 a 30 |
| `generate_audio` | Abilita la generazione audio per il video di output. Predefinito: True. | BOOLEAN | Sì | true<br>false |
| `task_type` | Cosa fare con i media di riferimento. Ogni valore eccetto auto viene convalidato al momento dell'invio dell'attività, quindi impostazioni non corrispondenti falliscono prima dell'inizio della generazione.<br>auto: il modello deduce l'attività dal prompt e dagli input, e le impostazioni in conflitto con la sua lettura falliscono solo dopo l'inizio della generazione.<br>reference: genera un nuovo video guidato dalle immagini, dai video e dall'audio di riferimento.<br>edit: modifica un video di riferimento collegato (aggiungi, rimuovi, sostituisci); l'output mantiene la lunghezza e le proporzioni del clip di origine, e i widget `duration` e `ratio` vengono ignorati.<br>extend: continua un video di riferimento collegato in avanti o indietro; il prompt deve dire "extend forward", "extend backward" o "continue", le proporzioni seguono il clip di origine, e l'output contiene solo il segmento appena generato della durata impostata, non il clip di origine. Predefinito: auto. | COMBO | Sì | "auto"<br>"reference"<br>"edit"<br>"extend" |
| `output_format` | Formato contenitore del video di output. Predefinito: mp4. | COMBO | Sì | "mp4" |

### Input di Seedance 2.0

Questi input compaiono quando `model` è impostato su "Seedance 2.0".

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Range |
|-----------|-------------|--------------|--------------|-------|
| `prompt` | Prompt testuale per la generazione del video. Predefinito: stringa vuota. | STRING | Sì | Testo multiriga |
| `resolution` | Risoluzione del video di output. | COMBO | Sì | "480p"<br>"720p"<br>"1080p"<br>"4k" |
| `ratio` | Proporzioni del video di output. Predefinito: adaptive. | COMBO | Sì | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | Durata del video di output in secondi (4-15). Predefinito: 7. | INT | Sì | 4 a 15 |
| `generate_audio` | Abilita la generazione audio per il video di output. Predefinito: True. | BOOLEAN | Sì | true<br>false |

### Input di Seedance 2.0 Fast e Seedance 2.0 Mini

Questi input compaiono quando `model` è impostato su "Seedance 2.0 Fast" o "Seedance 2.0 Mini". Entrambi i modelli condividono lo stesso insieme di input.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Range |
|-----------|-------------|--------------|--------------|-------|
| `prompt` | Prompt testuale per la generazione del video. Predefinito: stringa vuota. | STRING | Sì | Testo multiriga |
| `resolution` | Risoluzione del video di output. | COMBO | Sì | "480p"<br>"720p" |
| `ratio` | Proporzioni del video di output. Predefinito: adaptive. | COMBO | Sì | "16:9"<br>"4:3"<br>"1:1"<br>"3:4"<br>"9:16"<br>"21:9"<br>"adaptive" |
| `duration` | Durata del video di output in secondi (4-15). Predefinito: 7. | INT | Sì | 4 a 15 |
| `generate_audio` | Abilita la generazione audio per il video di output. Predefinito: True. | BOOLEAN | Sì | true<br>false |

### Input di riferimento

Questi slot di riferimento espandibili sono disponibili per tutti i modelli. Il numero massimo di slot varia per modello: Seedance 2.6 e Seedance 2.5 supportano fino a 30 immagini, 10 video, 10 audio e 30 asset; Seedance 2.6 Flash e Seedance 2.5 Flash supportano fino a 10 immagini, 5 video, 5 audio e 10 asset; Seedance 2.0, 2.0 Fast e 2.0 Mini supportano fino a 9 immagini, 3 video, 3 audio e 9 asset. Seedance 2.5 Draft condivide i limiti di Seedance 2.5.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Range |
|-----------|-------------|--------------|--------------|-------|
| `reference_images` | Slot espandibile: collegare da 1..N immagini di riferimento che guidano l'output. Il limite di conteggio è per modello (vedere le sezioni del modello). Le immagini vengono convalidate per le proporzioni (0.4 a 2.5) e ridimensionate automaticamente a un lato massimo di 6000 pixel. | IMAGE | No | 1..9 slot (famiglia Seedance 2.0)<br>1..30 slot (Seedance 2.6 / 2.5 / 2.5 Draft)<br>1..10 slot (Seedance 2.6 Flash / 2.5 Flash) |
| `reference_videos` | Slot espandibile: collegare da 1..N video di riferimento. Il limite di conteggio è per modello (vedere le sezioni del modello). Ogni video deve essere lungo almeno 1.8 secondi e deve rispettare i limiti di pixel per il modello e la risoluzione selezionati. | VIDEO | No | 1..3 slot (famiglia Seedance 2.0)<br>1..10 slot (Seedance 2.6 / 2.5 / 2.5 Draft)<br>1..5 slot (Seedance 2.6 Flash / 2.5 Flash) |
| `reference_audios` | Slot espandibile: collegare da 1..N tracce audio di riferimento. Il limite di conteggio è per modello (vedere le sezioni del modello). Ogni audio deve essere lungo almeno 1.8 secondi. | AUDIO | No | 1..3 slot (famiglia Seedance 2.0)<br>1..10 slot (Seedance 2.6 / 2.5 / 2.5 Draft)<br>1..5 slot (Seedance 2.5 Flash) |
| `reference_assets` | Slot espandibile: collegare da 1..N stringhe di ID asset per media già caricati nella libreria virtuale Seedance. Ogni asset deve essere Active. È possibile fare riferimento a un asset nel prompt con token come `asset1` o `asset 1`; il nodo li sostituisce con l'etichetta posizionale dell'asset (ad esempio "Image 2" o "Video 1"). | STRING | No | 1..9 slot (famiglia Seedance 2.0)<br>1..30 slot (Seedance 2.6 / 2.5 / 2.5 Draft)<br>1..10 slot (Seedance 2.5 Flash) |
| `auto_downscale` | Ridimensiona automaticamente i video di riferimento che superano il budget di pixel del modello per la risoluzione selezionata. Le proporzioni vengono preservate; i video già entro i limiti non vengono toccati. Predefinito: True. | BOOLEAN | No | true<br>false |
| `auto_upscale` | Ingrandisce automaticamente i video di riferimento che sono al di sotto del conteggio minimo di pixel del modello per la risoluzione selezionata. Le proporzioni vengono preservate; i video che già soddisfano il minimo non vengono toccati. Nota: l'ingrandimento di una sorgente a bassa risoluzione non aggiunge dettagli reali e può produrre generazioni di qualità inferiore. Predefinito: False. Impostazione avanzata. | BOOLEAN | No | true<br>false |

**Nota:** Per eseguire il nodo è richiesta almeno un'immagine, un video o un asset di riferimento (Seedance 2.6, Seedance 2.6 Flash, Seedance 2.5 e Seedance 2.5 Flash accettano anche riferimenti solo audio). I video e gli audio di riferimento devono essere ciascuno lungo almeno 1.8 secondi, e la durata combinata di tutti i video di riferimento (e separatamente, di tutti gli audio di riferimento) non deve superare il totale massimo di secondi del modello selezionato. Le immagini di riferimento devono avere proporzioni comprese tra circa 2:5 e 5:2 (0.4 a 2.5), essere almeno 300x300 pixel e vengono ridimensionate automaticamente a un lato massimo di 6000 pixel. Le opzioni `task_type` "edit" e "extend" sono disponibili solo con Seedance 2.6, Seedance 2.6 Flash, Seedance 2.5 e Seedance 2.5 Flash ed entrambe richiedono almeno un video di riferimento; quando viene usato "edit", l'output mantiene la lunghezza e le proporzioni del clip di origine e i widget `duration` e `ratio` vengono ignorati, mentre quando viene usato "extend", l'output contiene solo il segmento appena generato alla durata impostata. Gli asset referenziati devono essere in stato Active, altrimenti l'attività fallisce. Ogni esecuzione restituisce il proprio ID attività come `draft_task_id`, ma solo l'ID di un'esecuzione `Seedance 2.5 Draft` può essere renderizzato dal nodo ByteDance Seedance 2.5 Draft to Final Video, quindi con qualsiasi altro modello l'output deve essere lasciato scollegato, altrimenti l'esecuzione fallisce.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `video` | Il video generato, scaricato dal provider al completamento dell'attività di generazione. Contiene audio quando la generazione audio è abilitata. | VIDEO |
| `draft_task_id` | ID attività restituito dall'esecuzione. Solo un'esecuzione `Seedance 2.5 Draft` produce una bozza che il nodo ByteDance Seedance 2.5 Draft to Final Video può renderizzare; con qualsiasi altro modello l'output deve essere lasciato scollegato, altrimenti l'esecuzione fallisce. | STRING |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDance2ReferenceNodeV2/it.md)

---
**Source fingerprint (SHA-256):** `f228467b570181aafe0451bbccc5fe7da9c0c9c87898e72c0f12b350bb2ab326`
