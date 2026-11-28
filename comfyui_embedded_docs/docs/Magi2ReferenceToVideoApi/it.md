# MAGI-2 da riferimento a video

Genera un video da un prompt testuale e da immagini, video o audio di riferimento con il modello MAGI-2. I media di riferimento mantengono coerenti personaggi, luoghi, movimenti di camera o voci, e vengono indicati nel prompt come @Image1, @Video1 e @Audio1. Il nodo carica i riferimenti, invia la richiesta all'API MAGI e restituisce un video a 1080p da 4 a 30 secondi con audio nativo quando `generate_audio` è attivo. È necessario collegare almeno un input di riferimento.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Descrizione testuale del video. Fare riferimento ai riferimenti collegati come @Image1, @Video1 e @Audio1, numerati per tipo nell'ordine di input; ogni immagine di un batch viene conteggiata. Deve contenere almeno un carattere non di spaziatura. Predefinito: vuoto. | STRING | Sì | Testo multiriga, fino a 15.000 caratteri |
| `reference_images` | Slot espandibile: collega fino a 10 immagini di riferimento. Ogni slot contiene un'immagine e ogni immagine di un batch viene conteggiata ai fini del limite. | IMAGE | No | 0 a 10 immagini |
| `reference_videos` | Slot espandibile: collega fino a 5 video di riferimento. Le clip più lunghe di 30 s vengono ritagliate ai primi 30 s e ciascun tipo viene limitato a 30 s in totale; ciascun video deve durare almeno 2 s. | VIDEO | No | 0 a 5 video |
| `reference_audios` | Slot espandibile: collega fino a 5 clip audio di riferimento. Le clip più lunghe di 30 s vengono ritagliate ai primi 30 s e ciascun tipo viene limitato a 30 s in totale; l'audio più breve di 2 s viene riempito con silenzio. | AUDIO | No | 0 a 5 clip audio |
| `durata` | Durata del video di output in secondi. Predefinito: 5. | INT | Sì | 4 a 30 secondi (passo 1) |
| `aspect_ratio` | Rapporto d'aspetto del video di output. Predefinito: 16:9. | COMBO | Sì | "16:9"<br>"9:16"<br>"1:1"<br>"4:3"<br>"3:4"<br>"21:9" |
| `risoluzione` | Risoluzione del video di output. | COMBO | Sì | "1080p" |
| `generate_audio` | Indica se il video di output contiene una traccia audio nativa. Predefinito: true. | BOOLEAN | Sì | true<br>false |
| `seed` | Seed utilizzato per la generazione. Modificare il seed riesegue il nodo; i risultati di MAGI-2 variano anche con lo stesso seed. Predefinito: 42. | INT | Sì | 0 a 4294967295 |

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|-----------|
| `video` | Il file video generato. Include una traccia audio quando `generate_audio` è abilitato. | VIDEO |

**Vincoli:**

- Collega almeno un input di immagine, video o audio di riferimento; il nodo fallisce quando tutti e tre gli slot di riferimento sono vuoti.
- Il prompt è obbligatorio; un prompt vuoto o composto solo da spazi bianchi viene rifiutato.
- Al massimo 10 immagini di riferimento in totale, conteggiando ogni immagine di ogni batch.
- Ciascun video di riferimento deve durare almeno 2 s. Le clip più lunghe di 30 s vengono ritagliate ai primi 30 s e la durata totale di ciascun tipo di riferimento è limitata a 30 s. Quando i riferimenti vengono ritagliati, viene considerata la parte iniziale della clip.
- L'audio di riferimento più breve di 2 s viene riempito con silenzio. I video di riferimento più grandi di 200 MB vengono ridimensionati prima del caricamento a un budget di 1920×1080 pixel (2.073.600 pixel) mantenendo le proporzioni.

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Magi2ReferenceToVideoApi/it.md)

---
**Source fingerprint (SHA-256):** `b9bb733691c459cca647b8ffdbe089481a2be5f4ff33610ad4327f61fea98d7f`
