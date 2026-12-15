# ACE Music Flash Generate Music

Trasforma una descrizione e un testo in condizionamento audio per il modello ACE Music v1 Flash, generando token musicali dal testo e indicando quanti secondi di audio coprono tali token. Il condizionamento e la durata restituita alimentano il percorso di campionamento: collega `seconds` a Empty ACE Music Flash Latent Audio in modo che il latente vuoto corrisponda alla musica generata.

## Input

La selezione di `plan_mode` determina se il piano di arrangiamento viene scritto dal modello in questa sede oppure ricavato dal testo fornito.

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `plan_mode` | Come viene prodotto il piano YAML: `generate` chiede al modello linguistico di scrivere un piano, `use supplied plan` usa invece il piano scritto o collegato dall'utente. | DYNAMIC_COMBO | No | `"generate"`<br>`"use supplied plan"` |
| `clip` | Il modello CLIP di ACE Music Flash che tokenizza la descrizione, il testo e lo spartito, e codifica i token musicali generati. | CLIP | Sì | N/A |
| `caption` | Descrizione della musica da generare, ad esempio genere, atmosfera, strumenti e tempo. Supporta input multiriga e prompt dinamici. | STRING | Sì | Qualsiasi testo |
| `lyrics` | Il testo da cantare. Supporta input multiriga e prompt dinamici. | STRING | Sì | Qualsiasi testo |
| `duration` | Durata massima in secondi. Il brano può terminare prima (predefinito: 30). | FLOAT | Sì | 0.08 a 600 (passo 0.04) |
| `seed` | Il seme casuale che controlla la generazione (predefinito: 0). | INT | Sì | 0 a 18446744073709551615 |
| `use_abc` | Genera uno spartito qui se l'input ABC è vuoto (predefinito: False). Impostazione avanzata. | BOOLEAN | Sì | True<br>False |
| `abc` | Collega lo spartito da Generate ABC, incolla uno spartito oppure lascialo vuoto. Con `use_abc` abilitato, un input vuoto fa sì che il nodo generi uno spartito qui; con `use_abc` disabilitato, un input vuoto produce musica senza spartito (predefinito: vuoto). | STRING | No | Testo multiriga |
| `music_temperature` | Temperatura di campionamento per la fase musicale. Valori più bassi producono musica più prevedibile (predefinito: 1.0). Impostazione avanzata facoltativa. | FLOAT | No | 0.05 a 2.0 (passo 0.05) |
| `music_top_k` | Numero di token con probabilità più alta mantenuti dalla fase musicale (predefinito: 100). Impostazione avanzata facoltativa. | INT | No | 1 a 1000 |
| `music_top_p` | Probabilità di campionamento nucleus per la fase musicale (predefinito: 0.95). Impostazione avanzata facoltativa. | FLOAT | No | 0.01 a 1.0 (passo 0.01) |
| `music_repetition_penalty` | Penalità di ripetizione applicata dalla fase musicale (predefinito: 1.2). Impostazione avanzata facoltativa. | FLOAT | No | 1.0 a 2.0 (passo 0.005) |
| `music_penalty_window` | Numero di token recenti controllati per la ripetizione nella fase musicale (predefinito: 50). Zero disabilita la penalità. Impostazione avanzata facoltativa. | INT | No | 0 a 100 |
| `abc_temperature` | Temperatura di campionamento per la fase dello spartito, usata quando uno spartito viene generato qui (predefinito: 0.7). Impostazione avanzata facoltativa. | FLOAT | No | 0.05 a 2.0 (passo 0.05) |
| `abc_top_k` | Numero di token con probabilità più alta mantenuti dalla fase dello spartito (predefinito: 30). Impostazione avanzata facoltativa. | INT | No | 1 a 1000 |
| `abc_top_p` | Probabilità di campionamento nucleus per la fase dello spartito (predefinito: 0.9). Impostazione avanzata facoltativa. | FLOAT | No | 0.01 a 1.0 (passo 0.01) |
| `abc_repetition_penalty` | Penalità di ripetizione applicata dalla fase dello spartito (predefinito: 1.005). Impostazione avanzata facoltativa. | FLOAT | No | 1.0 a 2.0 (passo 0.005) |
| `abc_penalty_window` | Numero di token recenti controllati per la ripetizione nella fase dello spartito (predefinito: 100). Zero disabilita la penalità. Impostazione avanzata facoltativa. | INT | No | 0 a 100 |
| `loop_depth` | Numero di passaggi attraverso i livelli condivisi del modello linguistico per ogni token generato (predefinito: 2). Impostazione avanzata facoltativa. | INT | No | 1 a 20 |

### Input per la generazione del piano

Questi input compaiono quando `plan_mode` è impostato su `generate`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `plan_temperature` | Temperatura di campionamento per la fase del piano (predefinito: 1.0). | FLOAT | No | 0.05 a 2.0 (passo 0.05) |
| `plan_top_k` | Numero di token con probabilità più alta mantenuti dalla fase del piano (predefinito: 30). | INT | No | 1 a 1000 |
| `plan_top_p` | Probabilità di campionamento nucleus per la fase del piano (predefinito: 0.9). | FLOAT | No | 0.01 a 1.0 (passo 0.01) |
| `plan_repetition_penalty` | Penalità di ripetizione applicata dalla fase del piano (predefinito: 1.0). | FLOAT | No | 1.0 a 2.0 (passo 0.005) |
| `plan_penalty_window` | Numero di token recenti controllati per la ripetizione nella fase del piano (predefinito: 0). Zero disabilita la penalità. | INT | No | 0 a 100 |

### Input per l'uso del piano fornito

Questi input compaiono quando `plan_mode` è impostato su `use supplied plan`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `plan` | Il piano YAML da usare. Scrivilo come YAML in stile blocco senza marcatore di fine documento (`...`), perché una mappatura di flusso su una sola riga o un `...` finale non funziona una volta aggiunta la riga `duration:`, oppure collega l'output `plan` di ACE Music Flash Generate ABC. Lascialo vuoto e il modello scriverà invece un piano. L'input `duration` sostituisce qualsiasi riga `duration:` nel piano, indipendentemente dal fatto che il piano sia fornito o generato (predefinito: vuoto). | STRING | No | Testo multiriga |

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|-----------|
| `CONDITIONING` | Il condizionamento audio che contiene i token musicali generati per il modello. | CONDITIONING |
| `seconds` | Durata della musica generata in secondi, calcolata dal numero di codici audio generati. | FLOAT |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextEncodeAceMusicFlash/it.md)

---
**Source fingerprint (SHA-256):** `b72934d8d9dd08caa3164eaf55f7fa5ada32a63153797709b2530b9683d62b47`
