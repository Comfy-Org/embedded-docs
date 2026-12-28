# Décodage Direct3D-V3

Le nœud Direct3D-V3 Decode extrait la surface du SDF échantillonné avec Surface Nets, dans le repère du maillage d'entrée. Il reconvertit le latent produit par une étape d'échantillonnage Direct3D-V3 en un maillage.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `échantillons` | Lignes latentes SDF échantillonnées à décoder. Chaque ligne est placée dans le repère du maillage dont elle provient. | LATENT | Oui | N/A |

**Remarque :** Lorsque le lot contient une seule ligne latente, la sortie est un seul maillage ; plusieurs lignes sont regroupées dans un lot de maillages variable.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `maillage` | Le maillage de surface extrait. | MESH |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Direct3DV3Decode/fr.md)

---
**Source fingerprint (SHA-256):** `223113801987132073fcccecf5e5f90bd005c205508cd20283a253313c895c49`
