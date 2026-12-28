# Upscaling video Flux V2

Flux Video Upscale V2 ingrandisce un video con FLUX Video Upscaler V2, portandolo a una dimensione fissa del fotogramma di 1080p, 2K o 4K oppure ingrandendolo da 1 a 5 volte. La modalità creative ripristina e inventa dettagli fini, adatta a filmati generati; la modalità precise rende più nitida la sorgente senza modificarla, adatta a volti, prodotti e filmati reali. La clip viene caricata, il job BFL viene interrogato periodicamente e il video finale viene restituito alla frequenza fotogrammi della sorgente fino a 30 fps (60 fps diventano 30 fps).

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `video` | Clip sorgente di massimo 60 secondi con rapporto d'aspetto compreso tra 1:4 e 4:1; le clip fino a 61 secondi vengono tagliate a 60. L'output mantiene la frequenza fotogrammi della sorgente fino a 30 fps (60 fps diventano 30 fps) ed è limitato a circa 14,4 megapixel per fotogramma. | VIDEO | Sì | Fino a 60 secondi di durata; rapporto d'aspetto tra 1:4 e 4:1 |
| `target_resolution` | Dimensione dell'output. `"1080p"`, `"2K"` e `"4K"` adattano il risultato entro 1920x1080, 2560x1440 o 3840x2160 pixel, orientato per le clip verticali; `"by factor"` utilizza invece `upscale_factor`. Una sorgente troppo piccola per riempire il target al fattore massimo (5x in modalità creative, 3x in modalità precise) risulta più piccola. | DYNAMIC_COMBO | Sì | `"2K"`<br>`"4K"`<br>`"1080p"`<br>`"by factor"` |
| `modalità` | `"creative"` ripristina e inventa dettagli fini, ideale per filmati generati, texture e scenari. `"precise"` rende più nitida la sorgente senza modificarla, per volti, prodotti e filmati reali. (predefinito: `"creative"`) | COMBO | Sì | `"creative"`<br>`"precise"` |
| `prompt` | Descrizione facoltativa della clip in frasi complete che guida il dettaglio migliorato; la modalità creative ignora le frasi di tre parole o meno. Lasciare vuoto per un upscale neutro. (predefinito: vuoto) | STRING | Sì | Testo multiriga |
| `auto_downscale` | Ridimensiona verso il basso le sorgenti troppo grandi invece di rifiutarle: oltre 2560x1440 pixel di area o oltre la risoluzione di destinazione. Il rapporto d'aspetto viene mantenuto. (predefinito: true) | BOOLEAN | Sì | true<br>false |
| `safety_tolerance` | Tolleranza di moderazione; 0 è il valore più rigoroso. (predefinito: 2, parametro avanzato) | INT | Sì | 0 a 4 |
| `seme` | Il seed controlla se il nodo deve essere rieseguito; FLUX sceglie il proprio seed, quindi i risultati effettivi sono non deterministici indipendentemente da questo valore. (predefinito: 42) | INT | Sì | 0 a 4294967295 |

### Input di by factor

Questi input compaiono quando `target_resolution` è impostato su `"by factor"`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `upscale_factor` | Dimensione dell'output rispetto alla sorgente: fino a 5x in modalità creative e 3x in modalità precise; 1x affina la clip senza ingrandirla. Il limite per fotogramma di circa 14,4 megapixel limita il fattore: una sorgente 720p raggiunge circa 3,9x. (predefinito: 2.0) | FLOAT | Sì | 1.0 a 5.0 (passo 0.1) |

Una dimensione target viene applicata come fattore di ingrandimento limitato al limite della modalità (5x in modalità creative, 3x in modalità precise), quindi una sorgente troppo piccola per riempire il riquadro a tale fattore risulta più piccola, mentre una sorgente più grande del target viene prima ridimensionata verso il basso. Con `auto_downscale` disattivato, il nodo si arresta con un errore invece di ridimensionare. L'output mantiene la frequenza fotogrammi della sorgente fino a 30 fps (60 fps diventano 30 fps) ed è limitato a circa 14,4 megapixel per fotogramma, quindi sorgenti molto grandi possono essere ingrandite di meno rispetto al fattore richiesto. Ogni lato dell'output deve essere lungo almeno 130 pixel.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `video` | La clip video ingrandita. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/FluxVideoUpscaleNodeV2/it.md)

---
**Source fingerprint (SHA-256):** `da388adcfa1bac33bde892d633b79bc920679c929f8ae8c4789d7241a9b34ab1`
