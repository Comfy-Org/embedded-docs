# ByteDance Talking Avatar

Anima un ritratto trasformandolo in un video con sincronizzazione labiale della persona che parla o canta l'audio collegato. Il nodo mantiene l'inquadratura del ritratto e guida bocca, espressione e movimento della testa a partire dall'audio, quindi è sufficiente una sola foto. Usa il prompt per dirigere l'interpretazione o per indicare quale persona parla quando nell'immagine ne compaiono diverse.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `model` | Modello da usare. Selezionando un modello vengono mostrati i relativi input di seguito. | DYNAMIC_COMBO | Sì | `"OmniHuman 2.0"` |
| `image` | Ritratto della persona o del personaggio da animare. Almeno 300 px su ciascun lato, rapporto d'aspetto compreso tra 1:2.5 e 2.5:1. | IMAGE | Sì | - |
| `audio` | Parlato o canto che guida il video, da 4 a 300 secondi. Il video dura quanto l'audio, con arrotondamento per eccesso ai secondi interi. | AUDIO | Sì | 4 a 300 secondi |
| `prompt` | Indicazioni facoltative per movimento, emozione e camera. Con più persone nell'immagine, indica chi parla, ad esempio "Parla solo la donna a destra". Un dialogo a due voci viene suddiviso automaticamente tra due persone. (predefinito: stringa vuota) | STRING | No | Qualsiasi testo |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 2147483647 |

## Output

| Nome output | Descrizione | Tipo di dato |
| --- | --- | --- |
| `VIDEO` | Il video con sincronizzazione labiale generato dal ritratto e dall'audio. | VIDEO |

**Note:**

- L'immagine deve essere di almeno 300 x 300 pixel con un rapporto d'aspetto compreso tra 1:2.5 e 2.5:1, e l'audio deve durare tra 4 e 300 secondi; in caso contrario il nodo si interrompe con un errore.
- L'output mantiene il rapporto d'aspetto del ritratto; la durata del video segue l'audio anziché un'impostazione di durata.
- Il prompt è facoltativo. Senza di esso l'interpretazione segue solo l'audio, e un prompt che indica chi parla è utile quando il ritratto mostra più di una persona.

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceTalkingAvatarNode/it.md)

---
**Source fingerprint (SHA-256):** `dc73ad49b9f0dceb7f95d9f448ec338d3884435eea70f94498724737e7d30a4a`
