# Meshy : Texte vers modèle

Le nœud Meshy: Text to Model utilise l'API Meshy pour générer un modèle 3D à partir d'une description textuelle. Il envoie une requête à l'API avec votre prompt et vos paramètres, puis attend la fin de la génération et télécharge les fichiers de modèle résultants.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `modèle` | Spécifie la version du modèle d'IA à utiliser pour la génération. `meshy-7` s'exécute sur `meshy-7.1`. | COMBO | Oui | `"meshy-7.5"`, `"meshy-7.1"`<br>`"meshy-7"`<br>`"meshy-6"`<br>`"latest"` |
| `invite` | Description textuelle du modèle 3D que vous souhaitez générer. Doit contenir entre 1 et 600 caractères. La valeur par défaut est une chaîne vide. | STRING | Oui | 1 - 600 caractères |
| `style` | Le style artistique du modèle 3D généré. | COMBO | Oui | `"realistic"` |
| `doit_remesher` | Lorsqu'il est défini sur false, renvoie un maillage triangulaire non traité. Sélectionner "true" révèle des paramètres supplémentaires pour la topologie et le nombre de polygones cible. | DYNAMIC_COMBO | Oui | `"true"`<br>`"false"` |
| `topology` | Type de polygone cible pour le modèle remaillé. Ce paramètre n'est disponible que lorsque `should_remesh` est défini sur "true". | COMBO | Non* | `"triangle"`<br>`"quad"` |
| `target_polycount` | Nombre cible de polygones pour le modèle remaillé. La valeur par défaut est 300000. Ce paramètre n'est disponible que lorsque `should_remesh` est défini sur "true". | INT | Non* | 100 - 300000 |
| `mode_symétrie` | Contrôle la symétrie dans le modèle généré. Il s'agit d'un paramètre avancé. Les options sont `"auto"`, `"on"` et `"off"`. | COMBO | Oui | `"auto"`<br>`"on"`<br>`"off"` |
| `mode_pose` | Spécifie le mode de pose du modèle généré. Une chaîne vide signifie qu'aucune pose spécifique n'est demandée. Il s'agit d'un paramètre avancé. | COMBO | Oui | `""`<br>`"A-pose"`<br>`"T-pose"` |
| `graine` | La graine contrôle si le nœud doit être réexécuté ; les résultats sont non déterministes quelle que soit la graine. La valeur par défaut est 0. | INT | Oui | 0 - 2147483647 |
| `ultra_mode` | Exécute une passe de raffinement supplémentaire pour une géométrie de plus haute fidélité avec des détails de surface plus fins. La valeur par défaut est false. | BOOLEAN | Oui | true<br>false |
| `ultra_resolution` | Résolution de la passe ultra : `"2k"` l'exécute en 2048³, `"4k"` en 4096³ pour le détail de surface le plus fin. `"4k"` nécessite le modèle `"meshy-7.5"`, `"meshy-7.1"` ou `"latest"`. Utilisée uniquement lorsque `ultra_mode` est activé (par défaut : `"2k"`). | COMBO | Non | `"2k"`<br>`"4k"` |

*Remarque : Les paramètres `topology` et `target_polycount` sont disponibles conditionnellement. Ils n'apparaissent que lorsque le paramètre `should_remesh` est défini sur "true".

Lorsque `ultra_mode` est activé, le paramètre `model` doit être défini sur `"meshy-7.5"`, `"meshy-7.1"`, `"meshy-7"` ou `"latest"` ; tout autre modèle génère une erreur. Avec `"meshy-7"`, la passe ultra s'exécute toujours en 2048³, et la résolution ultra `"4k"` nécessite `"meshy-7.5"`, `"meshy-7.1"` ou `"latest"`.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `fichier_modèle` | Nom de fichier du modèle GLB généré. Cette sortie est fournie pour la compatibilité descendante. | STRING |
| `meshy_task_id` | Identifiant unique de la tâche de l'API Meshy. | MESHY_TASK_ID, STRING |
| `GLB` | Fichier de modèle 3D généré au format GLB. | FILE3DGLB |
| `FBX` | Fichier de modèle 3D généré au format FBX. | FILE3DFBX |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyTextToModelNode/fr.md)

---
**Source fingerprint (SHA-256):** `ad11db3afe1b2530e86ffd33c3ce501347031e4780399efbe1f4d2a4b1f893a9`
