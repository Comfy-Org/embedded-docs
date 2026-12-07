# LTX Video Compositing

LTX Video Compositing è un nodo API che integra nella ripresa un elemento incollato sopra il girato. Colleghi il composito approssimativo, in cui l'elemento è già posizionato sopra il girato, e LTX adatta luce e colore dell'elemento alla ripresa, ammorbidisce i bordi e aggiunge ombre di contatto e riflessi. L'output conserva frequenza dei fotogrammi, numero di fotogrammi e audio del video di input; le dimensioni restano quelle dell'input, tranne che una larghezza o un'altezza dispari viene completata di un pixel.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `video` | Il composito approssimativo: l'elemento già posizionato sopra il girato. Deve essere eseguito a 20 a 60 fotogrammi al secondo, durare al massimo 20 secondi e avere dimensioni minime di 448x256 e massime di 3840x2176 in qualsiasi orientamento. | VIDEO | Sì | — |
| `prompt` | Descrivi l'inquadratura finale: l'elemento incollato e dove si trova, da dove proviene la luce e le ombre o i riflessi desiderati. Indicare un altro oggetto o una posizione fa sì che LTX ne aggiunga uno. Lascia vuoto per consentire a LTX di mantenere il composito vicino all'input. (predefinito: vuoto) | STRING | Sì | Fino a 5000 caratteri |
| `seed` | Il seed determina se il nodo deve essere rieseguito; i risultati sono non deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 4294967295 |

**Nota:** Il limite di fotogrammi dipende dall'area in pixel del video di input: fino a 921.600 pixel (1280x720) sono consentiti 1689 fotogrammi, fino a 2.073.600 pixel (1920x1080) 761 fotogrammi, fino a 3.686.400 pixel (2560x1440) 417 fotogrammi e oltre 185 fotogrammi. Taglia o riadatta la velocità dei clip più lunghi prima di collegarli. Il `prompt` può restare vuoto; in quel caso LTX si basa solo sul composito.

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|-----------|
| `video` | Il video composito restituito dall'API LTX. La frequenza e il numero di fotogrammi corrispondono all'input e l'audio viene mantenuto; se la larghezza o l'altezza è dispari, l'API aggiunge un pixel per renderla pari. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/LtxApiVideoCompositing/it.md)

---
**Source fingerprint (SHA-256):** `5989f4b297d2691e30d0adb80e304da9a14f0136760e422eb12c4ffef5fdf133`
