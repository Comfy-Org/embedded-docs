# Crea orbita della fotocamera

Crea una rig di camere attorno al target della prima camera: una rotazione orizzontale per impostazione predefinita, un'escursione inclinata quando `pitch` è impostato e, facoltativamente, viste direttamente verso il basso e verso l'alto. Collega una mesh invece di una camera per orbitare attorno a una camera frontale che la inquadra. Render Mesh esegue il rendering di un'immagine per ciascuna camera e Bake Texture From Views le proietta di nuovo sulla mesh.

## Input

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `camera_info` | Prima camera dell'orbita. Un elenco di camere crea un'orbita per ogni camera in esso contenuta. Una mesh parte da una camera frontale che la inquadra. | LOAD3D_CAMERA / MESH | Sì | - |
| `conteggio` | Camere distribuite uniformemente lungo l'escursione. Predefinito: 4. | INT | Sì | 1 a 64 |
| `imbardata` | Rotazione totale attorno al target, nella direzione di yaw di Create Camera Info. I giri completi si fermano un passo prima della prima camera; le altre escursioni terminano sull'ultima camera. Predefinito: 360.0. | FLOAT | Sì | -720.0 a 720.0 (passo 1.0) |
| `beccheggio` | Inclinazione totale sopra il target, positiva verso l'alto come il pitch di Create Camera Info; oltre 90 le camere passano sopra la sommità. I giri completi formano un ciclo come `yaw`. Predefinito: 0.0. | FLOAT | Sì | -720.0 a 720.0 (passo 1.0) |
| `poli` | Viste rivolte direttamente verso il basso e/o verso l'alto rispetto al target, aggiunte dopo l'orbita. Il lato superiore della loro immagine punta in direzione opposta alla camera di input. Predefinito: `"none"`. | DYNAMIC_COMBO | Sì | `"none"`<br>`"top"`<br>`"bottom"`<br>`"top and bottom"`<br>`"tilted top and bottom"` |
| `start_yaw` | Rotazione dalla camera di input alla prima camera dell'orbita, nella direzione di yaw di Create Camera Info. Predefinito: 0.0. | FLOAT | No | -360.0 a 360.0 (passo 1.0) |
| `start_pitch` | Inclinazione dalla camera di input alla prima camera dell'orbita, positiva verso l'alto come il pitch di Create Camera Info. Predefinito: 0.0. | FLOAT | No | -360.0 a 360.0 (passo 1.0) |

### Input di tilted top and bottom

Disponibile quando `poles` è impostato su `"tilted top and bottom"`.

| Parametro | Descrizione | Tipo di dati | Obbligatorio | Intervallo |
| --- | --- | --- | --- | --- |
| `tilt` | Gradi di inclinazione della coppia rispetto alle direzioni verticali verso il basso e verso l'alto: per valori positivi, la vista superiore si inclina verso la camera di input e quella inferiore se ne allontana; i valori negativi invertono le direzioni. Predefinito: 45.0. | FLOAT | Sì | -90.0 a 90.0 (passo 1.0) |

## Output

| Nome output | Descrizione | Tipo di dati |
| --- | --- | --- |
| `camera_info` | L'elenco di camere della rig: per ogni camera di input, le sue camere d'orbita seguite dalle sue viste ai poli. | LOAD3D_CAMERA |

> Questa documentazione è stata generata dall'IA. Se trovi errori o hai suggerimenti per migliorarla, sentiti libero di contribuire! [Modifica su GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/CreateCameraOrbit/it.md)

---
**Source fingerprint (SHA-256):** `dd0b8c0fc325665a32b6e13371aabc18f4225c6ce488a84442798fc99c3ba62d`
