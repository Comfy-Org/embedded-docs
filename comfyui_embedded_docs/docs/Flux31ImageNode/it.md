# FLUX 3.1 Image

FLUX 3.1 Image genera un'immagine da un prompt con FLUX 3.1 di Black Forest Labs, oppure modifica e combina fino a 10 immagini di riferimento. Fai riferimento alle immagini di riferimento collegate come immagine 1, immagine 2 e così via, e ai riquadri di Create Bounding Boxes come `<box_1>`, `<box_2>`. L'input `mode` fa un compromesso tra costo e qualità, e una maschera opzionale limita una modifica a una parte dell'immagine 1.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Cosa generare o la modifica da apportare. Fai riferimento alle immagini di riferimento collegate come immagine 1, immagine 2 e così via. (predefinito: "") | STRING | Sì | da 1 a 32768 caratteri |
| `images` | Slot espandibile per immagini di riferimento; collega fino a 10 in totale, o 9 quando viene usata una maschera. La maschera e "match image 1" si applicano all'immagine 1. | IMAGE | No | 0 a 10 immagini |
| `mask` | Le aree bianche dell'immagine 1 possono cambiare, le aree nere restano come sono. Deve avere le proporzioni dell'immagine 1. | MASK | No | - |
| `bounding_boxes` | Riquadri opzionali dal nodo Create Bounding Boxes che posizionano oggetti o testo. Le posizioni sono relative all'inquadratura di output e un clic posiziona un oggetto in quel punto, a circa il 10% dell'inquadratura. | ARRAY | No | 0 a 32 riquadri |
| `mode` | `quality` è migliore per testo, molti riferimenti e dettagli fini; `fast` costa meno. (predefinito: "quality") | COMBO | Sì | `"fast"`<br>`"quality"` |
| `aspect_ratio` | `auto` sceglie un rapporto dal prompt o segue un singolo riferimento; `match image 1` mantiene l'inquadratura dell'immagine 1. (predefinito: "auto") | COMBO | Sì | `"auto"`<br>`"match image 1"`<br>`"21:9"`<br>`"2:1"`<br>`"16:9"`<br>`"3:2"`<br>`"7:5"`<br>`"4:3"`<br>`"5:4"`<br>`"1:1"`<br>`"4:5"`<br>`"3:4"`<br>`"5:7"`<br>`"2:3"`<br>`"9:16"`<br>`"1:2"`<br>`"9:21"` |
| `resolution` | Dimensione di output: 1K corrisponde a 1 megapixel, 1.5K a 2 MP, 2K a 4 MP, 2.5K a 8 MP, 3.5K a 12 MP e 4K a 16 MP. `match image 1` mantiene le dimensioni dell'immagine 1, fino a 4K. (predefinito: "2K") | COMBO | Sì | `"1K"`<br>`"1.5K"`<br>`"2K"`<br>`"2.5K"`<br>`"3.5K"`<br>`"4K"`<br>`"match image 1"` |
| `grounding` | Consenti al modello di cercare sul web fatti e immagini di riferimento. `auto` esegue la ricerca quando il prompt lo richiede, `force` la esegue sempre e `off` non la esegue mai. (predefinito: "auto") | COMBO | Sì | `"off"`<br>`"auto"`<br>`"force"` |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 4294967295 |
| `safety_tolerance` | Tolleranza di moderazione; 0 è il valore più severo. (predefinito: 4) | INT | Sì | 0 a 4 |

`safety_tolerance` è un input avanzato, e `seed` include i controlli Control After Generate nell'interfaccia utente.

Le immagini di riferimento vengono caricate prima dell'invio della richiesta. Un singolo slot può contenere un batch e ogni fotogramma di ogni batch conta ai fini del limite di 10 immagini.

"match image 1" e la maschera richiedono un'immagine 1 collegata. Con "match image 1" l'inquadratura può essere al massimo 8:1 e, se lo si usa per `resolution`, l'immagine 1 deve essere di almeno 0,25 megapixel.

Con una maschera collegata, collega al massimo 9 immagini, mantieni `aspect_ratio` su `auto` o `match image 1`, assegna alla maschera le proporzioni dell'immagine 1 e aspettati un risultato non più grande di tre volte l'area dell'immagine 1.

Il prezzo visualizzato dipende da `mode` e `resolution`: da $0,02145 per `fast` a 1K a $0,1573 per `fast` a 4K, e da $0,0429 per `quality` a 1K a $0,4004 per `quality` a 4K.

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|-----------|
| `IMAGE` | L'immagine generata, scaricata dal risultato di FLUX 3.1. | IMAGE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Flux31ImageNode/it.md)

---
**Source fingerprint (SHA-256):** `bea27cf5504ad071ca9607a92398e7c222541313736cbb33eaa57a3ddaea5553`
