# Ripetizione senza giunzioni

Fa sì che il modello generi immagini che si affiancano senza soluzione di continuità avvolgendo l'attenzione attorno ai bordi dell'immagine. Abbinarlo a Seamless Tiling (VAE) in modo che anche la decodifica avvolga i bordi.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `modello` | Modello da sottoporre a patch. | MODEL | Sì | - |
| `tile_x` | Avvolge l'attenzione attraverso i bordi sinistro e destro (predefinito: True). | BOOLEAN | Sì | True / False |
| `tile_y` | Avvolge l'attenzione attraverso i bordi superiore e inferiore (predefinito: True). | BOOLEAN | Sì | True / False |

**Nota:** i modelli supportati sono Flux.1, Flux.3, Krea 2, Qwen Image e Qwen Image Edit, Qwen Image 2.1, Z-Image, Ideogram 4 e 4.6, MOSS-Image, MiniMax H3 (ogni frame video viene avvolto) e MiniMax H3 Image. Con entrambi `tile_x` e `tile_y` disattivati, la patch non fa nulla.

## Output

| Nome dell'output | Descrizione | Tipo di dato |
|------------------|-------------|--------------|
| `model` | Il modello sottoposto a patch con avvolgimento dei bordi abilitato. | MODEL |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/SeamlessTiling/it.md)

---
**Source fingerprint (SHA-256):** `95def701c14f4575da917f0e869bea1a679e05af08720f44d171d7bc86de336b`
