# Texte Quiver vers SVG

Générez un graphique vectoriel évolutif (SVG) à partir d'une invite textuelle avec Quiver AI. Des images de référence et des instructions de style facultatives peuvent guider la génération.

Selecting a `model` reveals the model-specific parameters listed below.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `modèle` | Modèle à utiliser pour la génération SVG. | DYNAMIC_COMBO | Oui | `"arrow-2"`<br>`"arrow-2-telos"`<br>`"arrow-2.5"`<br>`"arrow-2.5-telos"` |
| `prompt` | Description textuelle de la sortie SVG souhaitée. Doit contenir au moins un caractère (par défaut : vide). | STRING | Oui | Texte quelconque |
| `instructions` | Instructions de style ou de mise en forme supplémentaires. Paramètre avancé facultatif (par défaut : vide). | STRING | Non | Texte quelconque |
| `reference_images` | Emplacement extensible : connectez une ou plusieurs images de référence facultatives (`ref_1`, `ref_2`, ...) qui guident la génération. Le nombre maximal d'images est de 14. | IMAGE | Non | Jusqu'à 14 |
| `width` | Largeur du canevas SVG de sortie (viewBox), en unités utilisateur. Définissez à la fois `width` et `height` pour contrôler la taille et les proportions de la sortie ; laissez l'un ou l'autre à 0 pour laisser le modèle choisir, ce qui donne généralement un canevas carré. Paramètre avancé (par défaut : 0). | INT | Oui | 0 à 8192 |
| `height` | Hauteur du canevas SVG de sortie (viewBox), en unités utilisateur. Définissez à la fois `width` et `height` pour contrôler la taille et les proportions de la sortie ; laissez l'un ou l'autre à 0 pour laisser le modèle choisir, ce qui donne généralement un canevas carré. Paramètre avancé (par défaut : 0). | INT | Oui | 0 à 8192 |
| `seed` | Graine pour déterminer si le nœud doit être réexécuté ; les résultats réels sont non déterministes quelle que soit la valeur de la graine. Ce paramètre dispose de la fonctionnalité « control after generate » (par défaut : 42). | INT | Oui | 0 à 2147483647 |

### Entrées spécifiques au modèle

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `reasoning_effort` | Quantité de raisonnement que le modèle consacre avant de dessiner. Des niveaux plus élevés améliorent les détails et coûtent plus de jetons. (par défaut : `"high"`). | COMBO | Oui | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"` |
| `temperature` | Contrôle de l'aléatoire. Des valeurs plus élevées augmentent l'aléatoire. Non utilisé par les modèles `"arrow-2-telos"` ou `"arrow-2.5-telos"`. Paramètre avancé (par défaut : 1.0). | FLOAT | Oui | 0.0 à 2.0 (pas : 0.1) |
| `top_p` | Paramètre d'échantillonnage par noyau. Non utilisé par les modèles `"arrow-2-telos"` ou `"arrow-2.5-telos"`. Paramètre avancé (par défaut : 1.0). | FLOAT | Oui | 0.05 à 1.0 (pas : 0.05) |
| `presence_penalty` | Pénalité de présence des jetons. Non utilisé par les modèles `"arrow-2-telos"` ou `"arrow-2.5-telos"`. Paramètre avancé (par défaut : 0.0). | FLOAT | Oui | -2.0 à 2.0 (pas : 0.1) |

**Remarque :** Le nombre maximal de `reference_images` est de 14. Laissez `width` ou `height` à 0 pour laisser le modèle choisir la taille du canevas.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `SVG` | La sortie SVG générée. | SVG |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/QuiverTextToSVGNodeV2/fr.md)

---
**Source fingerprint (SHA-256):** `a76184592a0c3a24d2758056e0823d8aa8e2684c27659caa2ee1772131cf8d8c`
