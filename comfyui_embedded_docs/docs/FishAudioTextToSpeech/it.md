# Fish Audio Testo in voce

Questo nodo converte il testo scritto in audio parlato utilizzando i modelli text-to-speech di Fish Audio. Supporta indicazioni incorporate nel testo: [happy] e [whispering] su s2.1-pro, (happy) su s1, e [directions] in linguaggio naturale più i tag di parola `<whisper>...</whisper>` su s3-pro e drama-3. Il dialogo multi-interlocutore usa i tag @Voice1/@Voice2 quando sono collegate più voci. Sono disponibili quattro modelli: s3-pro, drama-3 e s2.1-pro, che supportano fino a cinque voci e il dialogo multi-interlocutore, e s1, che usa una singola voce opzionale.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `testo` | Il testo da convertire in parlato. Con due o più voci collegate, contrassegna i cambi di interlocutore con @Voice1, @Voice2, ecc. (predefinito: vuoto) | STRING | Sì | Qualsiasi testo non vuoto |
| `modello` | Modello da utilizzare per il text-to-speech. | DYNAMIC_COMBO | Sì | `"s3-pro"`<br>`"drama-3"`<br>`"s2.1-pro"`<br>`"s1"` |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 2147483647 |

### Input di s3-pro

Questi input compaiono quando è selezionato il modello s3-pro.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `voices` | Slot espandibile: collega da 0 a 5 elementi voce (`voice0`, `voice1`, ...). Voci per la sintesi. Lascia vuoto per la voce predefinita. Con due o più voci, contrassegna i cambi di interlocutore nel testo con @Voice1, @Voice2, ecc. | FISHAUDIO_VOICE | No | 0 a 5 voci |
| `speed` | Velocità di eloquio. 1.0 è normale, <1.0 più lenta, >1.0 più veloce. (predefinito: 1.0) | FLOAT | Sì | 0.5 a 2.0 |
| `volume` | Regolazione del volume in decibel. 0 non apporta modifiche. (predefinito: 0.0) | FLOAT | Sì | -10.0 a 10.0 |
| `normalize` | Normalizza numeri e testo per inglese e cinese, migliorando la stabilità per numeri e date. (predefinito: true) | BOOLEAN | Sì | true / false |

### Input di drama-3 e s2.1-pro

Questi input compaiono quando è selezionato il modello `drama-3` o `s2.1-pro`. I set di parametri sono identici.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `voices` | Slot espandibile: collega da 0 a 5 elementi voce (`voice0`, `voice1`, ...). Voci per la sintesi. Lascia vuoto per una voce casuale. Con due o più voci, contrassegna i cambi di interlocutore nel testo con @Voice1, @Voice2, ecc. | FISHAUDIO_VOICE | No | 0 a 5 voci |
| `temperature` | Espressività. Valori più alti sono più vari, valori più bassi sono più coerenti. (predefinito: 0.7) | FLOAT | Sì | 0.0 a 1.0 |
| `top_p` | Diversità tramite campionamento nucleus. (predefinito: 0.7) | FLOAT | Sì | 0.01 a 1.0 |
| `speed` | Velocità di eloquio. 1.0 è normale, <1.0 più lenta, >1.0 più veloce. (predefinito: 1.0) | FLOAT | Sì | 0.5 a 2.0 |
| `volume` | Regolazione del volume in decibel. 0 non apporta modifiche. (predefinito: 0.0) | FLOAT | Sì | -10.0 a 10.0 |
| `normalize` | Normalizza numeri e testo per inglese e cinese, migliorando la stabilità per numeri e date. (predefinito: true) | BOOLEAN | Sì | true / false |

### Input di s1

Questi input compaiono quando è selezionato il modello s1.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `voice` | Voce per la sintesi. Lascia non collegato per una voce casuale. | FISHAUDIO_VOICE | No | Voce singola opzionale |
| `temperature` | Espressività. Valori più alti sono più vari, valori più bassi sono più coerenti. (predefinito: 0.7) | FLOAT | Sì | 0.0 a 1.0 |
| `top_p` | Diversità tramite campionamento nucleus. (predefinito: 0.7) | FLOAT | Sì | 0.01 a 1.0 |
| `speed` | Velocità di eloquio. 1.0 è normale, <1.0 più lenta, >1.0 più veloce. (predefinito: 1.0) | FLOAT | Sì | 0.5 a 2.0 |
| `volume` | Regolazione del volume in decibel. 0 non apporta modifiche. (predefinito: 0.0) | FLOAT | Sì | -10.0 a 10.0 |
| `normalize` | Normalizza numeri e testo per inglese e cinese, migliorando la stabilità per numeri e date. (predefinito: true) | BOOLEAN | Sì | true / false |

**Nota:** L'input `text` non deve essere vuoto. I tag degli interlocutori (@Voice1, @Voice2, ecc.) non distinguono maiuscole e minuscole e devono fare riferimento a una voce collegata; contrassegnare una voce non collegata genera un errore. Quando sono collegate due o più voci, il testo deve fare riferimento a ogni voce collegata almeno una volta, altrimenti il nodo segnala i tag mancanti. Su s3-pro, lasciare vuote le voci usa la voce predefinita, 1 voce usa solo quella voce, e 2 o più voci abilitano il dialogo multi-interlocutore. Su drama-3 e s2.1-pro, collegare 0 voci usa una voce casuale, 1 voce usa solo quella voce, e 2 o più voci abilitano il dialogo multi-interlocutore. Su s1, viene usata una singola voce opzionale e lasciarla non collegata usa una voce casuale. Le indicazioni possono essere inserite nel testo: [happy] e [whispering] su s2.1-pro, (happy) su s1, e [directions] in linguaggio naturale e tag di parola `<whisper>...</whisper>` su s3-pro e drama-3. I tag di parlante devono aprire il testo o seguire uno spazio, e devono essere seguiti da un carattere non di parola (spazio, punteggiatura o simbolo) o dalla fine del testo; una lettera o un trattino basso subito dopo il numero annulla il tag, mentre un'altra cifra allunga il numero (`@Voice12` indica la voce 12); @Voice1 corrisponde alla prima voce connessa, @Voice2 alla seconda, e così via.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `audio` | Il parlato generato come file audio. | AUDIO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/FishAudioTextToSpeech/it.md)

---
**Source fingerprint (SHA-256):** `2974c3ccf8a9cabe22886cfd5c16474f5fc680dfb52a6b2e8a79e5d719812ca7`
