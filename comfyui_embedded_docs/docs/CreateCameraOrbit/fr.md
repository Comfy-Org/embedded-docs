# Créer une orbite de caméras

Construit un rig de caméras autour de la cible de la première caméra : un plateau tournant par défaut, un balayage incliné lorsque `pitch` est défini, et éventuellement des vues directement vers le bas et vers le haut. Connectez un maillage à la place d'une caméra pour faire orbiter une caméra frontale qui le cadre. Render Mesh rend une image par caméra et Bake Texture From Views les reprojette sur le maillage.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `camera_info` | Première caméra de l'orbite. Une liste de caméras fait orbiter chaque caméra qu'elle contient. Un maillage démarre à partir d'une caméra frontale qui le cadre. | LOAD3D_CAMERA / MESH | Oui | - |
| `nombre` | Caméras régulièrement espacées le long du balayage. Par défaut : 4. | INT | Oui | 1 à 64 |
| `lacet` | Rotation totale autour de la cible, dans le sens du yaw de Create Camera Info. Les tours complets s'arrêtent un pas avant la première caméra ; les autres balayages se terminent sur la dernière caméra. Par défaut : 360.0. | FLOAT | Oui | -720.0 à 720.0 (pas : 1.0) |
| `tangage` | Inclinaison totale au-dessus de la cible, positive en montant comme le pitch de Create Camera Info ; au-delà de 90, les caméras passent par-dessus. Les tours complets bouclent comme pour `yaw`. Par défaut : 0.0. | FLOAT | Oui | -720.0 à 720.0 (pas : 1.0) |
| `pôles` | Vues directement vers le bas et/ou vers le haut sur la cible, ajoutées après l'orbite. Le haut de leur image pointe à l'opposé de la caméra d'entrée. Par défaut : `"none"`. | DYNAMIC_COMBO | Oui | `"none"`<br>`"top"`<br>`"bottom"`<br>`"top and bottom"`<br>`"tilted top and bottom"` |
| `start_yaw` | Rotation de la caméra d'entrée jusqu'à la première caméra de l'orbite, dans le sens du yaw de Create Camera Info. Par défaut : 0.0. | FLOAT | Non | -360.0 à 360.0 (pas : 1.0) |
| `start_pitch` | Inclinaison de la caméra d'entrée jusqu'à la première caméra de l'orbite, positive en montant comme le pitch de Create Camera Info. Par défaut : 0.0. | FLOAT | Non | -360.0 à 360.0 (pas : 1.0) |

### Entrées tilted top and bottom

Disponible lorsque `poles` est défini sur `"tilted top and bottom"`.

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `tilt` | Degrés dont la paire s'incline par rapport aux directions directement vers le bas et vers le haut : celle du haut vers la caméra d'entrée, celle du bas à l'opposé. Par défaut : 45.0. | FLOAT | Oui | -90.0 à 90.0 (pas : 1.0) |

## Sorties

| Nom de sortie | Description | Type de données |
| --- | --- | --- |
| `camera_info` | La liste de caméras du rig, dans l'ordre de l'orbite suivi des vues aux pôles. | LOAD3D_CAMERA |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/CreateCameraOrbit/fr.md)

---
**Source fingerprint (SHA-256):** `dd0b8c0fc325665a32b6e13371aabc18f4225c6ce488a84442798fc99c3ba62d`
