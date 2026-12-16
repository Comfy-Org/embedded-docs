# VEED Fabric 2.0

Trasforma un'immagine statica e una traccia vocale in un video parlante con sincronizzazione labiale tramite VEED Fabric 2.0. Pensato per riprese lunghe, fino a 5 minuti; il video dura quanto l'audio.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `image` | Immagine con un volto chiaramente visibile. Il video ha rapporto 16:9, 9:16, 1:1 o vicino a 3:2 o 2:3; l'immagine viene ritagliata al rapporto più vicino tra questi. | IMAGE | Sì | - |
| `audio` | Traccia vocale per la sincronizzazione labiale, da 1 a 300 secondi. Imposta la durata del video. | AUDIO | Sì | 1 a 300 secondi |
| `resolution` | Risoluzione di output. Predefinito: `"1080p"`. | COMBO | Sì | `"720p"`<br>`"1080p"`<br>`"2k"` |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. Predefinito: 42. | INT | Sì | 0 a 2147483647 |

**Vincoli e comportamento:**

* La traccia vocale deve durare tra 1 e 300 secondi; il video dura quanto l'audio.
* L'immagine viene ritagliata al rapporto d'aspetto supportato più vicino: 16:9, 9:16, 1:1, 3:2 o 2:3.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `VIDEO` | Il video parlante: l'immagine di input animata in modo da sincronizzarsi con la traccia vocale. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/VeedFabric2Node/it.md)

---
**Source fingerprint (SHA-256):** `47a63f668e3a532db689874bd6e6b60c8ce62043cafdc5c77dff67d83faf509c`
