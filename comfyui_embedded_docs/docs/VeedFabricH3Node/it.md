# VEED Fabric H3

Trasforma un'immagine statica e una traccia vocale in un video parlante con sincronizzazione labiale utilizzando VEED Fabric H3. Il prompt può guidare gesti, oggetti, emozioni e movimento di camera; il video mantiene le proporzioni dell'immagine e dura quanto l'audio.

## Ingressi

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `image` | Immagine con un volto chiaramente visibile. Il video ne mantiene le proporzioni. | IMAGE | Sì | - |
| `audio` | Traccia vocale da sincronizzare con le labbra, da 1 a 14 secondi. Imposta la durata del video. | AUDIO | Sì | 1 a 14 secondi |
| `prompt` | Opzionale. Descrivi ciò che vuoi vedere: gesti, oggetti, emozioni e un movimento di camera, ad esempio `Lifts the mug, takes a sip, then keeps talking. Static camera.` Non scrivere le parole pronunciate. (predefinito: `""`) | STRING | Sì | - |
| `seed` | Il parametro `seed` controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 2147483647 |
| `resolution` | Lato corto del video. Il modello esegue il rendering a 768p; 1080p e 2k vengono ingranditi da questa risoluzione. (predefinito: `"768p"`) | COMBO | Sì | `"768p"`<br>`"1080p"`<br>`"2k"` |

**Vincoli:**

* L'immagine deve avere almeno 128 pixel sul lato corto, con un rapporto d'aspetto compreso tra 1:4 e 4:1.
* La traccia vocale deve durare tra 1 e 14 secondi; determina la durata del video.

## Uscite

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|--------------|
| `VIDEO` | Il video parlante: l'immagine di input animata per corrispondere alla traccia vocale. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/VeedFabricH3Node/it.md)

---
**Source fingerprint (SHA-256):** `529b07cda009100b29bbc5bb3ee14fca2f8301eb51ddfc0f5f3fba5233eb0ec3`
