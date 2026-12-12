# ACE Music Flash Generate ABC

Crea una partitura di un brano in notazione ABC a partire da una descrizione e dal testo della canzone, insieme a un piano YAML che descrive l'arrangiamento. La partitura e il piano vengono restituiti come testo modificabile, così puoi leggerli, correggerli o riscriverli prima che qualsiasi contenuto venga renderizzato, ed entrambi possono essere collegati al nodo ACE Music Flash Generate Music. Il modello linguistico ACE Music v1 Flash li scrive entrambi, a meno che tu non fornisca un tuo piano; in tal caso viene generata solo la partitura.

## Input

La selezione di `plan_mode` determina se il piano viene scritto qui dal modello o preso dal testo fornito dall'utente.

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `plan_mode` | Come viene prodotto il piano YAML: `generate` chiede al modello linguistico di scrivere un piano, `use supplied plan` usa invece il piano che scrivi o colleghi. | DYNAMIC_COMBO | No | `"generate"`<br>`"use supplied plan"` |
| `clip` | Il modello CLIP ACE Music Flash che tokenizza la descrizione e il testo e decodifica la partitura e il piano generati. | CLIP | Sì | N/A |
| `caption` | Descrizione della musica da scrivere, ad esempio genere, atmosfera, strumenti e tempo. Supporta input multiriga e prompt dinamici. | STRING | Sì | Qualsiasi testo |
| `lyrics` | Il testo da mettere in musica. Supporta input multiriga e prompt dinamici. | STRING | Sì | Qualsiasi testo |
| `duration` | Durata in secondi scritta nel piano (predefinito: 30). Il brano renderizzato segue l'input `duration` di ACE Music Flash Generate Music, quindi può terminare prima di questo valore. | FLOAT | Sì | 0.08 a 600 (passo 0.04) |
| `seed` | Il seme casuale che controlla la generazione (predefinito: 0). | INT | Sì | 0 a 18446744073709551615 |
| `max_abc_tokens` | Numero massimo di token nella partitura ABC generata (predefinito: 8192). Impostazione avanzata. | INT | Sì | 1 a 8192 |
| `abc_temperature` | Temperatura di campionamento per la fase della partitura. Valori più bassi producono una partitura più prevedibile (predefinito: 0.7). Impostazione avanzata facoltativa. | FLOAT | No | 0.05 a 2.0 (passo 0.05) |
| `abc_top_k` | Numero di token con probabilità più alta mantenuti dalla fase della partitura (predefinito: 30). Impostazione avanzata facoltativa. | INT | No | 1 a 1000 |
| `abc_top_p` | Probabilità di campionamento nucleus per la fase della partitura (predefinito: 0.9). Impostazione avanzata facoltativa. | FLOAT | No | 0.01 a 1.0 (passo 0.01) |
| `abc_repetition_penalty` | Penalità per ripetizione applicata dalla fase della partitura (predefinito: 1.005). Impostazione avanzata facoltativa. | FLOAT | No | 1.0 a 2.0 (passo 0.005) |
| `abc_penalty_window` | Numero di token recenti controllati per la ripetizione nella fase della partitura (predefinito: 100). Zero disabilita la penalità. Impostazione avanzata facoltativa. | INT | No | 0 a 100 |
| `loop_depth` | Numero di passaggi attraverso gli strati condivisi del modello linguistico per ogni token generato (predefinito: 2). Impostazione avanzata facoltativa. | INT | No | 1 a 20 |

### Input di generazione del piano

Questi input compaiono quando `plan_mode` è impostato su `generate`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `plan_temperature` | Temperatura di campionamento per la fase del piano (predefinito: 1.0). | FLOAT | No | 0.05 a 2.0 (passo 0.05) |
| `plan_top_k` | Numero di token con probabilità più alta mantenuti dalla fase del piano (predefinito: 30). | INT | No | 1 a 1000 |
| `plan_top_p` | Probabilità di campionamento nucleus per la fase del piano (predefinito: 0.9). | FLOAT | No | 0.01 a 1.0 (passo 0.01) |
| `plan_repetition_penalty` | Penalità per ripetizione applicata dalla fase del piano (predefinito: 1.0). | FLOAT | No | 1.0 a 2.0 (passo 0.005) |
| `plan_penalty_window` | Numero di token recenti controllati per la ripetizione nella fase del piano (predefinito: 0). Zero disabilita la penalità. | INT | No | 0 a 100 |

### Input per il piano fornito

Questi input compaiono quando `plan_mode` è impostato su `use supplied plan`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `plan` | Il piano YAML da usare. Scrivilo come YAML in stile blocco senza marcatore di fine documento (`...`), perché una mappatura di flusso su una singola riga o un `...` finale fallisce una volta aggiunta la riga `duration:`, oppure collega l'output `plan` di un nodo ACE Music Flash Generate ABC separato, poiché collegare l'output di questo stesso nodo crea un ciclo di dipendenza. Lascialo vuoto e il modello scriverà invece un piano. L'input `duration` sostituisce qualsiasi riga `duration:` nel piano (predefinito: vuoto). | STRING | No | Testo multiriga |

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|-----------|
| `abc` | La partitura generata in notazione ABC. Modificala o collegala all'input `abc` di ACE Music Flash Generate Music. | STRING |
| `plan` | Il piano usato per il brano, con la sua riga `duration:` impostata sul valore dell'input `duration` di questo nodo. In modalità `generate`, o quando un piano fornito è vuoto, lo scrive il modello linguistico; altrimenti è il piano fornito dall'utente. | STRING |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/AceMusicFlashGenerateABC/it.md)

---
**Source fingerprint (SHA-256):** `e52c05757240d38b2947657c345bb151a6a2b29c421aca04d5150792c7ad64ea`
