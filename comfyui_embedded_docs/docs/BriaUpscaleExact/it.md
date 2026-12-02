# Bria Upscale Exact

Ingrandisci un'immagine fino a 4x con Bria Upscale Exact, che conserva i dettagli originali invece di inventare nuove texture. Sono accettati input fino a 16.777.216 pixel (4096x4096) e il risultato può raggiungere 70 megapixel.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `image` | L'immagine da ingrandire. Esattamente un'immagine per esecuzione; un batch viene rifiutato. | IMAGE | Sì | Immagine singola |
| `upscale_factor` | Fattore per cui vengono moltiplicate rispettivamente la larghezza e l'altezza dell'immagine. L'output è limitato a 70 megapixel. (predefinito: 2.0) | FLOAT | Sì | 1.0 a 4.0 (passo 0.1) |
| `seed` | Il seed controlla i dettagli fini aggiunti dal modello; lo stesso seed, la stessa immagine e le stesse impostazioni danno lo stesso risultato. (predefinito: 42) | INT | Sì | 1 a 4294967295 |
| `auto_downscale` | Riduce il fattore quando l'output supererebbe 70 megapixel e ridimensiona prima le immagini oltre 16,8 megapixel. (predefinito: False) | BOOLEAN | Sì | True<br>False |
| `moderation` | Impostazioni di moderazione. Impostandolo su `"true"` vengono mostrati `visual_input_moderation` e `visual_output_moderation`, entrambi disattivati per impostazione predefinita. | DYNAMIC_COMBO | Sì | `"false"`<br>`"true"` |

Quando `moderation` è impostato su `"true"`, compaiono due sotto-opzioni:

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `visual_input_moderation` | Abilita la moderazione Bria dell'immagine caricata; le immagini bloccate vengono rifiutate durante l'elaborazione. (predefinito: False) | BOOLEAN | Sì | True<br>False |
| `visual_output_moderation` | Modera l'immagine ingrandita prima che venga restituita. (predefinito: False) | BOOLEAN | Sì | True<br>False |

**Vincoli:**

* L'input immagine deve contenere esattamente un'immagine. Collega una singola immagine, non un batch.
* Il lato corto dell'immagine deve essere di almeno 256 pixel e il rapporto d'aspetto può essere al massimo 15,9:1. Ritaglia prima le immagini estremamente allungate, altrimenti il nodo si arresta con un errore.
* Le immagini più grandi di 16.777.216 pixel (4096x4096) generano un errore a meno che `auto_downscale` non sia abilitato; in tal caso l'immagine viene ridimensionata verso il basso prima dell'ingrandimento.
* Un risultato più grande di 70 megapixel genera un errore a meno che `auto_downscale` non sia abilitato; in tal caso il fattore viene ridotto automaticamente.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `IMAGE` | L'immagine ingrandita. | IMAGE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/BriaUpscaleExact/it.md)

---
**Source fingerprint (SHA-256):** `742dea806e8fd2ac108a17f4e9c75498b26eff92c4982de7b4b7ecbb4e6253a8`
