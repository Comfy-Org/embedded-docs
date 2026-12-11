# ACE Music Flash Generate ABC

Crea una partitura del brano in notazione ABC e un piano YAML che descrive l'arrangiamento, entrambi scritti dal modello linguistico ACE Music v1 Flash a partire da una didascalia e da un testo del brano. I due output vengono restituiti come testo modificabile, così puoi leggerli, correggerli o riscriverli prima che qualsiasi cosa venga renderizzata, ed entrambi possono essere collegati al nodo ACE Music Flash Generate Music.

## Input

Selezionare un `plan_mode` determina se il piano viene scritto qui dal modello o preso dal testo fornito.

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `plan_mode` | Come viene prodotto il piano YAML: `generate` chiede al modello linguistico di scrivere un piano, `use supplied plan` usa invece il piano che scrivi o colleghi. | DYNAMIC_COMBO | No | `"generate"`<br>`"use supplied plan"` |
| `clip` | Il modello CLIP ACE Music Flash che tokenizza la didascalia e il testo del brano e decodifica la partitura e il piano generati. | CLIP | Sì | N/A |
| `caption` | Descrizione della musica da scrivere, ad esempio genere, atmosfera, strumenti e tempo. Supporta testo multiriga e prompt dinamici. | STRING | Sì | Qualsiasi testo |
| `lyrics` | Il testo del brano da musicare. Supporta testo multiriga e prompt dinamici. | STRING | Sì | Qualsiasi testo |
| `duration` | Durata del brano in secondi (predefinito: 30). | FLOAT | Sì | 0.08 a 600 (passo 0.04) |
| `seed` | Il seme casuale che controlla la generazione (predefinito: 0). | INT | Sì | 0 a 18446744073709551615 |
| `max_abc_tokens` | Numero massimo di token nella partitura ABC generata (predefinito: 8192). Impostazione avanzata. | INT | Sì | 1 a 8192 |
| `abc_temperature` | Temperatura di campionamento per la fase della partitura. Valori più bassi producono una partitura più prevedibile (predefinito: 0.7). Impostazione avanzata opzionale. | FLOAT | No | 0.05 a 2.0 (passo 0.05) |
| `abc_top_k` | Numero di token a probabilità più alta mantenuti dalla fase della partitura (predefinito: 30). Impostazione avanzata opzionale. | INT | No | 1 a 1000 |
| `abc_top_p` | Probabilità di campionamento nucleus per la fase della partitura (predefinito: 0.9). Impostazione avanzata opzionale. | FLOAT | No | 0.01 a 1.0 (passo 0.01) |
| `abc_repetition_penalty` | Penalità di ripetizione applicata dalla fase della partitura (predefinito: 1.005). Impostazione avanzata opzionale. | FLOAT | No | 1.0 a 2.0 (passo 0.005) |
| `abc_penalty_window` | Numero di token recenti controllati per la ripetizione nella fase della partitura (predefinito: 100). Zero disabilita la penalità. Impostazione avanzata opzionale. | INT | No | 0 a 100 |
| `loop_depth` | Numero di passaggi attraverso i layer condivisi del modello linguistico per ogni token generato (predefinito: 2). Impostazione avanzata opzionale. | INT | No | 1 a 20 |

### Input per la generazione del piano

Questi input compaiono quando `plan_mode` è impostato su `generate`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `plan_temperature` | Temperatura di campionamento per la fase del piano (predefinito: 1.0). | FLOAT | No | 0.05 a 2.0 (passo 0.05) |
| `plan_top_k` | Numero di token a probabilità più alta mantenuti dalla fase del piano (predefinito: 30). | INT | No | 1 a 1000 |
| `plan_top_p` | Probabilità di campionamento nucleus per la fase del piano (predefinito: 0.9). | FLOAT | No | 0.01 a 1.0 (passo 0.01) |
| `plan_repetition_penalty` | Penalità di ripetizione applicata dalla fase del piano (predefinito: 1.0). | FLOAT | No | 1.0 a 2.0 (passo 0.005) |
| `plan_penalty_window` | Numero di token recenti controllati per la ripetizione nella fase del piano (predefinito: 0). Zero disabilita la penalità. | INT | No | 0 a 100 |

### Input per l'uso del piano fornito

Questi input compaiono quando `plan_mode` è impostato su `use supplied plan`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `plan` | Il piano YAML da usare. Scrivi un piano, oppure collega l'output `plan` di un nodo ACE Music Flash Generate ABC separato, perché collegare l'output di questo stesso nodo crea un ciclo di dipendenza. Se lo lasci vuoto, il modello scrive invece un piano. L'input `duration` sostituisce qualsiasi riga `duration:` scritta nel piano (predefinito: vuoto). | STRING | No | Testo multiriga |

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|-----------|
| `abc` | La partitura generata in notazione ABC. Modificala oppure collegala all'input `abc` di ACE Music Flash Generate Music. | STRING |
| `plan` | Il piano usato per il brano. In modalità `generate` lo scrive il modello linguistico; in modalità `use supplied plan` è il piano che hai fornito, con la sua riga `duration:` impostata sulla `duration` di questo nodo. | STRING |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/AceMusicFlashGenerateABC/it.md)

---
**Source fingerprint (SHA-256):** `e52c05757240d38b2947657c345bb151a6a2b29c421aca04d5150792c7ad64ea`
