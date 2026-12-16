# LTX Video Layout to Render

Rendez un layout 3D, tel qu'un rendu clay ou un playblast de viewport, dans le style d'une image de référence. Le layout définit la caméra, le mouvement et le minutage ; l'image de style devient la première image. La sortie conserve la taille, la fréquence d'images, le nombre d'images et l'audio de la vidéo d'entrée.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `video` | La vidéo de layout. Elle doit être à 20 à 60 images par seconde, contenir 2 à 385 images, avoir un grand côté d'au plus 1920 pixels et un petit côté d'au moins 512 pixels. | VIDEO | Oui | — |
| `look` | La première image du layout rendue dans le style final, par exemple avec un modèle d'édition d'image. Elle est recadrée au centre sur la vidéo, et une image de style montrant une autre scène remplace le contenu du layout. Connectez exactement une image ; un lot est refusé. | IMAGE | Oui | — |
| `keyframes` | Combien d'images de layout rendues supplémentaires épingler au clip. La sélection d'un nombre révèle autant de paires `image_N` / `frame_N` ci-dessous. | DYNAMIC_COMBO | Oui | `"0"`<br>`"1"`<br>`"2"`<br>`"3"` |
| `prompt` | Décrivez le rendu. L'image de style pilote le résultat, donc la valeur par défaut fonctionne lorsqu'elle correspond au layout. Les objets nommés ici peuvent apparaître même si le layout n'en contient aucun. Ne doit pas être vide. (par défaut : "Render the layout in the look of the reference.") | STRING | Oui | 1 à 5000 caractères |
| `seed` | La graine détermine si le nœud doit être réexécuté ; les résultats ne sont pas déterministes quel que soit la graine. (par défaut : 42) | INT | Oui | 0 à 4294967295 |

### Entrées des images clés

Ces entrées apparaissent lorsqu'au moins une image clé est sélectionnée, nommées `image_1` / `frame_1` jusqu'à `image_N` / `frame_N` pour le nombre sélectionné.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `image_N` | Une image du layout rendue dans le même style que l'image de style. Une image fixe qui modifie le style n'est pas reportée dans le rendu. Connectez exactement une image par image clé ; un lot est refusé. | IMAGE | Oui | — |
| `frame_N` | L'image du layout à partir de laquelle cette image fixe a été rendue, comptée à partir de 0, comme dans l'entrée `batch_index` de Get Image from Batch. Elle doit exister dans la vidéo. (par défaut : 0) | INT | Oui | 0 à 384 |
| `strength` | Avec quelle fermeté les images fixes épinglent leurs images. Autour de 1, le clip peut sauter d'une image avant une image fixe ; en dessous de 0.5, une image fixe qui diffère du style clignote pendant quelques images. (par défaut : 0.75) | FLOAT | Oui | 0.0 à 1.0 (pas : 0.05) |

**Remarque :** Deux images clés ne peuvent pas référencer la même image. Une image clé dont le rapport d'aspect diffère de celui de la vidéo de plus d'environ 1 % est redimensionnée à la taille de la vidéo avant son téléversement ; rendez donc l'image fixe avec le cadrage du clip lorsque c'est possible.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `video` | La vidéo rendue, avec le style appliqué au layout. Elle conserve la taille, la fréquence d'images, le nombre d'images et l'audio de la vidéo d'entrée. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/LtxApiVideoLayoutToRender/fr.md)

---
**Source fingerprint (SHA-256):** `55e7d51501dfe24b99b7069bcd0dc5ecbcbf75525a81d000ca0cc0b63b61d5cd`
