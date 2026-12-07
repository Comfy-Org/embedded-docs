# Affiner l'image

Le nœud ImageSharpen améliore la netteté d'une image en accentuant ses contours et ses détails. Il applique un filtre de renforcement à l'image, dont l'intensité et le rayon peuvent être ajustés, rendant ainsi l'image plus définie et plus nette.

## Entrées

| Champ | Description | Type de données |
| --- | --- | --- |
| `image` | L'image d'entrée à accentuer. Ce paramètre est crucial car il détermine l'image de base sur laquelle l'effet de renforcement sera appliqué. L'entrée peut aussi être un masque ; l'accentuation s'applique alors au masque. | IMAGE ou MASK |
| `rayon_d'affûtage` | Définit le rayon de l'effet de renforcement. Un rayon plus large signifie qu'un plus grand nombre de pixels autour du contour seront affectés, ce qui conduit à un effet de renforcement plus prononcé. | `INT` |
| `sigma` | Contrôle l'étalement de l'effet de renforcement. Une valeur sigma plus élevée entraîne une transition plus douce au niveau des contours, tandis qu'une valeur sigma plus faible rend le renforcement plus localisé. | `FLOAT` |
| `alpha` | Ajuste l'intensité de l'effet de renforcement. Des valeurs alpha plus élevées produisent un effet de renforcement plus fort. | `FLOAT` |

## Sorties

| Champ | Description | Type de données |
| --- | --- | --- |
| `sharpened` | L'image accentuée, avec des contours et des détails améliorés, prête pour un traitement ou un affichage ultérieur. Si l'entrée est un masque, un masque est renvoyé. | IMAGE ou MASK |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ImageSharpen/fr.md)

---
**Source fingerprint (SHA-256):** `aa0a08cf486f57fbd804a99f1bdc5b643c703b22579a266f25762f3c0d14fe23`
