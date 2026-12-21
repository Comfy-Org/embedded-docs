# Attenzione sparsa del modello

Il nodo **Block Sparse Attention** modifica un modello in modo che i suoi livelli di attenzione si concentrino solo sulle parti più rilevanti dell'input anziché su tutto contemporaneamente, il che riduce il lavoro computazionale necessario per le sequenze lunghe. I risparmi aumentano con la lunghezza della sequenza, poiché le sequenze brevi sono solitamente più veloci con l'attenzione normale (densa).

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `model` | Il modello da modificare. | MODEL | Sì | N/A |
| `selection` | Metodo utilizzato per scegliere i blocchi chiave per l'attenzione completa a livello di token (visualizzato come `method`). <br>`spark-attn`: Spark-Attn (arXiv:2611.24256) non richiede addestramento; raggruppa nuovamente i token di ciascuna testa in modo che ogni blocco contenga chiavi simili, mantiene esattamente una percentuale fissa di blocchi chiave e riassume il resto per riga di query.<br>`sol-attn`: Sparsifying Online Attention utilizza una soglia adattiva senza addestramento per ciascuna testa di attenzione e blocco di query.<br>`sla`: Sparse-Linear Attention mantiene una percentuale fissa dei blocchi chiave con il punteggio più alto; utilizzare solo con pesi del modello addestrati per questo schema.<br>`vsa`: Video Sparse Attention (FastVideo) utilizza il tiling video 3D e un ramo di attenzione grossolana appreso; richiede pesi del modello addestrati con VSA, come FastH3. | DYNAMIC_COMBO | Sì | `"spark-attn"`<br>`"sol-attn"`<br>`"sla"`<br>`"vsa"` |
| `start_percent` | Punto percentuale in cui inizia l'attenzione sparsa. Prima di questo punto, l'attenzione rimane densa. Predefinito: 0.0. | FLOAT | No | min: 0.0, max: 1.0, passo: 0.01 |
| `end_percent` | Punto percentuale in cui termina l'attenzione sparsa. Dopo questo punto, l'attenzione torna densa. Predefinito: 1.0. | FLOAT | No | min: 0.0, max: 1.0, passo: 0.01 |
| `dense_blocks` | Blocchi Transformer che vengono sempre eseguiti in modalità densa, ad es. '0, 1, 47-49'. Predefinito: "" (vuoto). Input avanzato. | STRING | No | Predefinito: "" |
| `min_tokens` | Le sequenze più corte di questo valore rimangono dense. Predefinito: 12288. Input avanzato. | INT | No | min: 0, max: 1048576, passo: 512 |
| `extra_tokens` | Token aggiuntivi con il punteggio più alto a cui ogni blocco di query presta attenzione oltre ai blocchi selezionati. Più vicino alla modalità densa per avere più tempo di attenzione; 256 consigliato, 0 disabilita. Utilizzato da sol-attn e sla; ignorato da spark-attn e vsa. Predefinito: 256. Input avanzato. | INT | No | min: 0, max: 256, passo: 64 |
| `sink_conditioning` | Solo per MiniMax-H3. `exact_kv`: ogni query considera esattamente le righe impacchettate di testo/audio/riferimento (circa 3% di costo). `exact_kv_and_rows`: inoltre esegue in modalità densa le righe di query dell'audio target (mantiene intatto l'audio generato); con spark-attn ogni riga di condizionamento. `text_and_audio`: come `exact_kv_and_rows` solo per testo e audio, quindi le immagini/video di riferimento e i frame guida diventano sparsi insieme al video target (più veloce con riferimenti di grandi dimensioni). `off` disabilita questo comportamento. Predefinito: "exact_kv_and_rows". Input avanzato. | COMBO | No | `"exact_kv"`<br>`"exact_kv_and_rows"`<br>`"text_and_audio"`<br>`"off"` |
| `verbose` | Registra nei log se ciascuna forma di attenzione ha utilizzato l'attenzione sparsa o perché è rimasta densa. Predefinito: False. Input avanzato. | BOOLEAN | No | Predefinito: False |

### Input di spark-attn

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `keep_percent` | Percentuale di blocchi chiave che ogni blocco di query mantiene esattamente; ogni altro blocco raggiunge ciascuna riga di query come una chiave di riepilogo ponderata. Un valore più alto è più vicino alla modalità densa. Predefinito: 20.0. | FLOAT | No | min: 0.5, max: 95.0, passo: 0.5 |

### Input di sol-attn

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `tau` | Soglia in sigma della distribuzione dei punteggi. Un valore più alto rende l'attenzione più sparsa: 1.0 mantiene esatti circa il 16% dei blocchi chiave, 1.5 circa il 7%, 2.0 circa il 2.7%. Predefinito: 1.3. | FLOAT | No | min: 0.0, max: 4.0, passo: 0.05 |

### Input di sla

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `keep_percent` | Percentuale di blocchi chiave che ogni blocco di query mantiene esattamente (i sink e la diagonale si aggiungono sopra). La selezione è quella rispetto a cui vengono distillati i LoRA in stile SLA; senza un tale LoRA, un valore più alto è più vicino alla modalità densa. Predefinito: 10.0. | FLOAT | No | min: 0.5, max: 95.0, passo: 0.5 |

### Input di vsa

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `keep_percent` | Percentuale di tile video che ogni tile di query mantiene; i checkpoint addestrati con VSA, come FastH3-VSA, usano 10. Quando presenti, utilizza i livelli `to_gate_compress` del modello per il ramo grossolano. Predefinito: 10.0. | FLOAT | No | min: 0.5, max: 95.0, passo: 0.5 |

**Nota:** nell'interfaccia vengono mostrati solo i parametri appartenenti al metodo attualmente selezionato.

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|--------------|
| `model` | Il modello con l'attenzione block-sparse applicata. | MODEL |

## Vincoli e limitazioni

- Le sequenze più corte di `min_tokens`, i blocchi elencati in `dense_blocks`, i passaggi di campionamento al di fuori dell'intervallo da `start_percent` a `end_percent` e le esecuzioni con Ripetizione senza giunzioni attiva tornano al backend di attenzione densa del modello selezionato dal nodo Model Attention Backend.
- `extra_tokens` viene ignorato quando è selezionato il metodo `spark-attn` o `vsa`: spark-attn sostituisce quei token con il riepilogo per riga dei blocchi non selezionati, e i pesi VSA sono stati addestrati in base al loro schema sparso. Per VSA viene registrato un messaggio nei log.
- Il metodo `vsa` richiede un modello MiniMax-H3 o PAN2; qualsiasi altro modello genera un errore. Se al modello mancano i livelli `to_gate_compress`, la fase fine viene eseguita senza il ramo grossolano e viene registrato un avviso nei log.
- `dense_blocks` viene ignorato per i modelli che non riportano gli indici dei blocchi; ciò viene annotato nel log quando `verbose` è abilitato.
- `sink_conditioning` si applica solo ai modelli MiniMax-H3 che riportano un layout corrispondente alla lunghezza della sequenza corrente.

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/BlockSparseAttention/it.md)

---
**Source fingerprint (SHA-256):** `d105853ea084935d0086a0976b7c49b19d9b92243fcb24e39c9a89cb187f1bcf`
