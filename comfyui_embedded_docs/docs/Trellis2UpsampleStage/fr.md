# Étape de suréchantillonnage Trellis2

Ce nœud suréchantillonne un latent de forme en coordonnées sparse de haute résolution et prépare la deuxième passe d'échantillonnage de l'étape de forme à la résolution cible. Il attache des métadonnées par étape au conditionnement afin que le modèle puisse les consommer pendant la génération.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `positif` | Le conditionnement positif auquel sont attachées les métadonnées de forme de l'étape de suréchantillonnage. | CONDITIONING | Oui | |
| `négatif` | Le conditionnement négatif auquel sont attachées les métadonnées de forme de l'étape de suréchantillonnage. | CONDITIONING | Oui | |
| `shape_latent` | Le latent de forme produit par le premier KSampler de l'étape de forme. | LATENT | Oui | |
| `vae` | Le VAE Trellis2 utilisé pour décoder le latent de forme en coordonnées sparse de haute résolution. | VAE | Oui | |
| `target_resolution` | Résolution voxel de la forme suréchantillonnée. Plus élevé = plus de détails, plus de VRAM. Par défaut : 1024. | INT | Oui | 1024 - 2048 (pas 128) |

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `positif` | Conditionnement positif avec les métadonnées de forme de l'étape de suréchantillonnage attachées. | CONDITIONING |
| `négatif` | Conditionnement négatif avec les métadonnées de forme de l'étape de suréchantillonnage attachées. | CONDITIONING |
| `latent` | Latent rempli de zéros préparé pour la deuxième passe d'échantillonnage de l'étape de forme à la résolution cible, portant les coordonnées suréchantillonnées, les nombres de coordonnées par échantillon et les métadonnées de résolution des coordonnées. | LATENT |

## Utilisation d’un latent de forme de résolution 64

Le décodeur de structure fournit une grille de voxels de résolution 32 ou 64. `Trellis2ShapeStage` utilise cette grille pour préparer la première passe d’échantillonnage de forme. `Trellis2UpsampleStage` applique quatre blocs de suréchantillonnage au latent de forme produit par le premier échantillonneur, ce qui donne une grille de 512 à partir d’une résolution de 32 ou une grille de 1024 à partir d’une résolution de 64. Le nœud utilise une échelle de coordonnées fixe de 512 : sur la grille de 1024, la quantification peut être incorrecte et endommager le maillage. 512 et 1024 sont les tailles de la grille intermédiaire de coordonnées clairsemées, pas celles de la grille du latent renvoyé. Dans ComfyUI v0.43.1, le latent renvoyé enregistre une résolution nominale de la grille de coordonnées de `target_resolution // 16` (par exemple, 1024 → 64).

Dans un flux de travail de résolution 64, contournez `Trellis2UpsampleStage` et la seconde passe d’échantillonnage de forme. Reliez la sortie LATENT du premier échantillonneur de forme à `VaeDecodeShapeTrellis.samples` et le VAE TRELLIS.2 approprié à `VaeDecodeShapeTrellis.vae`. Omettre le suréchantillonnage peut modifier le résultat. Le décodage direct peut néanmoins produire un maillage très dense ; simplifiez-le au besoin avant toute opération gourmande en mémoire. Les essais limités à la géométrie ne valident ni la génération de textures, ni le traitement UV, ni le baking 4K. Il n’est pas établi que l’écart d’échelle soit l’unique cause du manque de mémoire (OOM) signalé.

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Trellis2UpsampleStage/fr.md)

---
**Source fingerprint (SHA-256):** `0582579bfab487718d69789de508a5ec243d98a0e06ad7165c406154a64677d6`
