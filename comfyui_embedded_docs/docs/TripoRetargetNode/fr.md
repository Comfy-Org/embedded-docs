# Tripo : Modèle squeletté redirigé

Le TripoRetargetNode applique une animation prédéfinie à un modèle 3D riggé existant. Il prend l'ID de tâche d'un modèle précédemment riggé, envoie une requête de retargeting à l'API Tripo et télécharge le fichier animé résultant. Le modèle animé peut être renvoyé au format GLB ou FBX, avec une géométrie de maillage optionnelle et une lecture sur place optionnelle.

> **Remarque:** Tripo conserve les enregistrements de tâches sur ses serveurs pendant 7 jours (à compter du 1er décembre 2026). Un ID de tâche plus ancien ne peut plus être résolu, donc relancer un workflow enregistré après ce délai échoue sur ce nœud. Pour continuer, relancez le nœud Tripo précédent pour créer un nouvel ID de tâche, ou réimportez le modèle que vous avez déjà téléchargé avec **Tripo : Importer un modèle**.

## Entrées

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `ID_tâche_modèle_original` | L'ID de tâche du modèle 3D précédemment riggé à retargeter. La tâche référencée doit être une tâche de rig. | RIG_TASK_ID | Oui | - |
| `animation` | L'animation prédéfinie à appliquer au modèle riggé. Les animations `preset:*` fonctionnent avec les deux modèles de rig. Les animations `preset:biped:*` sont conçues pour les rigs du modèle v1.0-20240301 ; un rig v2.5 accepte uniquement chop, climb, dive, fall, hurt, idle, jump, run, shoot, slash, turn et walk. | COMBO | Oui | `"preset:idle"`<br>`"preset:walk"`<br>`"preset:run"`<br>`"preset:dive"`<br>`"preset:climb"`<br>`"preset:jump"`<br>`"preset:slash"`<br>`"preset:shoot"`<br>`"preset:hurt"`<br>`"preset:fall"`<br>`"preset:turn"`<br>`"preset:quadruped:walk"`<br>`"preset:hexapod:walk"`<br>`"preset:octopod:walk"`<br>`"preset:serpentine:march"`<br>`"preset:aquatic:march"`<br>plus d'options `"preset:biped:*"` supplémentaires affichées dans l'interface |
| `out_format` | Format du fichier de sortie ; le résultat arrive sur la sortie correspondante. (par défaut : glb) | COMBO | Non | `"glb"`<br>`"fbx"` |
| `export_with_geometry` | Inclure le maillage dans l'export ; si désactivé, exporte uniquement le squelette animé. (par défaut : True) | BOOLEAN | Non | True<br>False |
| `animate_in_place` | Lire l'animation sur place, sans déplacement de la racine. (par défaut : False) | BOOLEAN | Non | True<br>False |
| `auth_token_comfy_org` | Jeton d'authentification pour l'accès à l'API Comfy.org (paramètre masqué). | AUTH_TOKEN_COMFY_ORG | Non | - |
| `api_key_comfy_org` | Clé API pour l'accès au service Comfy.org (paramètre masqué). | API_KEY_COMFY_ORG | Non | - |
| `unique_id` | Identifiant unique pour le suivi de l'opération (paramètre masqué). | UNIQUE_ID | Non | - |

Remarque : Les animations du groupe `preset:*` fonctionnent avec les deux modèles de rig. Les animations du groupe `preset:biped:*` sont conçues pour les rigs du modèle v1.0-20240301 ; un rig v2.5 accepte uniquement chop, climb, dive, fall, hurt, idle, jump, run, shoot, slash, turn et walk. Si le rig référencé a été créé avec la spécification Mixamo et une version de modèle commençant par `v1.0`, l'appel de retargeting échoue avec une erreur. Le format de sortie demandé doit être GLB ou FBX ; si le service renvoie un autre type de fichier, le nœud lève une erreur.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `retarget task_id` | Le fichier de modèle 3D animé généré (uniquement pour la rétrocompatibilité). | STRING |
| `retarget task_id` | L'ID de tâche pour le suivi de l'opération de retargeting. | RETARGET_TASK_ID |
| `GLB` | Le modèle 3D animé au format défini par `out_format`. Les sorties GLB et FBX contiennent le même fichier. | FILE3DGLB |
| `FBX` | Le modèle 3D animé au format défini par `out_format`. Les sorties GLB et FBX contiennent le même fichier. | FILE3DFBX |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TripoRetargetNode/fr.md)

---
**Source fingerprint (SHA-256):** `a710628f6149b0e6a951381992825b2d85ffd95779d37817ad8b0d09e9504a6b`
