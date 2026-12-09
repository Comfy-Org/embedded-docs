# Ideogram 4.6 Magic Prompt

Il nodo Ideogram 4.6 Magic Prompt espande un prompt breve nella didascalia JSON strutturata che Ideogram 4.6 legge, sottoponendo al LoRA del magic prompt il tipo di prompt con cui è stato addestrato. Collega immagini di riferimento per scrivere invece una didascalia con istruzioni di modifica; la prima immagine è quella da modificare. La didascalia viene restituita come stringa JSON su una singola riga per un text encoder che funziona senza il LoRA.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `clip` | Qwen3-VL-8B con il LoRA del magic prompt applicato. Codifica la didascalia con il text encoder senza il LoRA. | CLIP | Sì | N/A |
| `prompt` | Il prompt breve da espandere, oppure la richiesta di modifica quando sono collegate immagini di riferimento. Supporta input multiriga e prompt dinamici. | STRING | Sì | Qualsiasi testo |
| `width` | Larghezza dell'output. Viene usato solo il suo rapporto d'aspetto, e solo quando non sono collegate immagini di riferimento. Senza `width` e `height`, il passaggio della didascalia sceglie autonomamente l'inquadratura. | INT | No | 16 a 16384 (passo: 16) |
| `height` | Altezza dell'output. Viene usato solo il suo rapporto d'aspetto, e solo quando non sono collegate immagini di riferimento. | INT | No | 16 a 16384 (passo: 16) |
| `seed` | Il seed usato per campionare la didascalia (predefinito: 0). | INT | Sì | 0 a 18446744073709551615 |
| `max_length` | Numero massimo di token generati per passaggio della didascalia (predefinito: 2048). Input avanzato. | INT | Sì | 1 a 32768 |
| `temperature` | Temperatura di campionamento; 0 usa la decodifica greedy (predefinito: 0.7). I valori predefiniti sono le impostazioni di campionamento del LoRA. Input avanzato. | FLOAT | Sì | 0.0 a 2.0 (passo: 0.01) |
| `top_k` | Soglia di campionamento top-k (predefinito: 20). Input avanzato. | INT | Sì | 0 a 1000 |
| `top_p` | Soglia di campionamento top-p (predefinito: 0.8). Input avanzato. | FLOAT | Sì | 0.0 a 1.0 (passo: 0.01) |
| `images` | Immagini di riferimento espandibili; la prima è l'immagine da modificare e l'ordine corrisponde alla catena ReferenceLatent. | AUTOGROW | No | 0 a 50 immagini |

**Nota:** Il rapporto d'aspetto di `width` e `height` viene ridotto ai minimi termini e limitato all'intervallo 1:6–6:1, l'intervallo su cui è stato addestrato il LoRA. Senza immagini di riferimento, il nodo interroga il modello due volte: una prima per un brief strutturato nel rapporto d'aspetto richiesto, poi per la didascalia JSON, quindi `max_length` si applica a ciascun passaggio.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `caption` | La didascalia JSON strutturata come stringa su una singola riga. Senza immagini di riferimento contiene `high_level_description` e `compositional_deconstruction`; con immagini di riferimento contiene `instruction_caption` con gli elenchi delle modifiche e di ciò che deve restare invariato. | STRING |

## Vincoli e limitazioni

- Il nodo genera un errore quando il modello non restituisce JSON valido. Scegli un altro `seed` o aumenta `max_length`.
- Con immagini di riferimento, il rapporto della tela di destinazione riportato dal modello non viene letto: la dimensione dell'output deriva dal latent.
- I bounding box e gli altri campi di coordinate vengono rimossi dalla didascalia, e il testo presente sull'oggetto resta un elemento a sé.

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46MagicPrompt/it.md)

---
**Source fingerprint (SHA-256):** `ff4445dcd86da8dad46ea7fb52a5bfa1b4303048203aaec5b20792a603dd38c5`
