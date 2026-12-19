# Tripo: Smart UV

Tripo: Smart UV redéploie les UV d'un modèle et remappe ses textures, son rig et son animation sur la nouvelle disposition. Utilisez-le lorsque la disposition UV d'origine d'un modèle est inutilisable, par exemple après une retopologie ou lorsque les coutures de texture doivent être refaites. Le modèle d'entrée ne doit pas dépasser 80 000 triangles (un quad compte pour deux), réduisez donc d'abord les modèles plus volumineux avec Tripo: Retopology ou un `face_limit`.

> **Note :** Tripo conserve les enregistrements de tâches sur ses serveurs pendant 7 jours au maximum (à compter du 1er décembre 2026). Un ID de tâche plus ancien que ce délai ne peut plus être résolu, ainsi, relancer un workflow enregistré après cette fenêtre échoue à ce nœud. Relancez les nœuds Tripo en amont qui ont produit la tâche, ou réimportez un modèle téléchargé avec **Tripo: Import Model**. Téléchargez le modèle avant la fermeture de la fenêtre : une ressource expirée ne peut pas être récupérée à partir de l'enregistrement de tâche.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `model_task_id` | ID de tâche du modèle à dérouler à nouveau. Utilisez un ID de tâche de modèle issu d'un nœud de génération Tripo (`text_to_model`, `image_to_model` ou `multiview_to_model`), ou de Tripo: Retopology ou Tripo: Import Model, qui renvoient aussi un ID de tâche de modèle. L'entrée accepte aussi les ID de tâche rig, retarget et segment, mais le point de terminaison Smart UV peut les refuser. | MODEL_TASK_ID | Oui | ID de tâche Tripo |
| `Cuisson` | Cuire les textures existantes sur la nouvelle disposition UV. Désactivé, la cuisson est ignorée et renvoie le modèle sans ses textures de couleur (par défaut : True). | BOOLEAN | Oui | `True`<br>`False` |

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `task_id du modèle` | ID de tâche de la tâche UV terminée. Peut être transmis à d'autres nœuds Tripo, par exemple Tripo: Texture. | MODEL_TASK_ID |
| `GLB` | Le modèle au format du modèle source : FBX si la source est FBX, par exemple un maillage quad, GLB sinon. Les sorties GLB et FBX contiennent le même fichier. | FILE_3D_GLB |
| `FBX` | Le modèle au format du modèle source : FBX si la source est FBX, par exemple un maillage quad, GLB sinon. Les sorties GLB et FBX contiennent le même fichier. | FILE_3D_FBX |
| `Atlas UV` | La disposition UV rendue du modèle sous forme d'image. | IMAGE |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TripoSmartUVNode/fr.md)

---
**Source fingerprint (SHA-256):** `97351560ee1d174d69ab6a785231bb4419727aa58c824623aa1b2a073a3aa0eb`
