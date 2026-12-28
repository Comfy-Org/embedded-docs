# Pruna P-Video-2 Pro Lipsync

Sincronizza il labiale di una persona in un video con un nuovo parlato utilizzando Pruna P-Video-2 Pro Lipsync. Il parlato diventa la traccia audio e l'output viene renderizzato a 24 fps.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `video` | Video con un volto visibile, della durata di almeno 1 secondo e fino a 200 MB in formato H.264 MP4. In presenza di più volti, ne viene sincronizzato solo uno. L'output è al massimo a 1080p. | VIDEO | Sì | Almeno 1 secondo; fino a 200 MB come H.264 MP4 |
| `audio` | Nuovo parlato, della durata di almeno 1 secondo. L'output dura quanto il più breve tra video e audio; almeno uno dei due deve durare 60 secondi o meno. | AUDIO | Sì | Almeno 1 secondo |
| `seed` | Seed per la generazione (predefinito: 42). Lo stesso seed ripete il risultato. | INT | Sì | 0 a 2147483647<br>Passo: 1 |

**Note:**

- Il video deve mostrare un volto visibile e durare almeno 1 secondo; l'audio deve durare almeno 1 secondo.
- L'output dura quanto il più breve tra video e audio, quindi almeno uno dei due deve durare 60 secondi o meno, altrimenti il nodo genera un errore.
- Il video può essere al massimo di 200 MB in formato H.264 MP4 e l'output è al massimo a 1080p.

## Output

| Nome output | Descrizione | Tipo di dati |
| --- | --- | --- |
| `video` | Il video con il nuovo parlato sincronizzato con il labiale. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/PrunaLipsyncNode/it.md)

---
**Source fingerprint (SHA-256):** `1869a471b1e7bff76e47850f73831b6e14c1f08c4ddcac5665d834d381040734`
