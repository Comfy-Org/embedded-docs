# Meshy : texte vers modèle (topologie intelligente)

Ce nœud génère un maillage prêt pour le jeu à partir d'une invite textuelle, pour un nombre cible de faces : des triangles avec Meshy T2.5, et des quads ou des triangles avec Meshy T3 Preview. La topologie est construite au nombre de polygones demandé plutôt que d'être décimée par la suite ; le résultat est donc prêt pour un moteur de jeu, sans passe de retopologie séparée. Les quads sont conservés dans la sortie FBX ; le GLB est triangulé.

## Entrées

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `modèle` | Sélecteur de modèle. `"meshy-t2.5"` construit un maillage triangulaire ; `"meshy-t3-preview"` construit des quads ou des triangles. La sélection d'un modèle révèle ses entrées ci-dessous. | DYNAMIC_COMBO | Oui | `"meshy-t2.5"`<br>`"meshy-t3-preview"` |
| `invite` | La description textuelle du modèle 3D à générer. | STRING | Oui | 1 à 800 caractères |
| `target_polycount` | Nombre approximatif de faces dans le maillage généré ; avec `"meshy-t3-preview"` et `"quad"`, cela cible le nombre de quads, le résultat est donc à dominante de quads. Par défaut : 15000. | INT | Oui | 100 à 30000 (triangle)<br>100 à 15000 (quad) |
| `mode de pose` | La pose du personnage généré. Une chaîne vide ne demande aucune pose spécifique. Il s'agit d'un paramètre avancé. Par défaut : `""` (chaîne vide). | COMBO | Oui | `""`<br>`"A-pose"`<br>`"T-pose"` |
| `graine` | La graine contrôle si le nœud doit être réexécuté ; les résultats ne sont pas déterministes quelle que soit la graine. Par défaut : 42. | INT | Oui | 0 à 2147483647 |

### Entrées meshy-t3-preview

Disponible lorsque `model` est défini sur `"meshy-t3-preview"`.

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `topology` | Topologie du maillage généré. Les quads sont conservés dans la sortie FBX ; le GLB est triangulé. Avec `"quad"`, `target_polycount` compte les quads et est limité à 100 à 15 000 ; avec `"triangle"`, il compte les triangles jusqu'à 30 000. Par défaut : `"quad"`. | COMBO | Oui | `"quad"`<br>`"triangle"` |

**Contraintes :**

* L'invite doit contenir entre 1 et 800 caractères.
* `target_polycount` définit le nombre de faces à partir duquel le maillage est construit, et non une limite appliquée après la génération. En mode quad de `"meshy-t3-preview"`, il compte les quads (100 à 15 000) et le résultat est à dominante de quads.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `meshy_task_id` | L'identifiant unique de la tâche de l'API Meshy. | MESHY_TASK_ID, STRING |
| `GLB` | Le modèle 3D généré au format GLB. | FILE3DGLB |
| `FBX` | Le modèle 3D généré au format FBX. | FILE3DFBX |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyTextToModelSmartTopologyNode/fr.md)

---
**Source fingerprint (SHA-256):** `3095a4eb4c4a63228dabf15d82b4aa59344e01391dc1d9646528dfe15f269698`
