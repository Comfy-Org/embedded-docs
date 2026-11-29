# MAGI-2 da immagine a video

Anima un primo fotogramma, oppure si sposta da un primo fotogramma a un ultimo fotogramma, con il modello MAGI-2. Il nodo carica i fotogrammi, invia il prompt e le impostazioni all'API MAGI e restituisce un video 1080p da 4 a 30 secondi con audio nativo quando `generate_audio` è attivo. Il risultato varia tra un'esecuzione e l'altra anche quando il seed rimane invariato.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `first_frame` | Immagine utilizzata come primo fotogramma del video. | IMAGE | Sì | - |
| `prompt` | Descrizione testuale del movimento e del contenuto del video. Deve contenere almeno un carattere non di spazio. Predefinito: vuoto. | STRING | Sì | Testo multiriga, fino a 15.000 caratteri |
| `durata` | Durata del video di output in secondi. Predefinito: 5. | INT | Sì | 4 a 30 secondi (passo 1) |
| `aspect_ratio` | Rapporto d'aspetto del video di output. Con "auto", viene utilizzato il rapporto più vicino al primo fotogramma e MAGI-2 estende i fotogrammi a tale rapporto. Predefinito: auto. | COMBO | Sì | "auto"<br>"16:9"<br>"9:16"<br>"1:1"<br>"4:3"<br>"3:4"<br>"21:9" |
| `risoluzione` | Risoluzione del video di output. | COMBO | Sì | "1080p" |
| `generate_audio` | Indica se il video di output contiene una traccia audio nativa. Predefinito: true. | BOOLEAN | Sì | true<br>false |
| `seed` | Seed utilizzato per la generazione. La modifica del seed riesegue il nodo; i risultati di MAGI-2 variano anche con lo stesso seed. Predefinito: 42. | INT | Sì | 0 a 4294967295 |
| `last_frame` | Immagine utilizzata come ultimo fotogramma del video. Lasciala non collegata per generare solo dal primo fotogramma. | IMAGE | No | - |

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `video` | Il file video generato. Include una traccia audio quando `generate_audio` è abilitato. | VIDEO |

**Vincoli:**

- Il prompt è obbligatorio; un prompt vuoto o composto solo da spazi viene rifiutato.
- `durata` accetta solo secondi interi, da 4 a 30.
- Con `aspect_ratio` impostato su "auto", i fotogrammi vengono estesi al rapporto più vicino a quello del primo fotogramma.

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Magi2ImageToVideoApi/it.md)

---
**Source fingerprint (SHA-256):** `249b7ddca0219f1ecb2fcab23d54926b0c2ba1b1e6b315b2c3043b3de8d23da6`
