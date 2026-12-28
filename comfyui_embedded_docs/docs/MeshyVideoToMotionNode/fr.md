# Meshy : vidéo vers mouvement

Le nœud Meshy: Video to Motion transforme une vidéo d'une personne en un clip de mouvement que le nœud Meshy: Animate Model peut appliquer à un personnage 3D, à l'aide de l'API Meshy.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `vidéo` | La vidéo d'une personne à transformer en clip de mouvement. Filmez une personne avec le corps entier dans le cadre. | VIDEO | Oui | 2 à 60 secondes |

**Remarque :** La vidéo doit durer entre 2 et 60 secondes et mesurer entre 300 et 4096 pixels sur chaque côté ; sinon, le nœud génère une erreur.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `motion_task_id` | ID de tâche du clip de mouvement généré, pour le nœud Meshy: Animate Model. | MESHY_MOTION_TASK_ID, STRING |
| `GLB` | Le clip de mouvement sous forme de fichier GLB. | FILE3DGLB |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyVideoToMotionNode/fr.md)

---
**Source fingerprint (SHA-256):** `a4a464aec6f834e4b06eb21a5d266f09b5b46264d54efcf6ae417607da54802f`
