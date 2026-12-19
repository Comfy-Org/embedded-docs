# Tripo : Modèle squeletté

Ce nœud prend un modèle 3D Tripo existant et en crée une version riggée, c'est-à-dire que le modèle reçoit un squelette pour pouvoir être animé. Vous fournissez l'ID de tâche du modèle à rigger, choisissez la version de rig, le type de squelette, le style de nommage des os et le format de fichier de sortie ; le nœud envoie la tâche à Tripo, attend qu'elle se termine, puis renvoie le résultat téléchargé.

> **Remarque:** Tripo conserve les enregistrements de tâches sur ses serveurs pendant 7 jours (à compter du 1er décembre 2026). Un ID de tâche plus ancien ne peut plus être résolu, donc relancer un workflow enregistré après ce délai échoue sur ce nœud. Pour continuer, relancez le nœud Tripo précédent pour créer un nouvel ID de tâche, ou réimportez le modèle que vous avez déjà téléchargé avec **Tripo : Importer un modèle**.

## Entrées

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `ID_tâche_modèle_original` | L'ID de tâche du modèle 3D original à rigger. Il s'agit généralement de l'ID produit par un nœud de génération de modèle Tripo antérieur. | MODEL_TASK_ID | Oui | - |
| `model_version` | Version du modèle de rig à utiliser. v1.0 : personnages humanoïdes (bipèdes) uniquement, plus de 90 préréglages d'animation. v2.5 : créatures non humanoïdes (quadrupèdes, hexapodes, octopodes, aviaires, serpentines, aquatiques). Par défaut : `v1.0-20240301`. | COMBO | Non | "v1.0-20240301"<br>"v2.5-20260210" |
| `rig_type` | Type de squelette. « auto » exécute d'abord la vérification gratuite du rig de Tripo et utilise le type recommandé. Par défaut : « auto ». | COMBO | Non | "auto"<br>"biped"<br>"quadruped"<br>"hexapod"<br>"octopod"<br>"avian"<br>"serpentine"<br>"aquatic" |
| `spec` | Nommage des os : natif Tripo ou compatible Mixamo. Tripo ne peut pas réaffecter ses préréglages d'animation sur un rig v1.0 créé avec la spécification « mixamo » ; utilisez « tripo » pour Tripo: Retarget rigged model. Par défaut : « tripo ». | COMBO | Non | "tripo"<br>"mixamo" |
| `out_format` | Format de fichier de sortie ; le résultat arrive sur la sortie correspondante. Par défaut : « glb ». | COMBO | Non | "glb"<br>"fbx" |

**Remarque :** La version de modèle v1.0 (`v1.0-20240301`) ne prend en charge que les squelettes bipèdes. Si un `rig_type` non bipède est utilisé avec cette version, le nœud génère une erreur et vous indique d'utiliser `v2.5-20260210` à la place.

**Remarque :** Lorsque `rig_type` vaut « auto », Tripo vérifie d'abord si le modèle peut être riggé et choisit le type de squelette recommandé. Si Tripo signale que le modèle ne peut pas être riggé, le nœud échoue avec une erreur.

**Remarque :** Le nœud s'attend à ce que Tripo renvoie un fichier GLB ou FBX. Si Tripo renvoie un autre type de fichier, le nœud génère une erreur.

**Remarque :** Les sorties `GLB` et `FBX` contiennent le même fichier, au format défini par `out_format`.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `fichier_modèle` | Le nom du fichier de modèle riggé généré (ID de tâche plus extension de format). Conservé uniquement pour la compatibilité ascendante. | STRING |
| `rig task_id` | L'ID de tâche pour suivre le processus de génération du rig. | RIG_TASK_ID |
| `GLB` | Le modèle riggé au format défini par `out_format`. Les sorties GLB et FBX contiennent le même fichier. | FILE3DGLB |
| `FBX` | Le modèle riggé au format défini par `out_format`. Les sorties GLB et FBX contiennent le même fichier. | FILE3DFBX |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TripoRigNode/fr.md)

---
**Source fingerprint (SHA-256):** `ad7293b092c2a722e15d509ac359c4591d078e022445b54398e7f3de3f61f969`
