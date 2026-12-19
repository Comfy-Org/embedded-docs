# Hi3D : Image vers modèle

Générez un modèle 3D à partir d'une seule image avec Hi3D v3.0. Choisissez un niveau : Flash est le plus rapide et choisit son propre nombre de faces ; Quality et Master vous permettent de définir un budget de faces pour le maillage final. Le nœud renvoie un seul fichier, un GLB texturé ou un STL simple destiné à l'impression.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `image` | Image de l'objet à transformer en modèle 3D. | IMAGE | Oui | Image unique |
| `modèle` | Niveau de qualité. `"Flash"` est le plus rapide et choisit lui-même son nombre de faces ; `"Quality"` et `"Master"` permettent de définir `face_count` jusqu'à 2 000 000 et 5 000 000 de faces. La sélection d'un niveau révèle ses entrées `texture`, `remove_background`, `format` et `seed`. | DYNAMIC_COMBO | Oui | `"Flash"`<br>`"Quality"`<br>`"Master"` |

### Entrées Flash

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `texture` | `"geometry only"` ignore la texturation, `"texture"` ajoute la carte de couleur, `"texture + PBR"` ajoute une carte métallic-roughness (par défaut : `"texture + PBR"`). | COMBO | Oui | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `remove_background` | Détoure le sujet de l'arrière-plan (par défaut : True). Désactivez cette option pour reconstruire toute la scène, arrière-plan inclus. | BOOLEAN | Oui | True / False |
| `format` | Format du fichier de sortie (par défaut : `"GLB"`). STL n'a pas de texture. | COMBO | Oui | `"GLB"`<br>`"STL"` |
| `seed` | Graine qui contrôle si le nœud se ré-exécute ; les résultats ne sont pas déterministes quelle que soit la graine (par défaut : 42). | INT | Oui | 0 à 2147483647 |

### Entrées Quality

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `texture` | `"geometry only"` ignore la texturation, `"texture"` ajoute la carte de couleur, `"texture + PBR"` ajoute une carte métallic-roughness (par défaut : `"texture + PBR"`). | COMBO | Oui | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `face_count` | Nombre de faces du maillage généré (par défaut : 2000000). | INT | Oui | 100000 à 2000000 (pas 10000) |
| `remove_background` | Détoure le sujet de l'arrière-plan (par défaut : True). Désactivez cette option pour reconstruire toute la scène, arrière-plan inclus. | BOOLEAN | Oui | True / False |
| `format` | Format du fichier de sortie (par défaut : `"GLB"`). STL n'a pas de texture. | COMBO | Oui | `"GLB"`<br>`"STL"` |
| `seed` | Graine qui contrôle si le nœud se ré-exécute ; les résultats ne sont pas déterministes quelle que soit la graine (par défaut : 42). | INT | Oui | 0 à 2147483647 |

### Entrées Master

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `texture` | `"geometry only"` ignore la texturation, `"texture"` ajoute la carte de couleur, `"texture + PBR"` ajoute une carte métallic-roughness (par défaut : `"texture + PBR"`). | COMBO | Oui | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `face_count` | Nombre de faces du maillage généré (par défaut : 5000000). | INT | Oui | 100000 à 5000000 (pas 10000) |
| `remove_background` | Détoure le sujet de l'arrière-plan (par défaut : True). Désactivez cette option pour reconstruire toute la scène, arrière-plan inclus. | BOOLEAN | Oui | True / False |
| `format` | Format du fichier de sortie (par défaut : `"GLB"`). STL n'a pas de texture. | COMBO | Oui | `"GLB"`<br>`"STL"` |
| `seed` | Graine qui contrôle si le nœud se ré-exécute ; les résultats ne sont pas déterministes quelle que soit la graine (par défaut : 42). | INT | Oui | 0 à 2147483647 |

**Remarque :** `"Flash"` ne possède pas d'entrée `face_count` ; il choisit lui-même le nombre de faces.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `model_3d` | Le modèle 3D généré dans le format sélectionné. | FILE3D |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DImageToModelNode/fr.md)

---
**Source fingerprint (SHA-256):** `df3a70b35d8d4d98ab0a7460e9aa7da697eca0a369b3fea9fc0762b92369e043`
