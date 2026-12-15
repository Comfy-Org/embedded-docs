# Étape de suréchantillonnage Trellis2

Ce nœud prépare la deuxième passe d’échantillonnage de la forme à la résolution cible. Il augmente la résolution des coordonnées clairsemées à partir du latent de forme échantillonné et ajoute les métadonnées de l’étape au conditionnement.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `positif` | Le conditionnement positif (`positive`) auquel sont attachées les métadonnées de forme de l'étape de suréchantillonnage. | CONDITIONING | Oui | |
| `négatif` | Le conditionnement négatif (`negative`) auquel sont attachées les métadonnées de forme de l'étape de suréchantillonnage. | CONDITIONING | Oui | |
| `shape_latent` | La sortie LATENT du premier `KSampler` de l’étape de forme. | LATENT | Oui | |
| `vae` | Le VAE de forme de TRELLIS.2 qui décode le latent de forme en coordonnées clairsemées. | VAE | Oui | |
| `target_resolution` | Résolution de la grille de voxels après suréchantillonnage. Une valeur plus élevée peut améliorer les détails et nécessite davantage de VRAM. La valeur par défaut est 1024. | INT | Oui | 1024 - 2048 (pas 128) |

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `positif` | Conditionnement positif (`positive`) avec les métadonnées de forme de l'étape de suréchantillonnage attachées. | CONDITIONING |
| `négatif` | Conditionnement négatif (`negative`) avec les métadonnées de forme de l'étape de suréchantillonnage attachées. | CONDITIONING |
| `latent` | Latent rempli de zéros pour la deuxième passe d’échantillonnage de la forme. Il contient les coordonnées quantifiées, leur nombre par échantillon et la résolution nominale de la grille. | LATENT |

## Solution de contournement pour une résolution de structure de 64

`VaeDecodeStructureTrellis2` produit une grille de voxels de résolution 32 ou 64. `Trellis2ShapeStage` s’en sert pour préparer la première passe d’échantillonnage de la forme. `Trellis2UpsampleStage` applique quatre blocs de suréchantillonnage au latent de forme obtenu. Chaque bloc double la résolution. La grille intermédiaire de coordonnées clairsemées passe ainsi de 32 à 512 ou de 64 à 1024.

Dans ComfyUI v0.43.1, le nœud quantifie les coordonnées avec une échelle d’entrée fixe de 512. Sur la grille de 1024, certaines coordonnées peuvent alors sortir de la plage prévue et endommager le maillage. Le latent renvoyé indique une résolution nominale de grille de `target_resolution // 16` (64 pour une cible de 1024).

1. Contournez `Trellis2UpsampleStage` et la deuxième passe d’échantillonnage de la forme.
2. Reliez directement la sortie LATENT du premier `KSampler` de l’étape de forme à `VaeDecodeShapeTrellis.samples`.
3. Reliez le même VAE de forme de TRELLIS.2 à `VaeDecodeStructureTrellis2.vae` et à `VaeDecodeShapeTrellis.vae`.

L’absence de suréchantillonnage peut modifier le résultat. Le décodage direct peut encore produire un maillage très dense. Si nécessaire, réduisez le nombre de polygones avant les opérations gourmandes en mémoire.

Le test portait uniquement sur la géométrie. La génération de textures, le traitement des UV et le baking en 4K n’ont pas été testés et peuvent encore épuiser la mémoire disponible. Il n’est pas établi que l’écart d’échelle soit la seule cause de l’erreur de mémoire insuffisante (OOM) signalée.

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Trellis2UpsampleStage/fr.md)

---
**Source fingerprint (SHA-256):** `3a5f762a069731d7cc18fe60de3e65ebed3248d55b609e8767b640c1c7e203b8`
