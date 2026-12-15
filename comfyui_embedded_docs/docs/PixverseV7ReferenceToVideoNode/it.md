# PixVerse V7 Reference to Video

Genera un video di massimo 60 secondi a partire da immagini, video e audio di riferimento con PixVerse V7. Assegna un nome ai riferimenti nel prompt, ad esempio '@Image1 balla come @Video1 a ritmo di @Audio1'. Collega almeno un riferimento; il nodo attende che PixVerse completi l'elaborazione e restituisce il video finito.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `model` | Impostazioni del modello e della generazione. | DYNAMIC_COMBO | Sì | `"PixVerse V7"` |

### Input di PixVerse V7

Questi input vengono visualizzati quando `model` è impostato su `"PixVerse V7"`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `images` | Immagini di riferimento per personaggi, prodotti, scene o stile, denominate @Image1, @Image2, ... nel prompt. | AUTOGROW | No | 0 a 30 immagini |
| `videos` | Video di riferimento per movimento, movimento della camera o contenuti da modificare, denominati @Video1, @Video2, ... nel prompt. Almeno 3 secondi ciascuno e al massimo 30 secondi in totale. La loro durata viene fatturata in aggiunta all'output. | AUTOGROW | No | 0 a 5 video |
| `audios` | Audio di riferimento per voci, musica o ritmo, denominati @Audio1, @Audio2, ... nel prompt. Almeno 3 secondi ciascuno e al massimo 30 secondi in totale. | AUTOGROW | No | 0 a 5 file audio |
| `prompt` | Prompt che descrive come utilizzare i riferimenti, denominati @Image1, @Video1, @Audio1. Facoltativo quando è collegato solo l'audio. Predefinito: stringa vuota. | STRING | Sì | 0 a 20000 caratteri |
| `aspect_ratio` | Rapporto d'aspetto dell'output. `auto` richiede un'immagine o un video di riferimento. | COMBO | Sì | `"16:9"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"9:16"`<br>`"2:3"`<br>`"3:2"`<br>`"21:9"`<br>`"auto"` |
| `quality` | Risoluzione dell'output. La dimensione esatta del frame dipende dal rapporto d'aspetto, ad es. 480p è 854x480 a 16:9 e 640x640 a 1:1. Predefinito: `"720p"`. | COMBO | Sì | `"480p"`<br>`"720p"`<br>`"1080p"`<br>`"2k"` |
| `duration_seconds` | Durata del video generato in secondi. Predefinito: 5. | INT | Sì | 3 a 60 |
| `generate_audio` | Genera una traccia audio nativa insieme al video. Predefinito: True. | BOOLEAN | Sì | True<br>False |
| `seed` | Il seed controlla se il nodo deve rieseguire; i risultati sono non deterministici indipendentemente dal seed. Predefinito: 42. | INT | Sì | 0 a 2147483647 |

**Vincoli e comportamento:**

* Collega almeno un'immagine, un video o un audio di riferimento.
* `aspect_ratio` `"auto"` richiede un'immagine o un video di riferimento collegati; con solo audio, scegli un rapporto d'aspetto fisso.
* Il prompt è obbligatorio a meno che sia collegato solo l'audio ed è limitato a 20000 caratteri.
* Ogni video di riferimento e ogni clip audio di riferimento devono durare almeno 3 secondi e i video collegati possono totalizzare al massimo 30 secondi (lo stesso limite si applica alle clip audio).
* I video di riferimento vengono convertiti in MP4 (H.264); un video di dimensioni superiori a 50 MB genera un errore e i video con il lato lungo superiore a 3836 pixel vengono ridimensionati verso il basso.
* I riferimenti vengono indicati come @Image1, @Video1, @Audio1 e così via; il riferimento a un elemento non collegato genera un errore.
* Il nodo attende che PixVerse termini la generazione del video e poi lo scarica. La richiesta fallisce con un errore quando PixVerse sta già eseguendo il numero massimo di generazioni simultanee, l'account del provider ha esaurito i crediti o la moderazione dei contenuti rifiuta il prompt.

## Output

| Nome dell'output | Descrizione | Tipo di dati |
|------------------|-------------|--------------|
| `VIDEO` | Il video generato. Include una traccia audio nativa quando `generate_audio` è abilitato. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/PixverseV7ReferenceToVideoNode/it.md)

---
**Source fingerprint (SHA-256):** `a8475c8824059703f8abb4d1b957118b3d4464ced47f74f72254a8cc601e1f25`
