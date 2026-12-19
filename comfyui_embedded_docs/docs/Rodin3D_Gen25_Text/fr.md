# Rodin 3D Gen-2.5 - Texte vers 3D

## Vue d'ensemble

Générez un modèle 3D à partir d'un prompt textuel à l'aide de l'API Rodin Gen-2.5. Vous pouvez choisir entre différents modes de qualité (Fast, Regular ou Extreme-High) afin d'équilibrer la vitesse de génération et la qualité du résultat.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Prompt textuel pour le modèle 3D. | STRING | Oui | 1 à 1024 caractères |
| `mode` | Le mode de qualité et de vitesse de génération. "Fast" est le plus rapide, "Extreme-High" produit la plus haute qualité mais prend plus de temps. | COMBO | Oui | `"Fast"`<br>`"Regular"`<br>`"Extreme-High"` |
| `material` | Le style de matériau du modèle 3D généré. | COMBO | Oui | `"PBR"`<br>`"Matte"`<br>`"Shiny"` |
| `geometry_file_format` | Le format de fichier du modèle 3D de sortie. | COMBO | Oui | `"glb"`<br>`"obj"`<br>`"stl"`<br>`"usdz"` |
| `texture_mode` | Mode de génération des textures. "None" ne produit aucune texture, "Generated" crée des textures standard, "Generated+HD" crée des textures haute définition. | COMBO | Oui | `"None"`<br>`"Generated"`<br>`"Generated+HD"` |
| `seed` | Graine aléatoire pour des résultats reproductibles. Utiliser la même graine avec les mêmes entrées produira la même sortie. | INT | Oui | 0 à 2147483647 |
| `TAPose` | Indique s'il faut appliquer une pose en T (bras tendus) au modèle généré. | BOOLEAN | Oui | True / False |
| `hd_texture` | Indique s'il faut générer des textures haute définition pour le modèle. | BOOLEAN | Oui | True / False |
| `texture_delight` | Indique s'il faut appliquer un texture delight (qualité de texture améliorée) au modèle. | BOOLEAN | Oui | True / False |
| `addon_highpack` | Indique s'il faut générer une version haut poly (high-polygon) du modèle en plus de la version standard. | BOOLEAN | Oui | True / False |
| `bbox_width` | La largeur de la boîte englobante en unités monde. | INT | Oui | 1 à 1000 |
| `bbox_height` | La hauteur de la boîte englobante en unités monde. | INT | Oui | 1 à 1000 |
| `bbox_length` | La longueur de la boîte englobante en unités monde. | INT | Oui | 1 à 1000 |
| `height_cm` | La hauteur du modèle généré en centimètres. | INT | Oui | 1 à 300 |

**Note :** Le paramètre `prompt` doit contenir entre 1 et 1024 caractères. Le paramètre `seed` a pour valeur par défaut 0 (aléatoire) s'il n'est pas spécifié.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `fichier_modèle` | Le fichier du modèle 3D généré dans le format spécifié. | FILE3DANY |
| `rodin_task_id` | L'ID de tâche de cette génération. Transmettez-le à un nœud Rodin ultérieur acceptant un `rodin_task_id` au lieu de téléverser à nouveau le fichier du modèle. | RODIN_TASK_ID, STRING |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Rodin3D_Gen25_Text/fr.md)

---
**Source fingerprint (SHA-256):** `906963b189eb1088346644e350079796874d1d1ddc4ae6ef00395a47582ac173`
