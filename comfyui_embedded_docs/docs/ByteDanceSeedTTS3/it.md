# ByteDance Seed TTS 3.0

Il nodo ByteDance Seed TTS 3.0 converte il testo in parlato con il servizio ByteDance Seed TTS 3.0. Offre 538 voci in grado di parlare 119 lingue e dialetti e restituisce il parlato generato insieme ai sottotitoli SRT. I tag di direzione scritti tra parentesi quadre, come [laughs] o [whispering], modificano il modo in cui vengono pronunciate le parole che li seguono.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|-----------|----------|-------|
| `testo` | Il testo da pronunciare, fino a 10.000 caratteri. I tag di direzione tra parentesi quadre come `[excited]`, `[whispering]`, `[laughs]` o `[sighs]` modificano la resa delle parole che li seguono e non vengono mai letti ad alta voce. (predefinito: "[happy] Welcome to ComfyUI! [laughs] Let's make something amazing together today.") | STRING | Sì | Fino a 10.000 caratteri |
| `voce` | La voce che legge il testo. Ogni voce può parlare tutte le lingue. (predefinito: "Ryan (Male, English, American)") | COMBO | Sì | 538 voci integrate |
| `lingua` | Imposta l'accento o il dialetto del parlato; non traduce il testo. "auto" rileva la lingua dal testo. (predefinito: "auto") | COMBO | Sì | "auto"<br>119 lingue e dialetti |
| `velocità` | Moltiplicatore della velocità di pronuncia. (predefinito: 1.0) | FLOAT | Sì | 0.5 a 2.0 (passo 0.05) |
| `volume` | Moltiplicatore del volume di uscita. (predefinito: 1.0) | FLOAT | Sì | 0.5 a 2.0 (passo 0.05) |
| `tono` | Spostamento dell'intonazione in semitoni. (predefinito: 0) | INT | Sì | -12 a 12 |
| `markdown_filter` | Rimuove la sintassi Markdown come # e ** affinché non venga letta ad alta voce. (predefinito: true) | BOOLEAN | Sì | True<br>False |
| `seed` | Il seed controlla se il nodo deve essere rieseguito; i risultati non sono deterministici indipendentemente dal seed. (predefinito: 42) | INT | Sì | 0 a 2147483647 |

**Nota:** Il testo deve contenere qualcosa da pronunciare al di fuori dei tag. Un testo composto solo da tag genera un errore e un testo più lungo di 10.000 caratteri viene rifiutato prima dell'invio della richiesta. Il parlato viene restituito come audio MP3 a 24 kHz. I sottotitoli usano il formato SRT con un sottotitolo per frase; sono vuoti per le lingue per cui il servizio non fornisce sottotitoli e vengono scartati quando i tempi restituiti terminano più di cinque secondi prima della fine dell'audio; con uno scarto minore resta un SRT che copre solo la parte temporizzata. Se il servizio si interrompe prima della fine del testo, il nodo genera un errore chiedendo di suddividere il testo in parti più brevi. Il prezzo visualizzato si basa sul numero di caratteri in `text`.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|-----------|
| `audio` | Il parlato generato. | AUDIO |
| `subtitles` | Sottotitoli SRT con un sottotitolo per frase, oppure una stringa vuota quando non sono disponibili sottotitoli. | STRING |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeedTTS3/it.md)

---
**Source fingerprint (SHA-256):** `3b06d701ffcf0f93ef329773c57713a7e5827e687fa88861549314e492db8ecf`
