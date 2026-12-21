# LTX Video AlphaGen

Estrae una matte alfa in scala di grigi (il bianco è il primo piano) che corrisponde al video di input fotogramma per fotogramma. Le maschere opzionali selezionano il soggetto a cui applicare la matte. Passa la matte a Get Video Components e Image To Mask per convertirla in una maschera. L'audio non viene conservato.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `video` | Video da ritagliare. Al massimo 3840x2160 in entrambi gli orientamenti, con un lato corto di almeno 480 pixel. Fino a 3072 fotogrammi a 1080p, 2800 fotogrammi a 1440p e 720 fotogrammi a 4K. | VIDEO | Sì | - |
| `seme` | Controlla se il nodo viene rieseguito; i risultati non sono deterministici indipendentemente dal seed. Predefinito: 42. | INT | No | 0 a 4294967295 |
| `mask_count` | Quante maschere del soggetto inviare. Con 0, LTX applica la matte al soggetto principale. Inizia con una maschera sul fotogramma 0; più maschere distribuite lungo la clip mantengono tracciato un soggetto veloce. Predefinito: `"0"`. | DYNAMIC_COMBO | No | `"0"`<br>`"1"`<br>`"2"`<br>`"3"`<br>`"4"`<br>`"5"` |

### Input di maschera

Questi input compaiono una volta per maschera, denominati `mask_1` / `frame_1` fino a `mask_N` / `frame_N` per il numero selezionato.

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `mask_N` | Una maschera approssimativa disegnata su un fotogramma del video: bianco sul soggetto da mantenere, nero sul resto. Usa bianco e nero puri; le aree grigie contaminano la matte. | MASK | Sì | - |
| `frame_N` | Il fotogramma del video su cui è stata disegnata questa maschera, contato da 0, come nell'input `batch_index` di Get Image from Batch. (predefinito: 0) | INT | Sì | 0 a 3071 |

**Nota:** Due maschere non possono usare lo stesso fotogramma e ogni fotogramma deve esistere nel video. Una maschera il cui rapporto d'aspetto differisce da quello del video per più dell'1% circa viene ridimensionata alle dimensioni del video prima del caricamento.

## Output

| Nome output | Descrizione | Tipo di dato |
| --- | --- | --- |
| `mascherino` | La matte alfa come video, un fotogramma per ogni fotogramma di input e senza audio. | VIDEO |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/LtxApiVideoAlphaGen/it.md)

---
**Source fingerprint (SHA-256):** `7d1fadd036a6e68aa2555d9f9f69591836879172bbb12b59759b230fea4ba62e`
