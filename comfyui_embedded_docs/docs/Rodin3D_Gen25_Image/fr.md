# Rodin 3D Gen-2.5 - Image vers 3D

## Aperçu

Ce nœud génère un modèle 3D à partir d'une à cinq images de référence à l'aide de l'API Rodin Gen-2.5. Vous pouvez choisir entre les modes de qualité Fast, Regular ou Extreme-High pour équilibrer la vitesse de génération et le coût.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `images` | Une à cinq images d'entrée. La première image est utilisée pour les matériaux lorsque plusieurs images sont fournies. | IMAGE | Oui | 1 à 5 images |
| `mode` | Le mode de qualité de génération. Les modes de qualité supérieure produisent de meilleurs résultats mais coûtent plus cher. | COMBO | Oui | `"Fast"`<br>`"Regular"`<br>`"Extreme-High"` |
| `matériau` | Le type de matériau du modèle 3D généré. | COMBO | Oui | `"PBR"`<br>`"Matte"` |
| `format_fichier_géométrie` | Le format de fichier de sortie pour la géométrie du modèle 3D. | COMBO | Oui | `"glb"`<br>`"obj"`<br>`"stl"`<br>`"usdz"` |
| `mode_texture` | Le mode de génération de texture. « Original » conserve les textures d'entrée, « Clean » les supprime et « Style » applique une texture stylisée. | COMBO | Oui | `"Original"`<br>`"Clean"`<br>`"Style"` |
| `graine` | Une graine aléatoire pour des résultats reproductibles. Utilisez la même graine pour obtenir le même résultat. | INT | Oui | 0 à 2147483647 |
| `TAPose` | Indique s'il faut appliquer une T-pose au modèle généré. | BOOLEAN | Oui | True / False |
| `texture_hd` | Indique s'il faut générer une carte de texture haute définition. | BOOLEAN | Oui | True / False |
| `texture_delight` | Indique s'il faut supprimer l'éclairage des images d'entrée avant la génération de la texture. | BOOLEAN | Oui | True / False |
| `utiliser_alpha_original` | Indique s'il faut utiliser le canal alpha d'origine des images d'entrée. | BOOLEAN | Oui | True / False |
| `addon_highpack` | Indique s'il faut générer une version haute densité de polygones du modèle en plus de la version standard. | BOOLEAN | Oui | True / False |
| `largeur_boîte` | La largeur de la boîte englobante du modèle généré en centimètres. | INT | Oui | 1 à 1000 |
| `hauteur_boîte` | La hauteur de la boîte englobante du modèle généré en centimètres. | INT | Oui | 1 à 1000 |
| `longueur_boîte` | La longueur de la boîte englobante du modèle généré en centimètres. | INT | Oui | 1 à 1000 |
| `hauteur_cm` | La hauteur du modèle généré en centimètres. | INT | Oui | 1 à 300 |

**Remarque sur le nombre d'images :** Le nœud accepte entre 1 et 5 images. Si vous fournissez un lot d'images (par exemple, un lot de 4 images), chaque image du lot est traitée comme une image d'entrée distincte. Fournir plus de 5 images entraînera une erreur.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `fichier_modèle` | Le fichier de modèle 3D généré dans le format de géométrie sélectionné. | FILE3D |
| `rodin_task_id` | L'ID de tâche de cette génération. Transmettez-le à un nœud Rodin ultérieur qui accepte un `rodin_task_id` au lieu de téléverser à nouveau le fichier de modèle. | RODIN_TASK_ID, STRING |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Rodin3D_Gen25_Image/fr.md)

---
**Source fingerprint (SHA-256):** `0b61e4282c24ac517661af110137ffeadd874b06069672e8c8f46c2a79fa9c63`
