# Créer une orbite de caméras

Construit un rig de caméras autour de la cible de la première caméra : un balayage circulaire horizontal par défaut, un balayage incliné lorsque `pitch` est défini, et éventuellement des vues directement vers le bas et vers le haut. Connectez un maillage au lieu d'une caméra pour faire orbiter une caméra frontale qui le cadre. Render Mesh rend une image par caméra et Bake Texture From Views les reprojette sur le maillage.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `camera_info` | Première caméra de l'orbite. Une liste de caméras fait orbiter chaque caméra qu'elle contient. Un maillage part d'une caméra frontale qui le cadre. | LOAD3D_CAMERA / MESH | Oui | - |
| `nombre` | Caméras réparties uniformément le long du balayage. Par défaut : 4. | INT | Oui | 1 à 64 |
| `lacet` | Rotation totale autour de la cible, dans le sens de yaw de Create Camera Info. Les tours complets s'arrêtent un pas avant la première caméra ; les autres balayages se terminent sur la dernière caméra. Par défaut : 360.0. | FLOAT | Oui | -720.0 à 720.0 (pas : 1.0) |
| `tangage` | Inclinaison totale au-dessus de la cible, positive en montant comme le pitch de Create Camera Info ; au-delà de 90, les caméras passent par-dessus le sommet. Les tours complets bouclent comme `yaw`. Par défaut : 0.0. | FLOAT | Oui | -720.0 à 720.0 (pas : 1.0) |
| `pôles` | Vues directement dirigées vers le bas et/ou vers le haut sur la cible, ajoutées après l'orbite. Le haut de leur image pointe à l'opposé de la caméra d'entrée. Par défaut : `"none"`. | DYNAMIC_COMBO | Oui | `"none"`<br>`"top"`<br>`"bottom"`<br>`"top and bottom"`<br>`"tilted top and bottom"` |
| `start_yaw` | Rotation de la caméra d'entrée vers la première caméra de l'orbite, dans le sens de yaw de Create Camera Info. Par défaut : 0.0. | FLOAT | Non | -360.0 à 360.0 (pas : 1.0) |
| `start_pitch` | Inclinaison de la caméra d'entrée vers la première caméra de l'orbite, positive en montant comme le pitch de Create Camera Info. Par défaut : 0.0. | FLOAT | Non | -360.0 à 360.0 (pas : 1.0) |

### Entrées pour le mode haut et bas inclinés

Disponible lorsque `poles` est défini sur `"tilted top and bottom"`.

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `tilt` | Degrés dont la paire s'incline par rapport à l'axe vertical (directement vers le bas et vers le haut) : pour des valeurs positives, celle du haut s'incline vers la caméra d'entrée et celle du bas s'en éloigne ; les valeurs négatives inversent les directions. Par défaut : 45.0. | FLOAT | Oui | -90.0 à 90.0 (pas : 1.0) |

## Sorties

| Nom de sortie | Description | Type de données |
| --- | --- | --- |
| `camera_info` | La liste de caméras du rig : pour chaque caméra d'entrée, ses caméras d'orbite suivies de ses vues polaires. | LOAD3D_CAMERA |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/CreateCameraOrbit/fr.md)

---
**Source fingerprint (SHA-256):** `dd0b8c0fc325665a32b6e13371aabc18f4225c6ce488a84442798fc99c3ba62d`
