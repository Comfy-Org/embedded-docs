# Ideogram 4.6 Snapback

Le nœud Ideogram 4.6 Snapback restaure, à partir de l’image de référence, les pixels qu’une édition n’a pas modifiés, afin que les zones inchangées ne dérivent pas lors d’éditions répétées. Un pixel est considéré comme modifié lorsque sa différence floutée atteint `change_threshold`, et les zones modifiées sont refondues dans l’édition avec un bord adouci. Le nœud traite une édition qui correspond déjà à la taille de la référence, ainsi qu’une édition dont la taille correspond à celle de la référence arrondie à l’inférieur à un multiple de 32, cette dernière étant d’abord redimensionnée à la taille de la référence ; toute autre taille est transmise sans modification. Les pixels inchangés sont copiés depuis la référence, sauf le long du bord adouci autour des zones modifiées, où une partie de la modification reste mélangée.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `image` | L’édition décodée. | IMAGE | Oui | N/A |
| `référence` | L’image en cours d’édition, c’est-à-dire la première référence de l’édition. | IMAGE | Oui | N/A |
| `masque` | Zones qui conservent toujours les pixels édités. Une valeur de masque supérieure à 0,5 marque un pixel comme modifié ; lorsque `shade_match` est activé, ces pixels conservent l’édition avec décalage de couleur plutôt que nécessairement leurs couleurs d’origine. | MASK | Non | N/A |
| `change_threshold` | Différence RGB moyenne sur l’échelle de 0 à 255, mesurée après floutage, à partir de laquelle un pixel est considéré comme modifié (par défaut : 15.0). Entrée avancée. | FLOAT | Oui | 0.0 à 255.0 (pas : 0.5) |
| `flou` | Sigma gaussien, en pixels, de l’image de différence mesurée avant le seuil (par défaut : 8.0). Entrée avancée. | FLOAT | Oui | 0.0 à 64.0 (pas : 0.5) |
| `dégradé` | Largeur en pixels du fondu depuis les zones modifiées vers la référence (par défaut : 60.0). Entrée avancée. | FLOAT | Oui | 0.0 à 512.0 (pas : 1.0) |
| `shade_match` | Décale les couleurs de l’édition pour correspondre à la référence juste à l’extérieur des zones modifiées (par défaut : True). Entrée avancée. | BOOLEAN | Oui | True<br>False |

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `image` | L'image modifiée, les pixels inchangés étant repris de la référence, sauf le long du bord adouci autour des zones modifiées, qui conserve une partie de la modification. | IMAGE |

## Contraintes et limitations

- Lorsqu’aucun pixel n’atteint le seuil et qu’aucun masque supérieur à 0,5 n’est connecté, la référence est renvoyée inchangée.
- La correspondance des teintes nécessite plus de 50 pixels dans l’anneau autour des zones modifiées ; un anneau d’exactement 50 pixels ne reçoit aucun décalage de couleur.
- La première image du lot de référence est utilisée pour chaque image du lot, et les masques sont appariés par index, le dernier masque étant réutilisé pour les images supplémentaires.
- Un `flou` élevé échoue sur les petites images : le noyau de flou fait environ `blur * 8 + 1` pixels et son remplissage par réflexion doit être inférieur à la dimension de l'image ; `flou` 64 sur une image 256×256 renvoie donc une erreur. Réduisez `flou` dans ce cas.

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46Snapback/fr.md)

---
**Source fingerprint (SHA-256):** `26aea1d416009557e88680fb8e3f1c6ec8f0851f046a98f6b0aff0e54c895cd8`
