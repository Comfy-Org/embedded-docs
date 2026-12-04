# LTX Video Compositing

LTX Video Compositing est un nœud API qui intègre un élément collé sur un métrage dans le plan. Vous connectez le composite brut, où l’élément se trouve déjà sur le plan de tournage, et LTX adapte la lumière et la couleur de l’élément au plan, adoucit les bords et ajoute des ombres de contact et des reflets. La sortie conserve la taille, la fréquence d’images, le nombre d’images et l’audio de la vidéo d’entrée.

## Entrées

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `video` | Le composite brut : l’élément déjà placé sur le métrage. Doit avoir une cadence de 20 à 60 images par seconde, durer au maximum 20 secondes et avoir une résolution d’au moins 448x256 et d’au plus 3840x2176, quelle que soit l’orientation. | VIDEO | Oui | — |
| `prompt` | Décrivez le plan final : l’élément collé et l’endroit où il se trouve, la provenance de la lumière et les ombres ou reflets souhaités. Mentionner un autre objet ou une autre position conduit LTX à en ajouter un. Laissez vide pour que LTX garde le composite proche de l’entrée. (par défaut : vide) | STRING | Oui | Jusqu’à 5000 caractères |
| `seed` | La graine (`seed`) détermine si le nœud doit être réexécuté ; les résultats sont non déterministes quelle que soit la graine. (par défaut : 42) | INT | Oui | 0 à 4294967295 |

**Remarque :** La limite du nombre d’images dépend de la résolution de la vidéo d’entrée : jusqu’à 1689 images à 1280x720 ou moins, 761 images à 1080p, 417 images à 1440p et 185 images à 4K. Réajustez le timing ou rognez les clips plus longs avant de les connecter. Le `prompt` peut être laissé vide ; LTX s’appuie alors uniquement sur le composite.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `video` | La vidéo composée renvoyée par l’API LTX. Elle correspond à la taille, à la fréquence d’images et au nombre d’images de l’entrée, et conserve l’audio de l’entrée. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/LtxApiVideoCompositing/fr.md)

---
**Source fingerprint (SHA-256):** `5989f4b297d2691e30d0adb80e304da9a14f0136760e422eb12c4ffef5fdf133`
