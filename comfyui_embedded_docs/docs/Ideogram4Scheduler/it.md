# Ideogram 4 Scheduler

Il nodo Ideogram 4 Scheduler genera una sequenza di valori sigma (livelli di rumore) per il processo di campionamento della diffusione, basata sulla schedulazione di riferimento di Ideogram 4. Crea una schedulazione del rumore personalizzata che si adatta alle dimensioni dell'immagine e consente una messa a punto tramite parametri statistici.

## Input

| Parametro | Descrizione | Tipo di dato | Obbligatorio | Intervallo |
|-----------|-------------|--------------|--------------|------------|
| `passi` | Il numero di passaggi di campionamento per cui generare la schedulazione (predefinito: 20). L'output contiene `steps + 1` valori sigma. Usare 12 per Ideogram 4.6. | INT | Sì | 1 a 200 |
| `larghezza` | La larghezza dell'immagine in pixel (predefinito: 1024). La risoluzione rispetto a un riferimento 512×512 sposta la schedulazione del rumore. | INT | Sì | 256 a 8192 (passo: 16) |
| `altezza` | L'altezza dell'immagine in pixel (predefinito: 1024). La risoluzione rispetto a un riferimento 512×512 sposta la schedulazione del rumore. | INT | Sì | 256 a 8192 (passo: 16) |
| `mu` | Il parametro media per la distribuzione logit-normale, che controlla il livello centrale di rumore (predefinito: 0.0). Usare 1.25 per Ideogram 4.6. | FLOAT | Sì | -10.0 a 10.0 (passo: 0.05) |
| `std` | Il parametro deviazione standard per la distribuzione logit-normale, che controlla l'ampiezza dei livelli di rumore (predefinito: 1.75). Usare 2.25 per Ideogram 4.6. | FLOAT | Sì | 0.1 a 5.0 (passo: 0.05) |
| `alpha` | Spostamento di risoluzione della media della schedulazione, applicato come `mu + alpha * log((width × height) / (512 × 512))` (predefinito: 0.5). Usare 0.25 per Ideogram 4.6. | FLOAT | No | 0.0 a 2.0 (passo: 0.05) |

Nota: la schedulazione deriva da una distribuzione logit-normale sul tempo di riferimento. Il termine di risoluzione pari a `alpha * log((width × height) / (512 × 512))` viene aggiunto a `mu`, quindi immagini più grandi o più piccole spostano la schedulazione rispetto a un riferimento 512×512 allo stesso valore di `mu`; con `alpha` a 0 il termine è zero per ogni dimensione dell'immagine. Ideogram 4 è la schedulazione di riferimento; per Ideogram 4.6 usare `steps` 12, `mu` 1.25, `std` 2.25 e `alpha` 0.25.

## Output

| Nome output | Descrizione | Tipo di dato |
|-------------|-------------|--------------|
| `SIGMAS` | Un tensore di valori sigma che rappresenta la schedulazione del rumore, con lunghezza pari a `steps + 1`. I valori scendono da rumore alto a rumore basso, con il valore finale impostato a 0.0 per un denoising completo. | SIGMAS |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram4Scheduler/it.md)

---
**Source fingerprint (SHA-256):** `6a1a770ca8c23c5ac2e01c88a64d677a7fe127e57a24de9edf4853318efa8c51`
