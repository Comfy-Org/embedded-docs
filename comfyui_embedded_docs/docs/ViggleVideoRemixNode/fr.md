# Viggle Video Remix

Le nœud Viggle Video Remix remplace la personne principale d'une vidéo par un personnage issu d'une image, tout en conservant le mouvement de la vidéo, à l'aide de l'API Viggle. Le coût est proportionnel à la durée de sortie.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `image` | Le personnage qui remplace la personne principale dans la vidéo. Une seule image. | IMAGE | Oui | N/A |
| `vidéo` | La source de mouvement. Seule la personne principale (au premier plan, au centre) est remplacée ; les autres restent. 0.5 à 90 s, jusqu'à 100 MB. | VIDEO | Oui | 0.5 à 90 secondes |
| `modèle` | V4 conserve les proportions et les détails du personnage ; V3 affine le personnage pour tendre vers des proportions humaines (par défaut : `"V4"`). | COMBO | Oui | `"V3"`<br>`"V4"` |
| `arrière-plan` | original conserve la scène de la vidéo ; solid applique une couleur unie derrière le personnage. | DYNAMIC_COMBO | Oui | `"original"`<br>`"solid"` |
| `graine` | La graine contrôle si le nœud doit être réexécuté ; les résultats ne sont pas déterministes quelle que soit la graine (par défaut : 42). | INT | Oui | 0 à 2147483647 |

### Entrées du mode `solid`

Affichées lorsque `background` est défini sur `"solid"`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `color` | Couleur d'arrière-plan unie appliquée derrière le personnage (par défaut : `"#00b140"`). | COLOR | Oui | N/A |

**Remarque :** L'entrée image doit contenir exactement une image ; un lot est refusé. La vidéo est convertie en MP4 (H.264) avant le téléversement, les dimensions impaires sont recadrées pour devenir paires, et une vidéo de plus de 100 MB est refusée.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `VIDEO` | La vidéo remixée. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ViggleVideoRemixNode/fr.md)

---
**Source fingerprint (SHA-256):** `bf9b471baf486aca8ce5197470bd36af44eb0f8086b3ee98760fa99655d248b4`
