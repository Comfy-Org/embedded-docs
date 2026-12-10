# Ideogram 4.6 Magic Prompt

Il nodo Ideogram 4.6 Magic Prompt espande un prompt breve nella didascalia JSON strutturata che Ideogram 4.6 legge, eseguendo il prompting della LoRA del Magic Prompt nel modo in cui è stata addestrata. Collega immagini di riferimento per scrivere invece una didascalia con istruzioni di modifica; la prima immagine è quella da modificare. La didascalia viene restituita come stringa JSON su una singola riga per un text encoder che viene eseguito senza la LoRA.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `clip` | Qwen3-VL-8B con la LoRA del Magic Prompt applicata. Codifica la didascalia con il text encoder senza la LoRA. | CLIP | Sì | N/A |
| `prompt` | Il prompt breve da espandere, oppure la richiesta di modifica quando sono collegate immagini di riferimento. Supporta input multiriga e prompt dinamici. | STRING | Sì | Qualsiasi testo |
| `larghezza` | Larghezza di output. Viene utilizzato solo il suo rapporto d'aspetto, e solo quando `larghezza` e `altezza` sono entrambi impostati e non sono collegate immagini di riferimento. Se manca uno dei due valori, la fase della didascalia sceglie da sé l'inquadratura e il valore fornito viene ignorato. | INT | No | 16 a 16384 (passo: 16) |
| `altezza` | Altezza di output. Viene utilizzato solo il suo rapporto d'aspetto, e solo quando `larghezza` e `altezza` sono entrambi impostati e non sono collegate immagini di riferimento. | INT | No | 16 a 16384 (passo: 16) |
| `seme` | Il seed utilizzato per campionare la didascalia (predefinito: 0). | INT | Sì | 0 a 18446744073709551615 |
| `max_length` | Numero massimo di token generati per ogni passaggio della didascalia (predefinito: 2048). Input avanzato. | INT | Sì | 1 a 32768 |
| `temperatura` | Temperatura di campionamento; 0 utilizza la decodifica greedy (predefinito: 0.7). I valori predefiniti sono le impostazioni di campionamento della LoRA. Input avanzato. | FLOAT | Sì | 0.0 a 2.0 (passo: 0.01) |
| `top_k` | Soglia di campionamento top-k (predefinito: 20). Input avanzato. | INT | Sì | 0 a 1000 |
| `top_p` | Soglia di campionamento top-p (predefinito: 0.8). Input avanzato. | FLOAT | Sì | 0.0 a 1.0 (passo: 0.01) |
| `immagini` | Slot di immagini di riferimento espandibili, fino a 50; la prima è l'immagine da modificare e l'ordine corrisponde alla catena ReferenceLatent. Uno slot può contenere un batch di immagini e ogni immagine del batch conta come riferimento a sé. | AUTOGROW | No | 0 a 50 slot |

**Nota:** Il rapporto d'aspetto di `larghezza` e `altezza` viene ridotto ai minimi termini e limitato all'intervallo 1:6–6:1, quello su cui è stata addestrata la LoRA. Senza immagini di riferimento, il nodo interroga il modello due volte: una per un brief strutturato nel rapporto d'aspetto richiesto, poi per la didascalia JSON, quindi `max_length` si applica a ogni passaggio.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `caption` | La didascalia JSON strutturata come stringa su una singola riga. Senza immagini di riferimento contiene di norma `high_level_description` e `compositional_deconstruction`; con immagini di riferimento contiene di norma `instruction_caption` con gli elenchi delle modifiche e degli elementi da mantenere invariati. Il JSON restituito non viene validato, quindi questi campi o elenchi possono mancare. | STRING |

## Vincoli e limitazioni

- Il nodo genera un errore quando il modello non restituisce JSON valido. Scegli un altro seed o aumenta `max_length`.
- Con immagini di riferimento, il rapporto della tela di destinazione riportato dal modello non viene letto: la dimensione dell'output deriva dal latent.
- Il testo sull'oggetto rimane un elemento a sé stante. In una didascalia text-to-image il nodo rimuove il `aspect_ratio` di primo livello e il campo `bbox` di ogni elemento, e con le immagini di riferimento gli elenchi di istruzioni conservano solo le voci `type` e `desc`. Gli altri campi restituiti dal modello vengono mantenuti.

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46MagicPrompt/it.md)

---
**Source fingerprint (SHA-256):** `ff4445dcd86da8dad46ea7fb52a5bfa1b4303048203aaec5b20792a603dd38c5`
