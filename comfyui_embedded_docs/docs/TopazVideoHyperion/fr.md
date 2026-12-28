# Topaz Hyperion Video HDR & Bit Depth

Le nœud Topaz Hyperion Video HDR & Bit Depth convertit une vidéo SDR en HDR 10 bits, ou une vidéo 8 bits en 10 bits, avec Topaz Hyperion. La résolution et la fréquence d’images restent inchangées.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `video` | La vidéo d’entrée à convertir. Jusqu’à 9000 images. | VIDEO | Oui | - |
| `model` | Le mode de conversion Hyperion. `"Hyperion 3 HDR"` convertit une vidéo SDR en HDR 10 bits (PQ, BT.2020) ; `"Hyperion 3 Bit-Depth"` convertit une vidéo 8 bits en 10 bits et la conserve en SDR. | DYNAMIC_COMBO | Oui | `"Hyperion 3 HDR"`<br>`"Hyperion 3 Bit-Depth"` |

### Entrées Hyperion 3 Bit-Depth

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `banding_removal` | Force de la suppression du banding (par défaut : 0.5). | FLOAT | Oui | 0.0 à 1.0 (pas : 0.01) |
| `noise_removal` | Force de la suppression du bruit (par défaut : 0.0). | FLOAT | Oui | 0.0 à 1.0 (pas : 0.01) |
| `compression_removal` | Force de la suppression des artefacts de compression (par défaut : 0.5). | FLOAT | Oui | 0.0 à 1.0 (pas : 0.01) |

**Contraintes importantes :**

- `"Hyperion 3 HDR"` nécessite une entrée SDR : une vidéo HDR ou HDR PQ déclenche une erreur. Ce mode nécessite également au moins 10 images.
- La vidéo d’entrée peut contenir au maximum 9000 images.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `video` | La vidéo convertie. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TopazVideoHyperion/fr.md)

---
**Source fingerprint (SHA-256):** `463929747a4821c1f120181949abba798d03c9fdffeb2c3b5b310f9831a7dd29`
