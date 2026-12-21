# Ripetizione senza giunzioni (VAE)

Fa sì che il VAE codifichi e decodifichi con i bordi dell'immagine avvolti, in modo che le immagini in tiling non presentino cuciture. Usalo insieme a Seamless Tiling, che applica la patch al modello nello stesso modo.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `vae` | VAE su cui applicare la patch. | VAE | Sì | - |
| `tile_x` | Avvolge i bordi sinistro e destro (predefinito: True). | BOOLEAN | Sì | True / False |
| `tile_y` | Avvolge i bordi superiore e inferiore (predefinito: True). | BOOLEAN | Sì | True / False |

**Nota:** Imposta entrambe le opzioni su false quando l'immagine non deve essere sottoposta a tiling, in modo che i suoi bordi opposti non si fondano tra loro.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `vae` | Il VAE con patch e avvolgimento dei bordi abilitato. | VAE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/SeamlessTilingVAE/it.md)

---
**Source fingerprint (SHA-256):** `bfbdf592d3f211b00dbbbef603765e74b158d8a6d4ddfea2137aeb86747fdf8c`
