# LTX Video Shot Edit

LTX Video Shot Edit est un nœud API qui modifie un plan à partir d’images modifiées. Vous connectez un clip et une ou plusieurs images fixes qui en sont issues, avec la modification déjà peinte, et LTX applique cette modification à l’ensemble du clip : recolorer, supprimer, remplacer, ajouter, rééclairer ou restyler. La sortie conserve la fréquence d’images, le nombre d’images et l’audio de la vidéo d’entrée, et sa taille reste celle de l’entrée, sauf qu’une largeur ou une hauteur impaire est complétée d’un pixel.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `video` | Le clip à modifier. Doit être à 20 à 30 images par seconde, contenir au plus 241 images et faire au plus 1920x1080 dans l’une ou l’autre orientation. | VIDEO | Oui | — |
| `stills` | Nombre d’images fixes modifiées à épingler au clip. Une seule image fixe à l’image 0 suffit pour un plan continu ; ajoutez-en une juste après chaque coupe et une là où un panoramique révèle un nouveau contenu. La sélection d’un nombre révèle autant de paires `image_N` / `frame_N` ci-dessous. | DYNAMIC_COMBO | Oui | `"1"`<br>`"2"`<br>`"3"`<br>`"4"`<br>`"5"`<br>`"6"`<br>`"7"`<br>`"8"`<br>`"9"`<br>`"10"` |
| `prompt` | Décrivez la modification. Les images fixes pilotent le résultat, donc la valeur par défaut fonctionne lorsqu’elles montrent la modification. Ne doit pas être vide. (par défaut : « Apply the edit. ») | STRING | Oui | 1 à 5000 caractères |
| `edit_strength` | À quel point la modification reste fermement appliquée sur l’ensemble du clip. En dessous d’environ 0.85, la modification revient progressivement vers la source ; augmentez-la lorsqu’un rééclairage ou un restylage s’estompe. (par défaut : 1.0) | FLOAT | Oui | 0.5 à 1.5 (pas : 0.05) |
| `seed` | La graine détermine si le nœud doit être réexécuté ; les résultats ne sont pas déterministes quelle que soit la graine. (par défaut : 42) | INT | Oui | 0 à 4294967295 |

### Entrées des images fixes

Ces entrées apparaissent une fois par image fixe, nommées `image_1` / `frame_1` jusqu’à `image_N` / `frame_N` pour le nombre sélectionné.

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `image_N` | Une image de la vidéo sur laquelle la modification a été peinte. Montrez chaque modification dans chaque image fixe. Connectez exactement une image par image fixe ; un lot d’images est rejeté. | IMAGE | Oui | — |
| `frame_N` | L’image vidéo à partir de laquelle cette image fixe a été créée, comptée à partir de 0, comme dans l’entrée `batch_index` de Get Image from Batch. Doit exister dans la vidéo. (par défaut : 0) | INT | Oui | 0 à 240 |

**Remarque :** Chaque image doit être une image réellement contenue dans la vidéo, et deux images fixes ne peuvent pas utiliser la même image. Les images fixes dont le rapport d’aspect diffère de celui de la vidéo de plus d’environ 1 % sont redimensionnées à la taille de la vidéo avant leur téléversement ; lorsque c’est possible, peignez donc la modification sur une image fixe dont le cadrage correspond déjà à celui du clip.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `video` | La vidéo modifiée renvoyée par l'API LTX. Sa cadence et son nombre d'images correspondent à l'entrée et son audio est conservé ; si la largeur ou la hauteur est impaire, l'API ajoute un pixel pour obtenir un nombre pair. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/LtxApiVideoShotEdit/fr.md)

---
**Source fingerprint (SHA-256):** `723d5114488a99fb27db37f52b3a702b76c582fd50dad69d92b1c8e3532f5275`
