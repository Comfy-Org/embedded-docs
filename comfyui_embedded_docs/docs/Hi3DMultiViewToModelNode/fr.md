# Hi3D : Vues multiples vers modèle

## Overview

Construisez un modèle 3D à partir d'une vue de face, plus éventuellement des vues de dos, de gauche et de droite avec Hi3D v3.0. Les angles supplémentaires complètent les surfaces qu'une seule image ne peut pas montrer. Les paliers Quality et Master définissent le nombre de faces du maillage final, et le résultat est un unique fichier GLB ou STL.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `face` | Vue de face de l'objet. Requis. | IMAGE | Oui | Image unique |
| `arrière` | Vue de dos facultative de l'objet. | IMAGE | Non | Image unique |
| `gauche` | Vue facultative du côté gauche de l'objet. | IMAGE | Non | Image unique |
| `droite` | Vue facultative du côté droit de l'objet. | IMAGE | Non | Image unique |
| `modèle` | Palier de qualité. `"Quality"` permet de définir `face_count` jusqu'à 2 000 000 de faces, `"Master"` jusqu'à 5 000 000. La sélection d'un palier révèle ses entrées `texture`, `face_count`, `remove_background`, `format` et `seed`. | DYNAMIC_COMBO | Oui | `"Quality"`<br>`"Master"` |

### Entrées Quality

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `texture` | `"geometry only"` ignore la texturation, `"texture"` ajoute la carte de couleur, `"texture + PBR"` ajoute une carte de métallicité-rugosité (par défaut : `"texture + PBR"`). | COMBO | Oui | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `face_count` | Nombre de faces du maillage généré (par défaut : 2000000). | INT | Oui | 100000 à 2000000 (pas : 10000) |
| `remove_background` | Détoure le sujet de l'arrière-plan (par défaut : True). Désactivez pour construire toute la scène, arrière-plan inclus. | BOOLEAN | Oui | True / False |
| `format` | Format de fichier de sortie (par défaut : `"GLB"`). STL n'a pas de texture. | COMBO | Oui | `"GLB"`<br>`"STL"` |
| `seed` | Graine qui contrôle si le nœud se réexécute ; les résultats ne sont pas déterministes quelle que soit la graine (par défaut : 42). | INT | Oui | 0 à 2147483647 |

### Entrées Master

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `texture` | `"geometry only"` ignore la texturation, `"texture"` ajoute la carte de couleur, `"texture + PBR"` ajoute une carte de métallicité-rugosité (par défaut : `"texture + PBR"`). | COMBO | Oui | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `face_count` | Nombre de faces du maillage généré (par défaut : 5000000). | INT | Oui | 100000 à 5000000 (pas : 10000) |
| `remove_background` | Détoure le sujet de l'arrière-plan (par défaut : True). Désactivez pour construire toute la scène, arrière-plan inclus. | BOOLEAN | Oui | True / False |
| `format` | Format de fichier de sortie (par défaut : `"GLB"`). STL n'a pas de texture. | COMBO | Oui | `"GLB"`<br>`"STL"` |
| `seed` | Graine qui contrôle si le nœud se réexécute ; les résultats ne sont pas déterministes quelle que soit la graine (par défaut : 42). | INT | Oui | 0 à 2147483647 |

**Remarque :** Seul `front` est requis. Connectez n'importe quelle combinaison de `back`, `left` et `right`, ou laissez-les vides.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `model_3d` | Le modèle 3D généré au format sélectionné. | FILE3D |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DMultiViewToModelNode/fr.md)

---
**Source fingerprint (SHA-256):** `76ffb4b80bd3c47e7d32a3a59c10f284ed756083342115194097bae93a459cd5`
