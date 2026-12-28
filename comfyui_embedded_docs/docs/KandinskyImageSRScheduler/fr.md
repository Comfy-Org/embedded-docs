# Planificateur Kandinsky ImageSR

Le nœud Kandinsky ImageSR Scheduler construit la planification sigma pour Kandinsky ImageSR, qui affine une image agrandie en une seule étape Euler. Agrandissez l'image en bicubique selon `scale`, découpez-la en tuiles de 1024x1024 ou plus avec un chevauchement de 25 %, encodez-les avec le VAE FLUX.1, effectuez l'échantillonnage de l'étape unique, puis fusionnez les tuiles décodées avec le même chevauchement. Les tuiles plus grandes obtiennent un score légèrement supérieur et utilisent davantage de VRAM.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `échelle` | Facteur d'agrandissement de l'image, 4 pour toute valeur plus grande. Les valeurs entre 1, 2 et 4 interpolent entre les niveaux de référence (par défaut : 2.0). | FLOAT | Oui | 1.0 à 4.0 (pas : 0.01) |
| `créativité` | Une valeur plus élevée génère davantage de nouveaux détails. Les valeurs fractionnaires interpolent entre les niveaux de référence (par défaut : 4.0). | FLOAT | Oui | 0.0 à 8.0 (pas : 0.1) |

**Remarque :** `creativity` définit le sigma de départ de l'étape unique. La sortie est une planification à deux valeurs se terminant à zéro.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `SIGMAS` | Une planification sigma à deux valeurs pour l'étape Euler unique de Kandinsky ImageSR. | SIGMAS |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/KandinskyImageSRScheduler/fr.md)

---
**Source fingerprint (SHA-256):** `586cab5f56865ad4282f4f5aefc34e00318bfdd6f350889b4012172391c32ba9`
