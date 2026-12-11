# ACE Music Flash Generate Music

Trasforma una descrizione e un testo in condizionamento audio per il modello ACE Music v1 Flash, generando token musicali dal testo e indicando quanti secondi di audio coprono tali token. Il condizionamento e la lunghezza restituita alimentano il percorso di campionamento: collegare `seconds` a Empty ACE Music Flash Latent Audio in modo che il latente vuoto corrisponda alla musica generata.

## Input

La selezione di `plan_mode` determina se il piano di arrangiamento viene scritto dal modello in questa sede oppure preso dal testo fornito.

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `plan_mode` | Modalità di produzione del piano YAML: `generate` chiede al modello linguistico di scrivere un piano, `use supplied plan` usa invece il piano scritto o collegato dall'utente. | DYNAMIC_COMBO | No | `"generate"`<br>`"use supplied plan"` |
| `clip` | Il modello CLIP ACE Music Flash che tokenizza la descrizione, il testo e la partitura e codifica i token musicali generati. | CLIP | Sì | N/A |
| `caption` | Descrizione della musica da generare, ad esempio genere, atmosfera, strumenti e tempo. Supporta input multiriga e prompt dinamici. | STRING | Sì | Qualsiasi testo |
| `lyrics` | Il testo da cantare. Supporta input multiriga e prompt dinamici. | STRING | Sì | Qualsiasi testo |
| `duration` | Durata massima in secondi. Il brano può terminare prima (predefinito: 30). | FLOAT | Sì | 0.08 a 600 (passo 0.04) |
| `seed` | Il seed casuale che controlla la generazione (predefinito: 0). | INT | Sì | 0 a 18446744073709551615 |
| `use_abc` | Genera qui una partitura se l'input ABC è vuoto (predefinito: False). Impostazione avanzata. | BOOLEAN | Sì | True<br>False |
| `abc` | Collegare la partitura da Generate ABC, incollare una partitura o lasciare vuoto. Con `use_abc` abilitato, se la partitura è vuota viene generata qui; con `use_abc` disabilitato, una partitura vuota produce musica senza partitura (predefinito: vuoto). | STRING | No | Testo multiriga |
| `music_temperature` | Temperatura di campionamento per la fase musicale. Valori più bassi producono musica più prevedibile (predefinito: 1.0). Impostazione avanzata opzionale. | FLOAT | No | 0.05 a 2.0 (passo 0.05) |
| `music_top_k` | Numero di token con probabilità più alta mantenuti dalla fase musicale (predefinito: 100). Impostazione avanzata opzionale. | INT | No | 1 a 1000 |
| `music_top_p` | Probabilità di campionamento nucleus per la fase musicale (predefinito: 0.95). Impostazione avanzata opzionale. | FLOAT | No | 0.01 a 1.0 (passo 0.01) |
| `music_repetition_penalty` | Penalità di ripetizione applicata dalla fase musicale (predefinito: 1.2). Impostazione avanzata opzionale. | FLOAT | No | 1.0 a 2.0 (passo 0.005) |
| `music_penalty_window` | Numero di token recenti controllati per ripetizioni nella fase musicale (predefinito: 50). Zero disabilita la penalità. Impostazione avanzata opzionale. | INT | No | 0 a 100 |
| `abc_temperature` | Temperatura di campionamento per la fase della partitura, usata quando una partitura viene generata qui (predefinito: 0.7). Impostazione avanzata opzionale. | FLOAT | No | 0.05 a 2.0 (passo 0.05) |
| `abc_top_k` | Numero di token con probabilità più alta mantenuti dalla fase della partitura (predefinito: 30). Impostazione avanzata opzionale. | INT | No | 1 a 1000 |
| `abc_top_p` | Probabilità di campionamento nucleus per la fase della partitura (predefinito: 0.9). Impostazione avanzata opzionale. | FLOAT | No | 0.01 a 1.0 (passo 0.01) |
| `abc_repetition_penalty` | Penalità di ripetizione applicata dalla fase della partitura (predefinito: 1.005). Impostazione avanzata opzionale. | FLOAT | No | 1.0 a 2.0 (passo 0.005) |
| `abc_penalty_window` | Numero di token recenti controllati per ripetizioni nella fase della partitura (predefinito: 100). Zero disabilita la penalità. Impostazione avanzata opzionale. | INT | No | 0 a 100 |
| `loop_depth` | Numero di passaggi attraverso i livelli condivisi del modello linguistico per ogni token generato (predefinito: 2). Impostazione avanzata opzionale. | INT | No | 1 a 20 |

### Input di generazione del piano

Questi input compaiono quando `plan_mode` è impostato su `generate`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `plan_temperature` | Temperatura di campionamento per la fase del piano (predefinito: 1.0). | FLOAT | No | 0.05 a 2.0 (passo 0.05) |
| `plan_top_k` | Numero di token con probabilità più alta mantenuti dalla fase del piano (predefinito: 30). | INT | No | 1 a 1000 |
| `plan_top_p` | Probabilità di campionamento nucleus per la fase del piano (predefinito: 0.9). | FLOAT | No | 0.01 a 1.0 (passo 0.01) |
| `plan_repetition_penalty` | Penalità di ripetizione applicata dalla fase del piano (predefinito: 1.0). | FLOAT | No | 1.0 a 2.0 (passo 0.005) |
| `plan_penalty_window` | Numero di token recenti controllati per ripetizioni nella fase del piano (predefinito: 0). Zero disabilita la penalità. | INT | No | 0 a 100 |

### Input per il piano fornito

Questi input compaiono quando `plan_mode` è impostato su `use supplied plan`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `plan` | Il piano YAML da usare. Scriverne uno oppure collegare l'output `plan` di ACE Music Flash Generate ABC. Se lo si lascia vuoto, il modello scrive invece un piano e l'input `duration` sostituisce qualsiasi riga `duration:` scritta nel piano (predefinito: vuoto). | STRING | No | Testo multiriga |

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `CONDITIONING` | Il condizionamento audio che contiene i token musicali generati per il modello. | CONDITIONING |
| `seconds` | Durata della musica generata in secondi, calcolata dal numero di codici audio generati. | FLOAT |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextEncodeAceMusicFlash/it.md)

---
**Source fingerprint (SHA-256):** `b72934d8d9dd08caa3164eaf55f7fa5ada32a63153797709b2530b9683d62b47`
