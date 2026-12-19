# Sposta immagine

Sposta un'immagine con ripristino ai bordi (wrap-around) e, facoltativamente, la ripete in una griglia per verificare se una texture si ripete senza soluzione di continuità. Il contenuto che esce da un bordo rientra dal bordo opposto.

## Input

### Input comuni

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `image` | Immagine da spostare. | IMAGE | Sì | Immagine singola |
| `unit` | Offset come percentuale della dimensione dell'immagine o in pixel. La selezione di un'unità mostra i relativi input `offset_x` e `offset_y`. | DYNAMIC_COMBO | Sì | `"percent"`<br>`"pixels"` |
| `repeat_x` | Numero di copie affiancate orizzontalmente (predefinito: 1). | INT | Sì | 1 a 16 |
| `repeat_y` | Numero di copie impilate dall'alto verso il basso (predefinito: 1). | INT | Sì | 1 a 16 |

### Input in percentuale

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `offset_x` | Spostamento orizzontale come percentuale della larghezza dell'immagine (predefinito: 50.0). Arrotondato a pixel interi al momento dell'applicazione. | FLOAT | Sì | -100.0 a 100.0 (passo 1.0) |
| `offset_y` | Spostamento verticale come percentuale dell'altezza dell'immagine (predefinito: 50.0). Arrotondato a pixel interi al momento dell'applicazione. | FLOAT | Sì | -100.0 a 100.0 (passo 1.0) |

### Input in pixel

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `offset_x` | Spostamento orizzontale in pixel (predefinito: 0). | INT | Sì | -16384 a 16384 |
| `offset_y` | Spostamento verticale in pixel (predefinito: 0). | INT | Sì | -16384 a 16384 |

**Nota:** Un offset del 50 percento sposta i bordi dell'immagine al centro dell'inquadratura, il metodo consueto per cercare cuciture. Impostare `repeat_x` e `repeat_y` a valori maggiori di 1 per visualizzare più tasselli contemporaneamente.

## Output

| Nome output | Descrizione | Tipo di dati |
|-------------|-------------|--------------|
| `image` | L'immagine spostata, ripetuta `repeat_x` volte in orizzontale e `repeat_y` volte in verticale. | IMAGE |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ImageOffset/it.md)

---
**Source fingerprint (SHA-256):** `36a6178f329b0dee377e23e2cda7df69483e90a95b1c9b33fb8a9c891d9be8af`
