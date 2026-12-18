# Image Quiver en SVG

Vectorisez une image raster en un graphique vectoriel évolutif (SVG) avec Quiver AI. L'image est envoyée à l'API de Quiver AI, qui renvoie le résultat vectorisé.

La sélection d'un `model` révèle les paramètres spécifiques au modèle listés ci-dessous.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `modèle` | Modèle à utiliser pour la vectorisation SVG. | DYNAMIC_COMBO | Oui | `"arrow-2"`<br>`"arrow-2-telos"`<br>`"arrow-2.5"`<br>`"arrow-2.5-telos"` |
| `image` | Image d'entrée à vectoriser. | IMAGE | Oui | N/A |
| `auto_crop` | Recadre automatiquement sur le sujet dominant. Paramètre avancé (par défaut : False). | BOOLEAN | Oui | `True`<br>`False` |
| `target_size` | Redimensionnement carré appliqué à l'image d'entrée avant la vectorisation, en pixels. 0 conserve la taille source, ce qui donne une vectorisation plus propre que de forcer un redimensionnement ; toute autre valeur inférieure à 128 est ramenée à 128. Cela ne définit pas le canevas de sortie ; utilisez `width` et `height` pour cela. Paramètre avancé (par défaut : 0). | INT | Oui | 0 à 4096 |
| `width` | Largeur du canevas SVG de sortie (viewBox), en unités utilisateur. Définissez à la fois `width` et `height` pour contrôler la taille de sortie et le rapport d'aspect ; laissez l'un ou l'autre à 0 pour laisser le modèle choisir, ce qui donne généralement un canevas carré. Paramètre avancé (par défaut : 0). | INT | Oui | 0 à 8192 |
| `height` | Hauteur du canevas SVG de sortie (viewBox), en unités utilisateur. Définissez à la fois `width` et `height` pour contrôler la taille de sortie et le rapport d'aspect ; laissez l'un ou l'autre à 0 pour laisser le modèle choisir, ce qui donne généralement un canevas carré. Paramètre avancé (par défaut : 0). | INT | Oui | 0 à 8192 |
| `seed` | Graine pour déterminer si le nœud doit être réexécuté ; les résultats réels sont non déterministes quelle que soit la valeur de la graine. Ce paramètre dispose d'une fonctionnalité "control after generate" (par défaut : 42). | INT | Oui | 0 à 2147483647 |

### Entrées spécifiques au modèle

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `reasoning_effort` | Quantité de raisonnement que le modèle investit avant de dessiner. Des niveaux plus élevés améliorent le détail et consomment plus de jetons. (par défaut : `"high"`). | COMBO | Oui | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"` |
| `temperature` | Contrôle du caractère aléatoire. Des valeurs plus élevées augmentent l'aléa. Non utilisé par les modèles `"arrow-2-telos"` ou `"arrow-2.5-telos"`. Paramètre avancé (par défaut : 1.0). | FLOAT | Oui | 0.0 à 2.0 (pas : 0.1) |
| `top_p` | Paramètre d'échantillonnage par noyau (nucleus sampling). Non utilisé par les modèles `"arrow-2-telos"` ou `"arrow-2.5-telos"`. Paramètre avancé (par défaut : 1.0). | FLOAT | Oui | 0.05 à 1.0 (pas : 0.05) |
| `presence_penalty` | Pénalité de présence des jetons. Non utilisé par les modèles `"arrow-2-telos"` ou `"arrow-2.5-telos"`. Paramètre avancé (par défaut : 0.0). | FLOAT | Oui | -2.0 à 2.0 (pas : 0.1) |

**Remarque :** `target_size` est appliqué avant la vectorisation et ne modifie pas le canevas de sortie. Laissez `width` ou `height` à 0 pour laisser le modèle choisir la taille du canevas.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `SVG` | La sortie SVG vectorisée. | SVG |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/QuiverImageToSVGNodeV2/fr.md)

---
**Source fingerprint (SHA-256):** `3531975fd46f5514e6d13b73bbbda413b7a08d8e36afeea73945ae7ea68d7216`
