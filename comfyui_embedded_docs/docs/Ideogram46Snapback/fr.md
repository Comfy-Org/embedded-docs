# Ideogram 4.6 Snapback

Le nœud Ideogram 4.6 Snapback restaure les pixels qu’une édition n’a pas modifiés à partir de l’image de référence, afin que les zones inchangées ne dérivent pas lors d’éditions répétées. Les zones modifiées sont identifiées comme une différence floutée supérieure à `change_threshold` et fusionnées à nouveau avec l’édition au moyen d’un bord progressif. Une édition générée à la taille de référence arrondie au multiple de 32 inférieur est d’abord redimensionnée à la taille de référence ; les images de toute autre taille ne sont pas modifiées.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `image` | L’édition décodée. | IMAGE | Oui | N/A |
| `reference` | L’image en cours d’édition, c’est-à-dire la première référence de l’édition. | IMAGE | Oui | N/A |
| `mask` | Zones qui conservent toujours les pixels édités. | MASK | Non | N/A |
| `change_threshold` | Différence RGB moyenne sur l’échelle de 0 à 255, mesurée après flou, à partir de laquelle un pixel est considéré comme modifié (par défaut : 15.0). Entrée avancée. | FLOAT | Oui | 0.0 à 255.0 (pas : 0.5) |
| `blur` | Sigma gaussien, en pixels, de l’image de différence mesurée avant le seuil (par défaut : 8.0). Entrée avancée. | FLOAT | Oui | 0.0 à 64.0 (pas : 0.5) |
| `feather` | Largeur en pixels de la fusion depuis les zones modifiées vers la référence (par défaut : 60.0). Entrée avancée. | FLOAT | Oui | 0.0 à 512.0 (pas : 1.0) |
| `shade_match` | Décale les couleurs de l’édition pour correspondre à la référence juste en dehors des zones modifiées (par défaut : True). Entrée avancée. | BOOLEAN | Oui | True<br>False |

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `image` | L’image éditée avec les pixels inchangés restaurés à partir de la référence. | IMAGE |

## Contraintes et limitations

- Lorsqu’aucun pixel ne dépasse le seuil et qu’aucun masque n’est connecté, la référence est renvoyée inchangée.
- La correspondance des teintes nécessite plus de 50 pixels dans l’anneau autour des zones modifiées ; les zones de modification plus petites sont fusionnées sans décalage de couleur.
- La première image du lot de référence est utilisée pour chaque image du lot, et les masques sont appariés par index, le dernier masque étant réutilisé pour les images supplémentaires.

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46Snapback/fr.md)

---
**Source fingerprint (SHA-256):** `26aea1d416009557e88680fb8e3f1c6ec8f0851f046a98f6b0aff0e54c895cd8`
