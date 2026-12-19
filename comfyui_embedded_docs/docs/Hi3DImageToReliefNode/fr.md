# Hi3D : Image vers relief

Transformez une image en un maillage en relief imprimable avec Hi3D. Les dimensions sont en millimètres, le résultat peut donc être utilisé directement dans un trancheur.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `image` | Image à convertir en relief. | IMAGE | Oui | Image unique |
| `modèle` | Version du modèle de relief Hi3D (par défaut : `"pro"`). | COMBO | Oui | `"base"`<br>`"pro"` |
| `width_mm` | Largeur de l'image entière, marges transparentes incluses, en millimètres (par défaut : 40). | INT | Oui | 20 à 600 |
| `height_mm` | Hauteur du relief en millimètres (par défaut : 1.3). | FLOAT | Oui | 0.1 à 50.0 (pas : 0.1) |
| `style` | `"emboss"` élève le sujet, `"engrave"` le creuse (par défaut : `"emboss"`). | COMBO | Oui | `"emboss"`<br>`"engrave"` |
| `arrière-plan` | `"remove"` découpe le relief selon le contour du sujet, `"keep"` le construit sur une plaque de base. La sélection d'une option affiche ses propres entrées. | DYNAMIC_COMBO | Oui | `"remove"`<br>`"keep"` |
| `format` | Format du fichier de sortie (par défaut : `"GLB"`). STL n'a pas de couleur. | COMBO | Oui | `"GLB"`<br>`"STL"` |
| `graine` | Graine qui contrôle si le nœud s'exécute à nouveau ; les résultats ne sont pas déterministes quelle que soit la graine (par défaut : 42). | INT | Oui | 0 à 2147483647 |

### Entrées de suppression

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `strength` | Quantité de l'image autour du sujet qui est supprimée. Des valeurs plus élevées suppriment davantage (par défaut : 0.02). | FLOAT | Oui | 0.0 à 1.0 (pas : 0.01) |

### Entrées de conservation

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `base_shape` | Forme de la plaque de base (par défaut : `"square"`). | COMBO | Oui | `"square"`<br>`"circle"` |
| `base_thickness_mm` | Épaisseur de la plaque de base en millimètres (par défaut : 1.0). | FLOAT | Oui | 0.1 à 20.0 (pas : 0.1) |

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `model_3d` | Le maillage en relief dans le format sélectionné. | FILE3D |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DImageToReliefNode/fr.md)

---
**Source fingerprint (SHA-256):** `3ea79075f2625299aa590829c1694948dc1040c3b634c74399d2ad91f264535e`
