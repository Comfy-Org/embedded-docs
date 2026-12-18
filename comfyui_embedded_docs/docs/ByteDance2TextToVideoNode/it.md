# ByteDance Seedance 2.0 Testo in Video

Questo nodo genera un video a partire da un prompt testuale utilizzando i modelli Seedance 2.6, 2.5 o 2.0 di ByteDance. Invia il prompt al modello selezionato, attende il completamento dell'elaborazione del video e restituisce il file video risultante. Selezionando il modello `Seedance 2.5 Draft` si ottiene invece un'anteprima rapida a 480p; collega il `draft_task_id` risultante al nodo ByteDance Seedance 2.5 Draft to Final Video per eseguire il rendering del finale a 1080p o 4k.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `modello` | Il modello Seedance da utilizzare per la generazione video. Seedance 2.6 è il modello più recente e supporta video da 720p a 4k fino a 30 secondi e output mp4; Seedance 2.5 supporta video da 480p a 4k fino a 30 secondi e output mp4; Seedance 2.5 Draft genera un'anteprima rapida a 480p il cui output `draft_task_id` consente di generare il finale a 1080p o 4k nel nodo ByteDance Seedance 2.5 Draft to Final Video; Seedance 2.5 Flash è indicato per video a 480p e 720p fino a 30 secondi; Seedance 2.0 è pensato per la massima qualità e il 4k; Seedance 2.0 Fast è ottimizzato per la velocità; Seedance 2.0 Mini è per la generazione più rapida e a costo più basso. La selezione di un modello mostra input aggiuntivi per prompt, risoluzione, proporzioni, durata e generazione audio. | DYNAMIC_COMBO | Sì | `"Seedance 2.6"`<br>`"Seedance 2.5"`<br>`"Seedance 2.5 Draft"`<br>`"Seedance 2.5 Flash"`<br>`"Seedance 2.0"`<br>`"Seedance 2.0 Fast"`<br>`"Seedance 2.0 Mini"` |
| `seed` | Controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 0) | INT | No | 0 a 2147483647 |
| `filigrana` | Indica se aggiungere una filigrana al video. (predefinito: False) Questa è un'impostazione avanzata. | BOOLEAN | No | True / False |

### Input di Seedance 2.6

Questi input vengono visualizzati quando è selezionato `Seedance 2.6`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `prompt` | Prompt testuale per la generazione video. Inserisci le battute parlate tra virgolette doppie per guidare il dialogo generato. | STRING | Sì | — |
| `resolution` | Risoluzione del video di output. Usa il valore esatto in minuscolo `"4k"` per eseguire il rendering a 4k. (predefinito: `"720p"`) | COMBO | Sì | `"720p"`<br>`"1080p"`<br>`"4k"` |
| `ratio` | Proporzioni del video di output. (predefinito: `"16:9"`) | COMBO | Sì | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Durata del video di output in secondi. (predefinito: 5) | INT | Sì | 4 a 30 |
| `generate_audio` | Abilita la generazione audio per il video di output. (predefinito: True) | BOOLEAN | Sì | True / False |
| `output_format` | Formato contenitore del video di output. (predefinito: `"mp4"`) | COMBO | Sì | `"mp4"` |

### Input di Seedance 2.5

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `prompt` | Prompt testuale per la generazione video. Inserisci le battute parlate tra virgolette doppie per guidare il dialogo generato. | STRING | Sì | — |
| `resolution` | Risoluzione del video di output. Usa il valore esatto in minuscolo `"4k"` per eseguire il rendering a 4k. Il modello Seedance 2.5 Draft esegue il rendering solo a 480p; per ottenere il 4k, esegui il rendering del finale della bozza con il nodo ByteDance Seedance 2.5 Draft to Final Video e imposta il `resolution` di quel nodo su `"4k"` (il suo valore predefinito è `"1080p"`). Se riesegui la Draft, imposta prima il controllo del seed su fisso (oppure incolla il `draft_task_id` della bozza che hai revisionato in quel nodo); in caso contrario, la nuova esecuzione crea una nuova bozza e il finale non corrisponderà a quello che hai revisionato. (predefinito: `"720p"`) | COMBO | Sì | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"4k"` |
| `ratio` | Proporzioni del video di output. (predefinito: `"16:9"`) | COMBO | Sì | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Durata del video di output in secondi. (predefinito: 5) | INT | Sì | 4 a 30 |
| `generate_audio` | Abilita la generazione audio per il video di output. (predefinito: True) | BOOLEAN | Sì | True / False |
| `output_format` | Formato contenitore del video di output. (predefinito: `"mp4"`) | COMBO | Sì | `"mp4"` |

### Input di Seedance 2.5 Draft

Questi input vengono visualizzati quando è selezionato `Seedance 2.5 Draft`. L'insieme dei parametri corrisponde a quello di Seedance 2.5 sopra, tranne per il fatto che `resolution` offre solo `"480p"` (predefinito `"480p"`).

### Input di Seedance 2.5 Flash

Questi input vengono visualizzati quando è selezionato `Seedance 2.5 Flash`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `prompt` | Prompt testuale per la generazione video. Inserisci le battute parlate tra virgolette doppie per guidare il dialogo generato. | STRING | Sì | — |
| `resolution` | Risoluzione del video di output. (predefinito: `"720p"`) | COMBO | Sì | `"480p"`<br>`"720p"` |
| `ratio` | Proporzioni del video di output. (predefinito: `"16:9"`) | COMBO | Sì | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Durata del video di output in secondi. (predefinito: 5) | INT | Sì | 4 a 30 |
| `generate_audio` | Abilita la generazione audio per il video di output. (predefinito: True) | BOOLEAN | Sì | True / False |
| `output_format` | Formato contenitore del video di output. (predefinito: `"mp4"`) | COMBO | Sì | `"mp4"` |

### Input di Seedance 2.0

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `prompt` | Prompt testuale per la generazione video. | STRING | Sì | — |
| `resolution` | Risoluzione del video di output. | COMBO | Sì | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"4k"` |
| `ratio` | Proporzioni del video di output. (predefinito: `"16:9"`) | COMBO | Sì | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Durata del video di output in secondi. (predefinito: 7) | INT | Sì | 4 a 15 |
| `generate_audio` | Abilita la generazione audio per il video di output. (predefinito: True) | BOOLEAN | Sì | True / False |

### Input di Seedance 2.0 Fast e Seedance 2.0 Mini

Condivisi da Seedance 2.0 Fast e Seedance 2.0 Mini; entrambi i modelli espongono gli stessi parametri.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `prompt` | Prompt testuale per la generazione video. | STRING | Sì | — |
| `resolution` | Risoluzione del video di output. | COMBO | Sì | `"480p"`<br>`"720p"` |
| `ratio` | Proporzioni del video di output. (predefinito: `"16:9"`) | COMBO | Sì | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"21:9"`<br>`"adaptive"` |
| `duration` | Durata del video di output in secondi. (predefinito: 7) | INT | Sì | 4 a 15 |
| `generate_audio` | Abilita la generazione audio per il video di output. (predefinito: True) | BOOLEAN | Sì | True / False |

**Nota:** Il selettore `model` è dinamico; gli input mostrati nella sezione di ciascun modello vengono visualizzati quando quel modello è selezionato. Il prompt deve contenere almeno 1 carattere dopo la rimozione degli spazi. I limiti di risoluzione e durata dipendono dal modello selezionato: Seedance 2.5 supporta 480p/720p/1080p/4k e da 4 a 30 secondi, Seedance 2.0 supporta 480p/720p/1080p/4k e da 4 a 15 secondi, mentre Seedance 2.0 Fast e Seedance 2.0 Mini supportano solo 480p/720p e da 4 a 15 secondi; Seedance 2.5 Draft supporta solo 480p e da 4 a 30 secondi. Seedance 2.5 Flash supporta 480p/720p e da 4 a 30 secondi. Seedance 2.6 supporta 720p/1080p/4k e da 4 a 30 secondi. Ogni esecuzione restituisce il proprio task ID come `draft_task_id`, ma solo l'ID di un'esecuzione `Seedance 2.5 Draft` può essere sottoposto a rendering dal nodo ByteDance Seedance 2.5 Draft to Final Video, quindi con qualsiasi altro modello l'output deve essere lasciato scollegato, altrimenti l'esecuzione fallisce. Il valore `seed` controlla solo se il nodo viene rieseguito; non rende deterministici i risultati.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `video` | Il file video generato. | VIDEO |
| `draft_task_id` | Task ID restituito dall'esecuzione. Solo un'esecuzione `Seedance 2.5 Draft` produce una bozza che il nodo ByteDance Seedance 2.5 Draft to Final Video può sottoporre a rendering; con qualsiasi altro modello l'output deve essere lasciato scollegato, altrimenti l'esecuzione fallisce. | STRING |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDance2TextToVideoNode/it.md)

---
**Source fingerprint (SHA-256):** `9087d700dbff89899e6cbf1eb3905d9687ec415636da8d11b1f4a2051be7e44b`
