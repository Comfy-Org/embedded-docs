# Meshy : image vers modèle (topologie intelligente)

Ce nœud génère un maillage prêt pour le jeu à partir d'une image de référence, à un nombre de faces cible : des triangles avec Meshy T2.5, et des quads ou des triangles avec Meshy T3 Preview. La topologie est construite au nombre de polygones demandé plutôt que d'être décimée par la suite, de sorte que le résultat est prêt pour un moteur de jeu sans passe de retopologie séparée. Les quads sont conservés dans la sortie FBX ; le GLB est triangulé.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `modèle` | Sélecteur de modèle. `"meshy-t2.5"` construit un maillage triangulaire ; `"meshy-t3-preview"` construit des quads ou des triangles. La sélection d'un modèle révèle ses entrées ci-dessous. | DYNAMIC_COMBO | Oui | `"meshy-t2.5"`<br>`"meshy-t3-preview"` |
| `image` | L'image de référence à partir de laquelle le modèle est généré. | IMAGE | Oui | - |
| `target_polycount` | Nombre approximatif de faces dans le maillage généré ; avec `"meshy-t3-preview"` et `"quad"`, il cible le nombre de quads, de sorte que le résultat est à dominante de quads. Par défaut : 15000. | INT | Oui | 100 à 30000 (triangle)<br>100 à 15000 (quad) |
| `should_texture` | Détermine si les textures sont générées. `"false"` ignore la phase de texturation et renvoie un maillage non texturé. | DYNAMIC_COMBO | Oui | `"true"`<br>`"false"` |
| `enable_pbr` | Génère des cartes PBR (métallique, rugosité, normale) en plus de la couleur de base. Cette entrée n'est disponible que lorsque `should_texture` est défini sur `"true"`. Par défaut : `False`. | BOOLEAN | Non | - |
| `texture_prompt` | Invite textuelle pour guider le processus de texturation. 800 caractères maximum. Ne peut pas être utilisée en même temps que `texture_image`. Cette entrée n'est disponible que lorsque `should_texture` est défini sur `"true"`. Par défaut : `""` (chaîne vide). | STRING | Non | 1 à 800 caractères |
| `texture_image` | Image de référence pour le processus de texturation. Une seule de `texture_image` ou `texture_prompt` peut être utilisée à la fois. Cette entrée n'est disponible que lorsque `should_texture` est défini sur `"true"`. | IMAGE | Non | - |
| `texture_resolution` | Résolution de la texture. Des résolutions plus élevées capturent davantage de détails de surface. Cette entrée n'est disponible que lorsque `should_texture` est défini sur `"true"`. | COMBO | Non | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pose_mode` | La pose du personnage généré. Une chaîne vide ne demande aucune pose spécifique. Il s'agit d'un paramètre avancé. Par défaut : `""` (chaîne vide). | COMBO | Oui | `""`<br>`"A-pose"`<br>`"T-pose"` |
| `graine` | La graine contrôle si le nœud doit être réexécuté ; les résultats ne sont pas déterministes quelle que soit la graine. Par défaut : 42. | INT | Oui | 0 à 2147483647 |

### Entrées meshy-t3-preview

Disponibles lorsque `model` est défini sur `"meshy-t3-preview"`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `topology` | Topologie du maillage généré. Les quads sont conservés dans la sortie FBX ; le GLB est triangulé. Avec `"quad"`, `target_polycount` compte des quads et est limité à 100 à 15 000 ; avec `"triangle"`, il compte des triangles jusqu'à 30 000. Par défaut : `"quad"`. | COMBO | Oui | `"quad"`<br>`"triangle"` |

**Remarque :** Les entrées `enable_pbr`, `texture_prompt`, `texture_image` et `texture_resolution` ne sont disponibles que lorsque `should_texture` est défini sur `"true"`.

**Contraintes :**

* `target_polycount` définit le nombre de faces à partir duquel le maillage est construit, et non une limite appliquée après la génération. En mode quad de `"meshy-t3-preview"`, il compte des quads (100 à 15 000) et le résultat est à dominante de quads.
* Lorsque `should_texture` est défini sur `"true"`, `texture_prompt` et `texture_image` ne peuvent pas être utilisés en même temps. Si les deux sont fournis, le nœud lève une erreur.
* `texture_prompt` a une longueur maximale de 800 caractères.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `meshy_task_id` | L'identifiant unique de la tâche de l'API Meshy. | MESHY_TASK_ID, STRING |
| `GLB` | Le modèle 3D généré au format GLB. | FILE3DGLB |
| `FBX` | Le modèle 3D généré au format FBX. | FILE3DFBX |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyImageToModelSmartTopologyNode/fr.md)

---
**Source fingerprint (SHA-256):** `531e634e3604c1eee7b869107900a7fb3ec1742b44de0311e6c827e1699ac5df`
