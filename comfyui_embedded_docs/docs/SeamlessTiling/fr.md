# Pavage sans raccord

Permet au modèle de générer des images qui se raccordent de manière transparente en enroulant l'attention autour des bords de l'image. Associez-le à Seamless Tiling (VAE) pour que le décodage enroule également les bords.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `modèle` | Modèle à patcher. | MODEL | Oui | - |
| `tile_x` | Enrouler l'attention sur les bords gauche et droit (par défaut : True). | BOOLEAN | Oui | True / False |
| `tile_y` | Enrouler l'attention sur les bords supérieur et inférieur (par défaut : True). | BOOLEAN | Oui | True / False |

**Note :** Les modèles pris en charge sont Flux.1, Flux.3, Krea 2, Qwen Image et Qwen Image Edit, Qwen Image 2.1, Z-Image, Ideogram 4 et 4.6, MOSS-Image, MiniMax H3 (chaque image vidéo s'enroule) et MiniMax H3 Image. Lorsque `tile_x` et `tile_y` sont tous deux désactivés, le patch ne fait rien.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `model` | Le modèle patché avec l'enroulement des bords activé. | MODEL |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/SeamlessTiling/fr.md)

---
**Source fingerprint (SHA-256):** `95def701c14f4575da917f0e869bea1a679e05af08720f44d171d7bc86de336b`
