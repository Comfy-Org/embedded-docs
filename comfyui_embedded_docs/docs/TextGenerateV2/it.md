# Genera testo

Il nodo Generate Text utilizza un modello CLIP per produrre testo a partire da un prompt. A differenza del precedente nodo a singolo allegato, accetta stack espandibili di immagini, video e file audio come contesto aggiuntivo, così puoi fornire un intero set di riferimento in un unico nodo. Puoi controllare la lunghezza dell'output, se viene usato il campionamento e se si applicano il template di chat e la modalità di ragionamento propri del modello. Uno stato del modello connesso trasporta una conversazione tra più turni.

## Input

| Parametro | Descrizione | Tipo di dato | Richiesto | Intervallo |
| --- | --- | --- | --- | --- |
| `clip` | Il modello CLIP utilizzato per tokenizzare il prompt e generare il testo. | CLIP | Sì | - |
| `prompt` | Il prompt che guida la generazione. Supporta più righe e prompt dinamici (predefinito: stringa vuota). | STRING | Sì | - |
| `immagini` | Gruppo espandibile di fino a 50 immagini, da `image1` a `image50`, utilizzato come contesto visivo per il modello. | AUTOGROW | No | 0 a 50 immagini |
| `video` | Gruppo espandibile di fino a 100 input video, da `video1` a `video100`. Ogni video è un batch di frame considerato a 24 FPS e sottocampionato internamente alla frequenza dei fotogrammi del modello. | AUTOGROW | No | 0 a 100 video |
| `audio` | Gruppo espandibile di fino a 100 input audio, da `audio1` a `audio100`, utilizzato come contesto audio per il modello. | AUTOGROW | No | 0 a 100 file audio |
| `max_length` | Numero massimo di token da generare (predefinito: 512). | INT | Sì | 1 a 32768 |
| `sampling_mode` | `on` campiona l'output e mostra i parametri di campionamento riportati di seguito. `off` genera in modo greedy senza campionamento casuale. | DYNAMIC_COMBO | Sì | `"on"`<br>`"off"` |
| `ragionamento` | Opera in modalità di ragionamento se il modello la supporta (predefinito: False). | BOOLEAN | No | True o False |
| `use_default_template` | Utilizza il system prompt o il template di chat integrato, se il modello ne dispone (predefinito: True). Parametro avanzato. | BOOLEAN | No | True o False |
| `mtp` | Decodifica speculativa. `"auto"` utilizza MTP nativo adattivo quando disponibile o, in mancanza, il drafter DFlash integrato quando presente, e adatta la profondità e l'ampiezza della bozza alle corrispondenze di token e al costo di esecuzione osservati; `"2"` a `"5"` fissano una profondità di bozza costante, mentre le modalità `tree` fissano sia l'ampiezza sia la profondità. `"dflash8"` e `"dflash16"` fissano l'ampiezza di verifica DFlash integrata, e `"dflash auto"` si adatta tra queste due. `"off"` utilizza la generazione ordinaria. Le modalità MTP native non hanno effetto sui checkpoint senza pesi MTP. `"dflash8"`, `"dflash16"` e `"dflash auto"` richiedono un checkpoint con un drafter DFlash e generano un errore senza (un drafter DFlash funziona anche senza una testa MTP nativa), e `"dflash16"` richiede anche un backend con supporto alla verifica a 16 righe. L'output campionato differisce dalla generazione ordinaria per lo stesso seed (predefinito: `"auto"`). | COMBO | No | `"auto"`<br>`"off"`<br>`"dflash8"`<br>`"dflash16"`<br>`"dflash auto"`<br>`"2"`<br>`"3"`<br>`"4"`<br>`"5"`<br>`"tree2s1"`<br>`"tree2s2"`<br>`"tree3s1"`<br>`"tree4s1m8"` |
| `system_prompt` | Sostituisce il system prompt nel template di chat del modello. Viene ignorato quando non si utilizza il template predefinito. Collega un input STRING invece di digitare nel nodo (predefinito: vuoto). | STRING | No | - |
| `model_state` | Continua la conversazione mantenuta da questo stato del modello e la estende con questo turno. Il prompt deve essere un singolo turno di testo. | MODEL_STATE | No | - |

### Parametri di campionamento (quando `sampling_mode` è `"on"`)

| Parametro | Descrizione | Tipo di dato | Richiesto | Intervallo |
| --- | --- | --- | --- | --- |
| `temperature` | Controlla la casualità dell'output. Valori più bassi rendono l'output più prevedibile, valori più alti lo rendono più creativo (predefinito: 0.7). | FLOAT | Sì | 0.01 a 2.0 |
| `top_k` | Limita il pool di campionamento ai K token successivi più probabili. Un valore di 0 disabilita il filtro (predefinito: 64). | INT | Sì | 0 a 1000 |
| `top_p` | Campionamento nucleo: mantiene il più piccolo insieme di token più probabili la cui probabilità cumulativa raggiunge questo valore (predefinito: 0.95). | FLOAT | Sì | 0.0 a 1.0 |
| `min_p` | Probabilità minima che un token deve raggiungere per rimanere nel pool (predefinito: 0.05). | FLOAT | Sì | 0.0 a 1.0 |
| `repetition_penalty` | Penalizza i token già generati per ridurre le ripetizioni. Un valore di 1.0 non applica alcuna penalità (predefinito: 1.05). | FLOAT | Sì | 0.0 a 5.0 |
| `presence_penalty` | Penalizza i nuovi token in base al fatto che siano già comparsi nel testo finora, incoraggiando il modello a passare a nuovi argomenti (predefinito: 0.0). | FLOAT | Sì | 0.0 a 5.0 |
| `seed` | Numero utilizzato per inizializzare il generatore di numeri casuali per risultati riproducibili (predefinito: 0). | INT | Sì | 0 a 18446744073709551615 |

**Nota:** Collega un `model_state` restituito da un turno precedente, o da Save Model State, per continuare una conversazione: il turno viene aggiunto a quello stato e viene restituita una copia, quindi lo stesso stato può essere riutilizzato. Quando lo stato contiene già una conversazione, `system_prompt` non viene inviato di nuovo.

**Nota:** I parametri di campionamento sopra esistono solo quando `sampling_mode` è `"on"`. Con `"off"` il nodo genera testo senza campionamento casuale e i parametri sono nascosti.

**Nota:** Quando l'output del modello apre un blocco di ragionamento con `<think>`, il nodo lo separa: `generated_text` contiene la risposta e `thinking` contiene il ragionamento con il tag di apertura rimosso. Altrimenti `generated_text` contiene tutto ciò che il modello ha prodotto e `thinking` è vuoto. Il ragionamento troncato da `max_length` rimane in `generated_text`.

## Output

| Nome output | Descrizione | Tipo di dato |
| --- | --- | --- |
| `generated_text` | Il testo generato dal modello, con qualsiasi blocco di ragionamento separato nell'output `thinking`. | STRING |
| `thinking` | Il blocco di ragionamento prodotto dal modello, con il tag di apertura `<think>` rimosso. Vuoto quando il modello non ha prodotto alcun blocco di ragionamento. | STRING |
| `model_state` | Una copia dello stato di input estesa con questo turno; l'input viene lasciato invariato. | MODEL_STATE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextGenerateV2/it.md)

---
**Source fingerprint (SHA-256):** `714f5044d4b47be6a57950d6d8672ae60f918a920f63b4c30b1d038d2f8916c3`
