# Quiver Icon Set

Générez un ensemble coordonné d'icônes SVG à partir d'un même brief de style avec Quiver AI. Listez un sujet par ligne, décrivez l'apparence une seule fois, et le nœud renvoie un SVG par sujet réussi dans l'ordre où les sujets ont été listés. Des images de référence de style facultatives, un identifiant de style enregistré et les widgets de style (couleurs, épaisseur du trait, terminaison de ligne, style de remplissage) permettent de garder les icônes cohérentes d'une exécution à l'autre.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `style_reference_images` | Emplacement extensible : connectez une ou plusieurs icônes existantes facultatives (`ref_1`, `ref_2`, ...) dont le style est copié par l'ensemble. | IMAGE | Non | 0 à 14 images |
| `subjects` | Un sujet d'icône par ligne, jusqu'à 9. Les sujets doivent être différents les uns des autres ; les lignes vides sont ignorées. | STRING | Oui | Texte multiligne |
| `model` | Modèle utilisé pour dessiner l'ensemble. `"arrow-2.5-telos"` raisonne davantage sur la structure et conserve mieux les détails sur les icônes complexes, pour un prix supérieur d'environ 50 %. (par défaut : `"arrow-2.5"`) | COMBO | Oui | `"arrow-2.5"`<br>`"arrow-2.5-telos"` |
| `style_prompt` | L'apparence partagée par chaque icône de l'ensemble, comme l'épaisseur du trait, les extrémités de ligne, les coins, la couleur et le niveau de détail à utiliser. (par défaut : vide) | STRING | Non | Texte multiligne |
| `style_ref` | Un identifiant de style enregistré lors d'une exécution précédente, pour dessiner de nouveaux sujets dans ce même style. A priorité sur le prompt de style, les images de référence et les widgets de style ci-dessous. (par défaut : vide) | STRING | Non | - |
| `save_style` | Demander à Quiver d'enregistrer le style de cette exécution et de renvoyer son identifiant, afin que les exécutions ultérieures puissent étendre l'ensemble. Soumis à la politique de stockage de votre organisation Quiver. (par défaut : False) | BOOLEAN | Non | `True`<br>`False` |
| `colors` | Couleurs hexadécimales séparées par des virgules dans lesquelles l'ensemble doit être dessiné, par exemple `#0f172a, #f97316`. Laissez vide pour laisser le modèle choisir. (par défaut : vide) | STRING | Non | - |
| `stroke_width` | Largeur exacte du trait pour chaque contour, en unités utilisateur. 0 laisse le modèle choisir. (par défaut : 0) | FLOAT | Non | 0.0 à 1000.0 (pas : 0.25) |
| `line_cap` | Mode de dessin des extrémités ouvertes des traits. (par défaut : `"default"`) | COMBO | Non | `"default"`<br>`"butt"`<br>`"round"`<br>`"square"` |
| `fill_style` | Indique si les icônes sont dessinées comme des contours ou comme des formes remplies. (par défaut : `"default"`) | COMBO | Non | `"default"`<br>`"outline"`<br>`"solid"` |
| `width` | Largeur du canevas SVG de sortie (viewBox), en unités utilisateur. Définissez `width` et `height` tous les deux pour contrôler la taille et le rapport d'aspect de la sortie ; laissez l'un ou l'autre à 0 pour laisser le modèle choisir, ce qui donne généralement un canevas carré. Paramètre avancé (par défaut : 0). | INT | Non | 0 à 8192 |
| `height` | Hauteur du canevas SVG de sortie (viewBox), en unités utilisateur. Définissez `width` et `height` tous les deux pour contrôler la taille et le rapport d'aspect de la sortie ; laissez l'un ou l'autre à 0 pour laisser le modèle choisir, ce qui donne généralement un canevas carré. Paramètre avancé (par défaut : 0). | INT | Non | 0 à 8192 |
| `seed` | Graine permettant de déterminer si le nœud doit être réexécuté ; les résultats réels sont non déterministes quelle que soit la graine. Ce paramètre dispose de la fonctionnalité « control after generate » (par défaut : 42). | INT | Non | 0 à 2147483647 |

**Remarque :** Saisissez au moins un sujet d'icône, sinon le nœud génère une erreur. Au maximum 9 sujets sont envoyés et chaque sujet est limité à 256 caractères ; toute ligne au-delà de la neuvième est ignorée et un sujet de plus de 256 caractères est rejeté. Lorsque `style_ref` est défini, il a priorité sur le prompt de style, les images de référence et les widgets de style, qui ne sont pas envoyés. Les sujets qui échouent au dessin sont ignorés avec un avertissement dans le journal ; lorsqu'aucune icône n'est dessinée, le nœud génère une erreur.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `SVG` | Un SVG par sujet réussi, dans l'ordre dans lequel les sujets ont été listés. | SVG |
| `style_ref` | L'identifiant de style enregistré, lorsque `save_style` en a demandé un et que Quiver l'a enregistré. Réinjectez-le dans `style_ref` pour ajouter des sujets dans le même style. | STRING |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/QuiverIconsNode/fr.md)

---
**Source fingerprint (SHA-256):** `d959ae0b1126d1740e26a7b9b8ead10625314b12e4940147acf0427c978a6490`
