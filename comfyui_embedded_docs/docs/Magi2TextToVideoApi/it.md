# MAGI-2 da testo a video

Genera un video da un prompt testuale con il modello MAGI-2. Il nodo invia il prompt e le impostazioni selezionate all'API MAGI e restituisce un video 1080p da 4 a 30 secondi con audio nativo quando `generate_audio` è attivo. Il risultato varia tra un'esecuzione e l'altra anche quando il seed è invariato.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `prompt` | Descrizione testuale del video da generare. Deve contenere almeno un carattere diverso da spazio. Predefinito: vuoto. | STRING | Sì | Testo multiriga, fino a 15.000 caratteri |
| `durata` | Durata del video di output in secondi. Predefinito: 5. | INT | Sì | 4 a 30 secondi (passo 1) |
| `aspect_ratio` | Rapporto d'aspetto del video di output. Predefinito: 16:9. | COMBO | Sì | "16:9"<br>"9:16"<br>"1:1"<br>"4:3"<br>"3:4"<br>"21:9" |
| `risoluzione` | Risoluzione del video di output. | COMBO | Sì | "1080p" |
| `generate_audio` | Indica se il video di output contiene una traccia audio nativa. Predefinito: true. | BOOLEAN | Sì | true<br>false |
| `seed` | Seed utilizzato per la generazione. Modificare il seed riesegue il nodo; i risultati di MAGI-2 variano anche con lo stesso seed. Predefinito: 42. | INT | Sì | 0 a 4294967295 |

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `video` | Il file video generato. Include una traccia audio quando `generate_audio` è abilitato. | VIDEO |

**Vincoli:**

- Il prompt è obbligatorio; un prompt vuoto o composto solo da spazi viene rifiutato.
- `durata` accetta solo secondi interi, da 4 a 30.

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Magi2TextToVideoApi/it.md)

---
**Source fingerprint (SHA-256):** `02ac46f508842236ee20904b31cd9fdf665fac9a14eb2bc0a7245170f5f71157`
