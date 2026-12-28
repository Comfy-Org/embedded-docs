# Topaz Video Enhance

Il nodo Topaz Video Enhance esegue l'upscaling di un video a FullHD o 4K con un modello Topaz Starlight o Astra e può renderne più fluido il movimento tramite l'interpolazione dei fotogrammi. Selezionare un `upscaler_model`, un `interpolation_model` o entrambi; il nodo invia il video all'API Topaz e restituisce il risultato migliorato.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `video` | Il video di input da elaborare. | VIDEO | Sì | - |
| `upscaler_model` | Il modello utilizzato per eseguire l'upscaling del video. Ogni opzione mostra i propri sotto-parametri di seguito; selezionando `"Disabled"` si disattiva l'upscaling e resta solo l'interpolazione dei fotogrammi. | DYNAMIC_COMBO | Sì | `"Starlight 2.7"`<br>`"Starlight Fast 3"`<br>`"Astra 2"`<br>`"Disabled"` |
| `interpolation_model` | Il modello utilizzato per interpolare i fotogrammi. Selezionando `"Disabled"` si disattiva l'interpolazione. | DYNAMIC_COMBO | Sì | `"Disabled"`<br>`"apo-8"` |

Le sezioni seguenti elencano i sotto-parametri mostrati per ciascuna opzione non disabilitata.

### Input di Starlight 2.7

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `upscaler_resolution` | Risoluzione di output desiderata per l'upscaling. 4K è limitato a 2000 fotogrammi di input. | COMBO | Sì | `"FullHD (1080p)"`<br>`"4K (2160p)"` |
| `sharpness` | Nitidezza dell'upscaling; valori più bassi conferiscono un aspetto più morbido (predefinito: 5). | INT | Sì | 1 a 5 |

### Input di Starlight Fast 3

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `upscaler_resolution` | Risoluzione di output desiderata per l'upscaling. | COMBO | Sì | `"FullHD (1080p)"`<br>`"4K (2160p)"` |

### Input di Astra 2

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `upscaler_resolution` | Risoluzione di output desiderata per l'upscaling. Astra 2 è limitato a 1500 fotogrammi di input. | COMBO | Sì | `"FullHD (1080p)"`<br>`"4K (2160p)"` |
| `creativity` | 0 resta fedele alla sorgente, 1 aggiunge il maggior numero di nuovi dettagli (predefinito: 0.5). | FLOAT | Sì | 0.0 a 1.0 (passo 0.1) |
| `prompt` | Descrive ciò che è presente nel video invece di fornire istruzioni (predefinito: vuoto). | STRING | Sì | Testo multiriga |
| `sharp` | Nitidezza della sorgente prima dell'upscaling: 0 la sfoca, 0.5 la lascia invariata, 1 la rende più nitida (predefinito: 0.5). Impostazione avanzata. | FLOAT | Sì | 0.0 a 1.0 (passo 0.01) |
| `realism` | Spinge il risultato verso il realismo fotografico; 0 utilizza il valore predefinito del modello (predefinito: 0.0). Impostazione avanzata. | FLOAT | Sì | 0.0 a 1.0 (passo 0.01) |

### Input di apo-8

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `interpolation_frame_rate` | Frequenza dei fotogrammi di output (predefinito: 60). | INT | Sì | 15 a 240 |
| `interpolation_slowmo` | Fattore di rallentamento applicato al video di input. Ad esempio, 2 rende l'output due volte più lento e raddoppia la durata (predefinito: 1). Impostazione avanzata. | INT | Sì | 1 a 16 |
| `interpolation_duplicate` | Analizza l'input alla ricerca di fotogrammi duplicati e li rimuove (predefinito: False). Impostazione avanzata. | BOOLEAN | Sì | False<br>True |
| `interpolation_duplicate_threshold` | Sensibilità di rilevamento dei fotogrammi duplicati (predefinito: 0.01). Impostazione avanzata. | FLOAT | Sì | 0.001 a 0.1 (passo 0.001) |

**Vincoli importanti:**

- Almeno uno tra `upscaler_model` e `interpolation_model` deve essere abilitato; se entrambi sono `"Disabled"`, il nodo genera un errore.
- `"Starlight Fast 3"` e `"Astra 2"` non supportano video HDR. Utilizzare `"Starlight 2.7"` o collegare un video SDR.
- `"Starlight 2.7"` a `"4K (2160p)"` è limitato a 2000 fotogrammi di input.
- `"Astra 2"` è limitato a 1500 fotogrammi di input e il suo `prompt` accetta al massimo 2000 caratteri.
- `"FullHD (1080p)"` limita il lato corto dell'output a 1080 pixel e il lato lungo a 1920 pixel, mentre `"4K (2160p)"` li limita a 2160 e 3840 pixel. L'output mantiene le proporzioni dell'input, viene scalato per rientrare in questi limiti e larghezza e altezza vengono arrotondate a numeri pari.
- Diversi parametri (`sharp`, `realism`, `interpolation_slowmo`, `interpolation_duplicate`, `interpolation_duplicate_threshold`) sono contrassegnati come avanzati nell'interfaccia utente e possono essere nascosti per impostazione predefinita.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `video` | Il video migliorato dopo l'applicazione dei filtri di upscaling e interpolazione selezionati. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TopazVideoEnhanceV3/it.md)

---
**Source fingerprint (SHA-256):** `6b426bd071edcaeced19fe66cb78807f50fd8e50a2ad61a0a6239b052557b0f2`
