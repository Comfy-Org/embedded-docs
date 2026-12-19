# Décaler l’image

Décale une image avec bouclage et la répète éventuellement dans une grille, afin de vérifier si une texture se raccorde parfaitement. Le contenu qui sort par un bord réapparaît par le bord opposé.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `image` | Image à décaler. | IMAGE | Oui | Image unique |
| `unit` | Décalage exprimé en pourcentage de la taille de l'image ou en pixels. La sélection d'une unité fait apparaître ses entrées `offset_x` et `offset_y`. | DYNAMIC_COMBO | Oui | `"percent"`<br>`"pixels"` |
| `repeat_x` | Nombre de copies assemblées côte à côte (par défaut : 1). | INT | Oui | 1 à 16 |
| `repeat_y` | Nombre de copies assemblées de haut en bas (par défaut : 1). | INT | Oui | 1 à 16 |

### Entrées en pourcentage

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `offset_x` | Décalage horizontal en pourcentage de la largeur de l'image (par défaut : 50.0). Arrondi aux pixels entiers lors de l'application. | FLOAT | Oui | -100.0 à 100.0 (pas : 1.0) |
| `offset_y` | Décalage vertical en pourcentage de la hauteur de l'image (par défaut : 50.0). Arrondi aux pixels entiers lors de l'application. | FLOAT | Oui | -100.0 à 100.0 (pas : 1.0) |

### Entrées en pixels

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `offset_x` | Décalage horizontal en pixels (par défaut : 0). | INT | Oui | -16384 à 16384 |
| `offset_y` | Décalage vertical en pixels (par défaut : 0). | INT | Oui | -16384 à 16384 |

**Note :** Un décalage de 50 % amène les bords de l'image au centre du cadre, ce qui constitue la méthode habituelle pour rechercher les coutures. Réglez `repeat_x` et `repeat_y` au-dessus de 1 pour voir plusieurs tuiles à la fois.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `image` | L'image décalée, répétée `repeat_x` fois horizontalement et `repeat_y` fois verticalement. | IMAGE |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ImageOffset/fr.md)

---
**Source fingerprint (SHA-256):** `36a6178f329b0dee377e23e2cda7df69483e90a95b1c9b33fb8a9c891d9be8af`
