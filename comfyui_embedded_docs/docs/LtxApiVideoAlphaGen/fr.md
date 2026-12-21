# LTX Video AlphaGen

Extrait un matte alpha en niveaux de gris (le blanc correspond au premier plan) qui correspond à la vidéo d’entrée image par image. Des masques facultatifs permettent de choisir le sujet à détourer. Passez le matte à Get Video Components et Image To Mask pour le convertir en masque. L’audio n’est pas conservé.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `vidéo` | Vidéo à détourer. Au maximum 3840x2160 dans l’une ou l’autre orientation, avec un petit côté d’au moins 480 pixels. Jusqu’à 3072 images en 1080p, 2800 images en 1440p et 720 images en 4K. | VIDEO | Oui | - |
| `graine` | Contrôle si le nœud est réexécuté ; les résultats sont non déterministes quel que soit le seed. Par défaut : 42. | INT | Non | 0 à 4294967295 |
| `mask_count` | Nombre de masques de sujet à envoyer. Avec 0, LTX détoure le sujet principal. Commencez avec un masque sur l’image 0 ; davantage de masques répartis sur le clip permettent de suivre un sujet rapide. Par défaut : `"0"`. | DYNAMIC_COMBO | Non | `"0"`<br>`"1"`<br>`"2"`<br>`"3"`<br>`"4"`<br>`"5"` |

### Entrées de masque

Ces entrées apparaissent une fois par masque, nommées `mask_1` / `frame_1` jusqu’à `mask_N` / `frame_N` pour le nombre sélectionné.

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `mask_N` | Un masque approximatif dessiné sur une image de la vidéo : blanc sur le sujet à conserver, noir sur le reste. Utilisez du blanc et du noir purs ; les zones grises contaminent le matte. | MASK | Oui | - |
| `frame_N` | L’image de la vidéo sur laquelle ce masque a été dessiné, comptée à partir de 0, comme dans l’entrée `batch_index` de Get Image from Batch. (par défaut : 0) | INT | Oui | 0 à 3071 |

**Remarque :** Deux masques ne peuvent pas utiliser la même image, et chaque image doit exister dans la vidéo. Un masque dont le rapport d’aspect diffère de celui de la vidéo de plus d’environ 1 % est redimensionné à la taille de la vidéo avant d’être envoyé.

## Sorties

| Nom de sortie | Description | Type de données |
| --- | --- | --- |
| `cache` | Le matte alpha sous forme de vidéo, une image pour chaque image d’entrée et sans audio. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/LtxApiVideoAlphaGen/fr.md)

---
**Source fingerprint (SHA-256):** `7d1fadd036a6e68aa2555d9f9f69591836879172bbb12b59759b230fea4ba62e`
