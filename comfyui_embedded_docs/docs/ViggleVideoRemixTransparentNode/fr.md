# Remix vidéo Viggle (transparent)

Le nœud Viggle Video Remix (Transparent) remplace la personne principale d’une vidéo par un personnage provenant d’une image à l’aide de Viggle, et renvoie les images ainsi qu’un masque du personnage. Utilisez Join Image with Alpha et Save WEBM pour générer une vidéo transparente : choisissez le codec vp9 (av1 ignore le canal alpha) et réglez fps sur 25 (la valeur par défaut est 24). Le coût est proportionnel à la durée de sortie.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `image` | Le personnage qui remplace la personne principale dans la vidéo. Une seule image. | IMAGE | Oui | N/A |
| `vidéo` | La source de mouvement. Seule la personne principale (au premier plan, au centre) est remplacée ; les autres restent. 0.5-60 s, jusqu’à 100 Mo. | VIDEO | Oui | 0.5 à 60 secondes |
| `modèle` | V4 conserve les proportions et les détails du personnage ; V3 affine le personnage vers des proportions humaines (par défaut : `"V4"`). | COMBO | Oui | `"V3"`<br>`"V4"` |
| `graine` | La graine contrôle si le nœud doit être réexécuté ; les résultats sont non déterministes indépendamment de la graine (par défaut : 42). | INT | Oui | 0 à 2147483647 |

**Remarque :** L’entrée `image` doit contenir exactement une image ; un lot est refusé. La vidéo est convertie en MP4 (H.264) avant l’envoi, les dimensions impaires sont recadrées pour devenir paires, et une vidéo de plus de 100 Mo est refusée.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `images` | Images à 25 i/s. Réglez fps de Save WEBM sur 25 ; la valeur par défaut est 24. | IMAGE |
| `mask` | 1 là où se trouve l’arrière-plan. Utilisez Join Image with Alpha et Save WEBM (codec vp9 uniquement) pour une vidéo transparente ; ajoutez Invert Mask avant Image Composite Masked. | MASK |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ViggleVideoRemixTransparentNode/fr.md)

---
**Source fingerprint (SHA-256):** `cb2985704f258f2f755abc152d230da166720a155ea2d8e85704b5da55190b05`
