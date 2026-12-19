# LTX Video Layout to Render

Renderizza un layout 3D, come un clay render o un viewport playblast, nell'aspetto di un'immagine di riferimento. Il layout imposta la camera, il movimento e la tempistica; l'immagine look diventa il primo frame. L'output mantiene dimensioni, frame rate, numero di frame e audio del video di input.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `video` | Il video del layout. Deve girare a 20-60 frame al secondo, contenere da 2 a 385 frame, avere il lato lungo di massimo 1920 pixel e il lato corto di almeno 512 pixel. | VIDEO | Sì | — |
| `look` | Il primo frame del layout renderizzato con il look finale, ad esempio con un modello di image-edit. Viene ritagliato centralmente per adattarsi al video; un look che mostra un'altra scena sostituisce il contenuto del layout. Collega esattamente un'immagine; un batch viene rifiutato. | IMAGE | Sì | — |
| `keyframes` | Quanti altri frame renderizzati del layout fissare alla clip. Selezionando un conteggio, sotto vengono mostrate altrettante coppie `image_N` / `frame_N`. | DYNAMIC_COMBO | Sì | `"0"`<br>`"1"`<br>`"2"`<br>`"3"` |
| `prompt` | Descrivi il render. L'immagine look guida il risultato, quindi il valore predefinito funziona quando corrisponde al layout. Gli oggetti nominati qui possono apparire anche se il layout non ne contiene. Non deve essere vuoto. (predefinito: "Render the layout in the look of the reference.") | STRING | Sì | 1 a 5000 caratteri |
| `seed` | Il seed determina se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 4294967295 |

### Input dei keyframe

Questi input compaiono quando è selezionato almeno un keyframe, denominati da `image_1` / `frame_1` a `image_N` / `frame_N` per il numero selezionato.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `image_N` | Un frame del layout renderizzato con lo stesso look dell'immagine look. Un'immagine statica che modifica il look non viene riportata nel render. Collega esattamente un'immagine per keyframe; un batch viene rifiutato. | IMAGE | Sì | — |
| `frame_N` | Il frame del layout da cui è stata renderizzata questa immagine statica, contato da 0, come nell'input `batch_index` di Get Image from Batch. Deve esistere nel video. (predefinito: 0) | INT | Sì | 0 a 384 |
| `strength` | Quanto saldamente le immagini statiche fissano i propri frame. Intorno a 1 la clip può saltare di un frame prima di un'immagine statica; sotto 0,5 un'immagine statica diversa dal look lampeggia per alcuni frame. (predefinito: 0.75) | FLOAT | Sì | 0.0 a 1.0 (passo: 0.05) |

**Nota:** Due keyframe non possono usare lo stesso frame. Un keyframe il cui rapporto d'aspetto differisce da quello del video di più di circa l'1% viene ridimensionato alle dimensioni del video prima di essere caricato, quindi renderizza l'immagine statica con l'inquadratura della clip quando possibile.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `video` | Il video renderizzato, con il look applicato al layout. Mantiene dimensioni, frame rate, numero di frame e audio del video di input. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/LtxApiVideoLayoutToRender/it.md)

---
**Source fingerprint (SHA-256):** `55e7d51501dfe24b99b7069bcd0dc5ecbcbf75525a81d000ca0cc0b63b61d5cd`
