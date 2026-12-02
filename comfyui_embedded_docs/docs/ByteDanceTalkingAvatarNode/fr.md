# ByteDance Talking Avatar

Animez un portrait pour en faire une vidéo synchronisée labialement de la personne qui parle ou chante l’audio que vous connectez. Le nœud conserve le cadrage du portrait et pilote la bouche, l’expression et les mouvements de tête à partir de l’audio, une seule photo suffit. Utilisez le prompt pour diriger l’interprétation ou pour indiquer quelle personne parle lorsque plusieurs apparaissent dans l’image.

## Entrées

| Paramètre | Description | Type de données | Obligatoire | Plage |
| --- | --- | --- | --- | --- |
| `model` | Modèle à utiliser. La sélection d’un modèle révèle ses entrées ci-dessous. | DYNAMIC_COMBO | Oui | `"OmniHuman 2.0"` |
| `image` | Portrait de la personne ou du personnage à animer. Au moins 300 px de chaque côté, rapport d’aspect compris entre 1:2.5 et 2.5:1. | IMAGE | Oui | - |
| `audio` | Parole ou chant qui pilote la vidéo, de 4 à 300 secondes. La vidéo a la même durée que l’audio, arrondie à la seconde entière supérieure. | AUDIO | Oui | 4 à 300 secondes |
| `prompt` | Indications facultatives pour le mouvement, l’émotion et la caméra. Lorsque plusieurs personnes figurent dans l’image, indiquez qui parle, par ex. « Seule la femme à droite parle. » Un dialogue à deux voix est automatiquement réparti entre deux personnes. (par défaut : chaîne vide) | STRING | Non | Texte quelconque |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats ne sont pas déterministes quelle que soit la graine. (par défaut : 42) | INT | Oui | 0 à 2147483647 |

## Sorties

| Nom de sortie | Description | Type de données |
| --- | --- | --- |
| `VIDEO` | La vidéo synchronisée labialement générée à partir du portrait et de l’audio. | VIDEO |

**Notes :**

- L’image doit mesurer au moins 300 x 300 pixels avec un rapport d’aspect compris entre 1:2.5 et 2.5:1, et l’audio doit durer entre 4 et 300 secondes, sinon le nœud s’arrête avec une erreur.
- La sortie conserve le rapport d’aspect du portrait ; la durée de la vidéo suit l’audio plutôt qu’un réglage de durée.
- Le prompt est facultatif. Sans lui, l’interprétation suit uniquement l’audio, et un prompt qui nomme un locuteur aide lorsque le portrait montre plus d’une personne.

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceTalkingAvatarNode/fr.md)

---
**Source fingerprint (SHA-256):** `dc73ad49b9f0dceb7f95d9f448ec338d3884435eea70f94498724737e7d30a4a`
