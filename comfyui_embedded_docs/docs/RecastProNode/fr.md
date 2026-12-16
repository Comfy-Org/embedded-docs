# Recast Pro

Remplace une ou deux personnes ou animaux dans une vidéo par ceux de vos photos, en conservant le mouvement, la caméra, les coupes et le son de la vidéo. Connectez le clip source et 1 à 10 photos de référence ; un prompt facultatif indique qui devient qui.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `video` | Vidéo source, de 5 à 45 secondes, d'au moins 256x256. | VIDEO | Oui | 5 à 45 secondes |
| `reference_images` | 1 à 10 photos de la nouvelle personne ou du nouvel animal, ou des deux nouveaux sujets, d'au moins 256x256 avec un rapport d'aspect de 0,4 à 2,5. Sans prompt, toutes les photos doivent montrer le même sujet. | AUTOGROW | Oui | 1 à 10 images |
| `prompt` | Facultatif : qui devient qui. Faites référence aux photos par @Image1, @Image2, ..., p. ex. « Remplacez l'homme à gauche par @Image1, et la femme par @Image2. » Nommez toutes les photos ou aucune. Au maximum deux personnes ou animaux. Par défaut : chaîne vide. | STRING | Oui | 0 à 20000 caractères |
| `keep_original_outfit` | Activé : les nouvelles personnes conservent toujours les vêtements des personnes qu'elles remplacent. Désactivé : elles les conservent aussi, sauf si le prompt demande la tenue des photos. Par défaut : False. | BOOLEAN | Oui | True<br>False |
| `resolution` | Résolution de sortie. Par défaut : `"720p"`. | COMBO | Oui | `"480p"`<br>`"720p"`<br>`"1080p"` |
| `seed` | La graine détermine si le nœud doit être réexécuté ; les résultats sont non déterministes quelle que soit la graine. Par défaut : 42. | INT | Oui | 0 à 2147483647 |

**Contraintes et comportement :**

* La vidéo source doit durer de 5 à 45 secondes et mesurer au moins 256x256 pixels.
* Chaque photo de référence doit mesurer au moins 256x256 pixels avec un rapport d'aspect compris entre 0,4 et 2,5.
* Lorsque le prompt nomme une photo, toutes les photos connectées doivent être nommées, et un nom dépassant le nombre connecté déclenche une erreur. Nommer toutes les photos ou n'en nommer aucune sont les deux seuls choix valides.
* Le prompt est limité à 20000 caractères.
* La sortie couvre au plus deux personnes ou animaux ; le mouvement, les mouvements de caméra, les coupes et l'audio du clip source sont préservés.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `video` | La vidéo de résultat : le clip source avec les personnes ou animaux remplacés par vos photos de référence. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/RecastProNode/fr.md)

---
**Source fingerprint (SHA-256):** `3146b6b577ef6874d0f7bea76e4e854e8d72bea821313a800832e0cab803aff5`
