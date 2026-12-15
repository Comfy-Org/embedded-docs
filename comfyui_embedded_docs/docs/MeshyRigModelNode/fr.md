# Meshy : Rig du modèle

Le nœud Meshy: Rig Model prend un modèle 3D issu d’une tâche Meshy précédente et crée automatiquement un squelette pour celui-ci, produisant un personnage riggé qui peut être mis en pose et animé. Le nœud produit le modèle riggé aux formats de fichier GLB et FBX.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `meshy_task_id` | L’ID de tâche unique provenant d’une opération Meshy précédente (par ex., text-to-3D ou image-to-3D) ayant généré le modèle à rigger. | MESHY_TASK_ID, STRING | Oui | N/A |
| `hauteur_mètres` | La hauteur approximative du modèle de personnage en mètres. Cela contribue à la précision de la mise à l’échelle et du rigging (valeur par défaut : 1.7). | FLOAT | Oui | 0.1 à 15.0 |
| `image_texture` | Conservé pour compatibilité : cette entrée n'est pas envoyée à l'API Meshy et n'affecte pas le rigging. | IMAGE | Non | N/A |
| `animation_type` | Détermine le squelette : `biped` pour un personnage humanoïde, `quadruped` pour un animal à quatre pattes. Le nœud Meshy: Rigging Check indique lequel convient. (valeur par défaut : "biped") | COMBO | Non | `"biped"`<br>`"quadruped"` |

**Remarque :** Le service indique que le rigging automatique n’est actuellement pas adapté aux maillages non texturés, aux ressources non humanoïdes, ni aux ressources humanoïdes dont la structure des membres et du corps n’est pas claire. `animation_type` sélectionne le squelette demandé pour le modèle : `biped` pour un personnage humanoïde et `quadruped` pour un animal à quatre pattes ; le nœud Meshy: Rigging Check indique lequel convient à un modèle donné.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `model_file` | Une sortie héritée conservée uniquement pour la rétrocompatibilité, contenant le nom de fichier du modèle GLB. | STRING |
| `rig_task_id` | L’ID de tâche unique pour cette opération de rigging, qui peut être utilisé pour référencer le résultat dans les nœuds Meshy ultérieurs. | MESHY_RIGGED_TASK_ID, STRING |
| `GLB` | Le modèle de personnage 3D riggé enregistré au format de fichier GLB. | FILE3DGLB |
| `FBX` | Le modèle de personnage 3D riggé enregistré au format de fichier FBX. | FILE3DFBX |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyRigModelNode/fr.md)

---
**Source fingerprint (SHA-256):** `94c7a0095bcb9fd7710619abba497e31b60e8c56b24fb9dd00c071d2015212fe`
