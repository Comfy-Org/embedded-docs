# LTX Video Shot Edit

LTX Video Shot Edit è un nodo API che modifica un'inquadratura a partire da fotogrammi modificati. Colleghi una clip e una o più immagini fisse ricavate da essa con la modifica già applicata, e LTX propaga tale modifica lungo l'intera clip: ricolorare, rimuovere, sostituire, aggiungere, modificare l'illuminazione o lo stile. L'output mantiene frequenza dei fotogrammi, numero di fotogrammi e audio del video di input; le dimensioni restano quelle dell'input, tranne che una larghezza o un'altezza dispari viene completata di un pixel.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `video` | La clip da modificare. Deve essere a 20-30 fotogrammi al secondo, contenere al massimo 241 fotogrammi e avere dimensioni massime di 1920x1080 in qualsiasi orientamento. | VIDEO | Sì | — |
| `stills` | Quante immagini fisse modificate associare alla clip. Un'immagine fissa al fotogramma 0 è sufficiente per un'inquadratura continua; aggiungine una subito dopo ogni taglio e una dove una panoramica rivela nuovi contenuti. Selezionando un numero vengono mostrate in basso altrettante coppie `image_N` / `frame_N`. | DYNAMIC_COMBO | Sì | `"1"`<br>`"2"`<br>`"3"`<br>`"4"`<br>`"5"`<br>`"6"`<br>`"7"`<br>`"8"`<br>`"9"`<br>`"10"` |
| `prompt` | Descrive la modifica. Le immagini fisse guidano il risultato, quindi il valore predefinito funziona quando mostrano la modifica. Non deve essere vuoto. (predefinito: "Apply the edit.") | STRING | Sì | da 1 a 5000 caratteri |
| `edit_strength` | Quanto saldamente la modifica si mantiene lungo la clip. Sotto circa 0.85 la modifica tende a tornare verso la sorgente; aumentalo quando una modifica dell'illuminazione o dello stile si affievolisce. (predefinito: 1.0) | FLOAT | Sì | 0.5 a 1.5 (passo 0.05) |
| `seed` | Il seed determina se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 4294967295 |

### Input delle immagini fisse

Questi input compaiono una volta per ogni immagine fissa, con nomi da `image_1` / `frame_1` fino a `image_N` / `frame_N` per il numero selezionato.

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `image_N` | Un fotogramma del video con la modifica applicata. Mostra ogni modifica in ciascuna immagine fissa. Collega esattamente un'immagine per ogni immagine fissa; un batch di immagini viene rifiutato. | IMAGE | Sì | — |
| `frame_N` | Il fotogramma del video da cui è stata ricavata questa immagine fissa, contato da 0, come nell'input `batch_index` di Get Image from Batch. Deve esistere nel video. (predefinito: 0) | INT | Sì | 0 a 240 |

**Nota:** Ogni fotogramma deve essere un fotogramma realmente contenuto nel video e due immagini fisse non possono usare lo stesso fotogramma. Le immagini fisse il cui rapporto d'aspetto differisce da quello del video per più di circa l'1% vengono ridimensionate alle dimensioni del video prima del caricamento, quindi applica la modifica su un'immagine fissa che già corrisponda all'inquadratura della clip quando possibile.

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|--------------|
| `video` | Il video modificato restituito dall'API LTX. La frequenza e il numero di fotogrammi corrispondono all'input e l'audio viene mantenuto; se la larghezza o l'altezza è dispari, l'API aggiunge un pixel per renderla pari. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/LtxApiVideoShotEdit/it.md)

---
**Source fingerprint (SHA-256):** `723d5114488a99fb27db37f52b3a702b76c582fd50dad69d92b1c8e3532f5275`
