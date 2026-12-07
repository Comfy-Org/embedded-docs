# Salva Immagine (Avanzato)

Il nodo **Save Image (Advanced)** salva le immagini di input nella directory di output di ComfyUI con controllo avanzato su formato file, profondità di bit e spazio colore. Supporta il salvataggio in file PNG, EXR o AVIF (incluso AVIF animato) e può incorporare i metadati del workflow nei file salvati.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `immagini` | Le immagini da salvare. | IMAGE | Sì | - |
| `prefisso_nome_file` | Il prefisso per il file da salvare. Può includere token di formattazione come `%date:yyyy-MM-dd%` o `%Empty Latent Image.width%`. (predefinito: "ComfyUI") | STRING | Sì | - |
| `formato` | Il formato file con cui salvare l'immagine. Selezionando un formato vengono mostrate opzioni aggiuntive per quel formato. | DYNAMIC_COMBO | Sì | `"png"`<br>`"exr"`<br>`"avif"` |

### Input PNG

Queste opzioni compaiono quando `format` è impostato su `"png"`.

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `bit_depth` | La profondità di bit per il file PNG salvato. (predefinito: "8-bit") | COMBO | Sì (condizionale) | `"8-bit"`<br>`"16-bit"` |
| `input_color_space` | Spazio colore del tensore di input. Per il formato PNG è disponibile solo sRGB. (predefinito: "sRGB") | COMBO | Sì (condizionale) | `"sRGB"` |
| `channels` | Quali canali scrivere nel PNG. `"auto"` mantiene i canali di input, grayscale converte RGB in luminosità e rimuove alfa, RGB salva il colore senza alfa e RGBA mantiene alfa o ne aggiunge uno completamente opaco. (predefinito: `"auto"`) | COMBO | No | `"auto"`<br>`"grayscale (1 channel)"`<br>`"RGB (3 channels)"`<br>`"RGBA (4 channels)"` |

### Input EXR

Queste opzioni compaiono quando `format` è impostato su `"exr"`.

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `bit_depth` | La profondità di bit per il file EXR salvato. (predefinito: "16-bit float") | COMBO | Sì (condizionale) | `"16-bit float"`<br>`"32-bit float"` |
| `input_color_space` | Spazio colore del tensore di input. L'EXR viene sempre scritto in lineare di scena nel gamut corrispondente.<br>`"sRGB"` — l'input è codificato sRGB Rec.709; viene applicata l'EOTF sRGB inversa.<br>`"HDR"` — l'input è codificato HLG Rec.2020 (BT.2100); viene applicata l'OETF HLG inversa per ottenere luce lineare di scena.<br>`"linear"` — l'input è già lineare di scena (primarie Rec.709); viene scritto senza modifiche. Usare questa opzione per output di renderer/compositor.<br>`"linear ACEScg"` — l'input è già lineare di scena ACEScg (AP1 / D60); viene scritto senza modifiche con cromaticità ACEScg. (predefinito: "sRGB") | COMBO | Sì (condizionale) | `"sRGB"`<br>`"HDR"`<br>`"linear"`<br>`"linear ACEScg"` |

### Input AVIF

Queste opzioni compaiono quando `format` è impostato su `"avif"`.

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `bit_depth` | La profondità di bit per il file AVIF salvato. L'opzione auto usa YUV420 a 8 bit per sRGB e YUV420 a 10 bit per HDR. (predefinito: "auto") | COMBO | Sì (condizionale) | `"auto"`<br>`"8-bit YUV420"`<br>`"10-bit YUV420"` |
| `input_color_space` | Spazio colore delle immagini di input. HDR seleziona BT.2020/HLG e HDR PQ seleziona BT.2020/PQ. (predefinito: "sRGB") | COMBO | Sì (condizionale) | `"sRGB"`<br>`"HDR"`<br>`"HDR PQ"` |
| `crf` | Valori più bassi producono una qualità superiore e file più grandi. (predefinito: 18) | INT | Sì (condizionale) | 1 a 63 |
| `save_mode` | La modalità di salvataggio per il file AVIF. `"still images"` salva ogni immagine del batch come file statico separato; `"animated"` salva l'intero batch come un unico file AVIF animato e mostra `fps` e `loop_count`. (predefinito: "still images") | DYNAMIC_COMBO | Sì (condizionale) | `"still images"`<br>`"animated"` |

### Opzioni per AVIF animato

Queste opzioni compaiono quando `save_mode` è impostato su `"animated"`.

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `fps` | La frequenza dei fotogrammi dell'animazione. (predefinito: 6.0) | FLOAT | Sì (condizionale) | 0.01 a 1000.0 |
| `loop_count` | Numero di volte in cui ripetere l'animazione. 0 ripete all'infinito. (predefinito: 0) | INT | Sì (condizionale) | 0 a 1000 |

**Note sulle dipendenze dei parametri:**
- I parametri specifici del formato (`bit_depth`, `input_color_space` e, per AVIF, anche `crf` e `save_mode`) sono disponibili solo quando è selezionato un `format` specifico.
- Per il formato PNG sono disponibili solo profondità di bit "8-bit" e "16-bit", e solo lo spazio colore "sRGB".
- Per il formato EXR sono disponibili sia profondità di bit "16-bit float" che "32-bit float", con spazi colore "sRGB", "HDR", "linear" o "linear ACEScg". "16-bit float" è il valore predefinito e produce file più piccoli.
- Per il formato AVIF, `fps` e `loop_count` sono disponibili solo quando `save_mode` è impostato su `"animated"`.
- Le immagini PNG ed EXR devono avere 1 (scala di grigi), 3 (RGB) o 4 (RGBA) canali; altri numeri di canali non sono supportati e generano un errore.
- AVIF supporta solo immagini in scala di grigi a 1 canale e RGB a 3 canali; le immagini RGBA (alfa) non sono supportate e generano un errore.

**Nota:** Il prefisso può contenere segnaposto, che vengono sostituiti con dei valori: `%date:yyyy-MM-dd%` con la data, `%Empty Latent Image.width%` con il valore di un widget di un altro nodo, e `%width%`, `%height%`, `%year%`, `%month%`, `%day%`, `%hour%`, `%minute%`, `%second%` con le dimensioni dell'immagine e i valori di tempo. I segnaposto della data e del valore del nodo vengono compilati dall'interfaccia di ComfyUI al momento dell'accodamento, quindi si espandono solo quando il prefisso viene digitato in questo campo; un prefisso che arriva da un altro nodo tramite un collegamento salta questo passaggio, quindi questi segnaposto restano letterali, mentre il backend sostituisce comunque quelli di dimensione e tempo. L'eccezione è un nodo Primitive con **Run widget replace on values** attivo: espande i segnaposto della data e del valore del nodo prima di inviare il prefisso, quindi il valore collegato non resta letterale in quel caso.

## Output

| Nome output | Descrizione | Tipo di dato |
| --- | --- | --- |
| `images` | Le immagini di input, passate senza modifiche. L'output UI del nodo fornisce un elenco di risultati delle immagini salvate, ciascuno contenente il nome file, la sottocartella e il tipo ("output"). Per AVIF animato con più di un'immagine, l'output UI include anche un flag `animated`. | IMAGE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/SaveImageAdvanced/it.md)

---
**Source fingerprint (SHA-256):** `4e8a92c5f1bba35bc4cdf8c858cc9a6fe57cf08436e2dc303d8204c726108216`
