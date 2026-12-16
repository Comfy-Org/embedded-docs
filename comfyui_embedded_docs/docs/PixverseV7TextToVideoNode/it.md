# PixVerse V7 Text to Video

Genera un video fino a 60 secondi da un prompt testuale con PixVerse V7, facoltativamente con audio nativo. Invia il prompt insieme al rapporto d'aspetto, alla qualità, alla durata e alle impostazioni audio scelte; il nodo attende che PixVerse completi l'operazione e restituisce il video finito.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `model` | Impostazioni del modello e di generazione. | DYNAMIC_COMBO | Sì | `"PixVerse V7"` |

### Input di PixVerse V7

Questi input compaiono quando `model` è impostato su `"PixVerse V7"`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `prompt` | Prompt per la generazione del video. Timestamp come [0s-3s] collocano azioni e tagli sulla timeline. Predefinito: stringa vuota. | STRING | Sì | 1 a 20000 caratteri |
| `aspect_ratio` | Rapporto d'aspetto dell'output. | COMBO | Sì | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"2:3"`<br>`"3:2"`<br>`"21:9"` |
| `quality` | Risoluzione dell'output. Le dimensioni esatte del fotogramma dipendono dal rapporto d'aspetto, ad es. 480p è 854x480 a 16:9 e 640x640 a 1:1. Predefinito: `"720p"`. | COMBO | Sì | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"2k"` |
| `duration_seconds` | Durata del video generato in secondi. Predefinito: 5. | INT | Sì | 3 a 60 |
| `generate_audio` | Genera una traccia audio nativa insieme al video. Predefinito: True. | BOOLEAN | Sì | True<br>False |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. Predefinito: 42. | INT | Sì | 0 a 2147483647 |

**Vincoli e comportamento:**

* Il `prompt` non deve essere vuoto dopo aver rimosso gli spazi iniziali e finali ed è limitato a 20000 caratteri.
* Il nodo attende che PixVerse completi la generazione del video e poi lo scarica. La richiesta fallisce con un errore quando PixVerse sta già eseguendo il numero massimo di generazioni simultanee, l'account del provider ha esaurito i crediti o la moderazione dei contenuti rifiuta il prompt.

## Output

| Nome dell'output | Descrizione | Tipo di dati |
|------------------|-------------|--------------|
| `VIDEO` | Il video generato. Include una traccia audio nativa quando `generate_audio` è abilitato. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/PixverseV7TextToVideoNode/it.md)

---
**Source fingerprint (SHA-256):** `a2296cae9911ac83f454e91bd3f157e13ea7dc605cf247b4ea8cf26242af2e88`
