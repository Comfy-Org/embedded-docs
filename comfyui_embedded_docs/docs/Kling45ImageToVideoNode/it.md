# Kling 4.5 Image to Video

Genera un video con audio che inizia su un primo frame, termina su un ultimo frame o entrambi, della durata da 3 a 45 secondi, utilizzando il modello Kling 4.5. Il video assume il rapporto d'aspetto del primo frame, oppure dell'ultimo frame quando è l'unico collegato. A 480p il risultato è una bozza: collegare l'output `draft_id` del nodo a Kling 4.5 Draft to Final per renderizzare lo stesso video a 1080p.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `model` | Selettore del modello. `"kling-4.5-preview"` genera bozze 480p o versioni finali 1080p, della durata da 3 a 45 secondi. Selezionando un modello vengono mostrati i relativi input di seguito. | DYNAMIC_COMBO | Sì | `"kling-4.5-preview"` |

### Input di kling-4.5-preview

Questi input vengono visualizzati quando `model` è impostato su `"kling-4.5-preview"`. Almeno uno degli input dei frame deve essere collegato.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `first_frame` | Frame facoltativo su cui inizia il video. | IMAGE | No | - |
| `last_frame` | Frame facoltativo su cui termina il video. | IMAGE | No | - |
| `prompt` | Descrizione facoltativa del movimento. Obbligatoria quando è collegato solo `last_frame`. Fare riferimento ai frame collegati in ordine come `@Image1` e `@Image2`; un `last_frame` collegato da solo è `@Image1`. Predefinito: stringa vuota. | STRING | Sì | Testo multiriga |
| `resolution` | Risoluzione del video di output. Un risultato 480p è una bozza: Kling 4.5 Draft to Final lo trasforma nello stesso video a 1080p. Predefinito: `"480p"`. | COMBO | Sì | `"480p"`<br>`"1080p"` |
| `duration` | Durata del video generato in secondi. Predefinito: 5. | INT | Sì | 3 a 45 |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. Predefinito: 42. | INT | Sì | 0 a 2147483647 |

**Vincoli e comportamento:**

* Collegare `first_frame`, `last_frame` o entrambi; è richiesto almeno un frame.
* Quando è collegato solo `last_frame`, è necessario fornire un prompt.
* Ogni frame deve essere di almeno 300x300 pixel con un rapporto d'aspetto compreso tra 2:5 e 5:2.
* Un prompt che menziona `@ImageN` genera un errore quando sono collegati meno di N frame.
* Solo i risultati 480p sono bozze. Quando `resolution` è impostato su `"1080p"`, scollegare l'output `draft_id`; un `draft_id` collegato genera un errore.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `video` | Il video generato, scaricato dal provider una volta completata l'attività. | VIDEO |
| `draft_id` | ID Kling di un risultato 480p. Collegarlo a Kling 4.5 Draft to Final per generare la versione finale 1080p. | STRING |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45ImageToVideoNode/it.md)

---
**Source fingerprint (SHA-256):** `dfa325f64d7385864852f2d9d415befb884c3cd70d5bc069ce089ce4bdd43f58`
