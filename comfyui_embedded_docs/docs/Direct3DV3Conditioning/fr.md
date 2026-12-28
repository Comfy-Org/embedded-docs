# Conditionnement Direct3D-V3

Le nœud Direct3D-V3 Conditioning encode les images de référence et voxélise le maillage dans la structure creuse de la première étape Direct3D-V3. Les étapes sont 512, 1024 et 1536, chacune avec son propre modèle ; la cascade peut démarrer à n'importe laquelle d'entre elles, et le nœud Direct3D-V3 Upsample Stage configure les étapes ultérieures.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `clip_vision` | Modèle de vision DINOv3 ViT-H/16+ utilisé pour encoder les images. | CLIP_VISION | Oui | N/A |
| `résolution` | Grille SDF de cette étape ; utilisez le modèle de même résolution. Les images sont également encodées pour les étapes suivantes (par défaut : `"512"`). | COMBO | Oui | `"512"`<br>`"1024"`<br>`"1536"` |
| `maillage` | Le maillage grossier dans l'orientation de l'image de face. | MESH | Oui | N/A |
| `image_de_face` | L'image de face, alignée avec le maillage. Les rendus d'argile ou les images de carte de normales donnent le plus de détails de surface ; les détails uniquement peints dans une photo en couleur sont en grande partie perdus. | IMAGE | Oui | N/A |
| `mask_de_face` | Masque de premier plan, p. ex. issu de Remove Background. Sans masque, toute l'image constitue le sujet. | MASK | Non | N/A |
| `image_gauche` | Le côté gauche du personnage, vu bien en face, éclairé comme l'image de face. Chaque étape prédit également le maillage à partir de chaque vue supplémentaire, fusionné là où la surface fait face à cette vue. | IMAGE | Non | N/A |
| `mask_gauche` | Masque de premier plan de l'image de gauche. | MASK | Non | N/A |
| `image_arrière` | Le côté arrière du personnage, vu bien en face, éclairé comme l'image de face. Chaque étape prédit également le maillage à partir de chaque vue supplémentaire, fusionné là où la surface fait face à cette vue. | IMAGE | Non | N/A |
| `mask_arrière` | Masque de premier plan de l'image de dos. | MASK | Non | N/A |
| `image_droite` | Le côté droit du personnage, vu bien en face, éclairé comme l'image de face. Chaque étape prédit également le maillage à partir de chaque vue supplémentaire, fusionné là où la surface fait face à cette vue. | IMAGE | Non | N/A |
| `mask_droite` | Masque de premier plan de l'image de droite. | MASK | Non | N/A |
| `top_image` | Le dessus du personnage, vu directement par le dessus avec son dos en haut de l'image, éclairé comme l'image de face. Chaque étape prédit également le maillage à partir de chaque vue supplémentaire, fusionné là où la surface fait face à cette vue. | IMAGE | Non | N/A |
| `top_mask` | Masque de premier plan de l'image du dessus. | MASK | Non | N/A |
| `bottom_image` | Le dessous du personnage, vu directement par-dessous avec son dos en haut de l'image, éclairé comme l'image de face. Chaque étape prédit également le maillage à partir de chaque vue supplémentaire, fusionné là où la surface fait face à cette vue. | IMAGE | Non | N/A |
| `bottom_mask` | Masque de premier plan de l'image du dessous. | MASK | Non | N/A |

**Remarque :** Les entrées de vues supplémentaires (left, back, right, top, bottom) sont facultatives et marquées comme avancées. Les entrées de masque sont interpolées à la taille de l'image lorsqu'elles diffèrent. Utilisez le modèle dont la résolution correspond à l'étape sélectionnée.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `positif` | Conditionnement positif avec les images encodées et la structure creuse voxelisée de cette étape. | CONDITIONING |
| `négatif` | Conditionnement négatif pour cette étape. | CONDITIONING |
| `LATENT` | Le latent produit pour cette étape, à fournir à un échantillonneur ; le latent échantillonné est transmis au nœud Upsample Stage. | LATENT |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Direct3DV3Conditioning/fr.md)

---
**Source fingerprint (SHA-256):** `e3bf8f397b3581fbe08ce02e695516605fded4bf5d5698ff2362e0cff51b43ce`
