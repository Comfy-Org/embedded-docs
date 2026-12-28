# Codifica codici audio ACE Music Flash per YuE2

Il nodo YuE2 Encode ACE Music Flash Audio Codes codifica i codici audio prodotti da ACE Music Flash Generate Music con l'encoder di testo YuE2. Tokenizza lo stile e il testo insieme a questi codici audio e restituisce il condizionamento YuE2 e la durata in secondi, che si collega a Empty YuE2 Latent Audio.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `clip` | CLIP dal checkpoint YuE2. | CLIP | Sì | N/D |
| `condizionamento` | Condizionamento da ACE Music Flash Generate Music. | CONDITIONING | Sì | N/D |
| `stile` | Descrizione testuale dello stile musicale. Supporta più righe e prompt dinamici. | STRING | Sì | Testo multiriga |
| `testo` | Il testo da codificare. Supporta più righe e prompt dinamici. | STRING | Sì | Testo multiriga |

**Nota:** l'input `conditioning` deve contenere esattamente una sequenza di codici audio da ACE Music Flash Generate Music e il CLIP deve provenire da un checkpoint YuE2; in caso contrario il nodo genera un errore.

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|--------------|
| `CONDITIONING` | Condizionamento YuE2 costruito dallo stile, dal testo e dai codici audio di input. | CONDITIONING |
| `secondi` | Durata della musica codificata in secondi. Collegalo a Empty YuE2 Latent Audio. | FLOAT |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/YuE2EncodeAceMusicFlashAudioCodes/it.md)

---
**Source fingerprint (SHA-256):** `cc0eef8a124e1c62db156bdc9a1434763b034de77e1671e909615aa12d82d8a8`
