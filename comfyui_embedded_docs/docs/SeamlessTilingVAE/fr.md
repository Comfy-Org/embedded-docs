# Pavage sans raccord (VAE)

Il crée un VAE qui encode et décode en repliant les bords de l'image sur eux-mêmes, afin que les images pavées ne présentent aucune couture. À utiliser conjointement avec Seamless Tiling, qui adapte le modèle de la même manière.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `vae` | VAE à adapter. | VAE | Oui | - |
| `tile_x` | Replier les bords gauche et droit (par défaut : True). | BOOLEAN | Oui | True / False |
| `tile_y` | Replier les bords supérieur et inférieur (par défaut : True). | BOOLEAN | Oui | True / False |

**Remarque :** Définissez les deux options sur false lorsque l'image ne doit pas être pavée, afin que ses bords opposés ne se mélangent pas l'un dans l'autre.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `vae` | Le VAE adapté avec le repliement des bords activé. | VAE |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/SeamlessTilingVAE/fr.md)

---
**Source fingerprint (SHA-256):** `bfbdf592d3f211b00dbbbef603765e74b158d8a6d4ddfea2137aeb86747fdf8c`
