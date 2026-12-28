# Étape de suréchantillonnage Direct3D-V3

Le nœud Direct3D-V3 Upsample Stage configure l’étape suivante de la cascade à partir du latent échantillonné de l’étape précédente : il décode le latent et voxélise le maillage à une résolution supérieure, en réutilisant les caractéristiques d’image de la première étape.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `positif` | Le conditionnement positif de l’étape précédente. | CONDITIONING | Oui | N/A |
| `échantillons` | Le latent échantillonné de l’étape précédente. | LATENT | Oui | N/A |
| `résolution` | Grille SDF de cette étape ; utilisez le modèle de même résolution (par défaut : `"1024"`). | COMBO | Oui | `"1024"`<br>`"1536"` |

**Remarque :** L’entrée positive doit provenir d’un nœud Direct3D-V3 Conditioning ou d’un Upsample Stage précédent, sinon le nœud lève une erreur.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `positif` | Conditionnement positif pour cette étape. | CONDITIONING |
| `négatif` | Conditionnement négatif pour cette étape. | CONDITIONING |
| `LATENT` | Le latent produit pour cette étape, à fournir à un échantillonneur ; le latent échantillonné est transmis à l’Upsample Stage suivant. | LATENT |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Direct3DV3UpsampleStage/fr.md)

---
**Source fingerprint (SHA-256):** `2cde6240d7960bac894d1783dffb9397108798f4e68ab4f79cd3fce62808dff7`
