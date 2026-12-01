# Bria Upscale Exact

Agrandissez une image jusqu’à 4x avec Bria Upscale Exact, qui conserve les détails d’origine au lieu d’inventer de nouvelles textures. Les entrées jusqu’à 16,8 mégapixels sont acceptées et le résultat peut atteindre 70 mégapixels.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `image` | L’image à agrandir. Exactement une image par exécution ; un lot est rejeté. | IMAGE | Oui | Image unique |
| `upscale_factor` | Facteur par lequel la largeur et la hauteur de l’image sont chacune multipliées. La sortie est limitée à 70 mégapixels. (par défaut : 2.0) | FLOAT | Oui | 1.0 à 4.0 (pas : 0.1) |
| `seed` | La graine contrôle les détails fins ajoutés par le modèle ; la même graine, la même image et les mêmes réglages donnent le même résultat. (par défaut : 42) | INT | Oui | 1 à 4294967295 |
| `auto_downscale` | Abaisse le facteur lorsque la sortie dépasserait 70 mégapixels, et réduit d’abord les images de plus de 16,8 mégapixels. (par défaut : False) | BOOLEAN | Oui | True<br>False |
| `moderation` | Paramètres de modération. En le définissant sur `"true"`, cela révèle `visual_input_moderation` et `visual_output_moderation`, tous deux désactivés par défaut. | DYNAMIC_COMBO | Oui | `"false"`<br>`"true"` |

Lorsque `moderation` est défini sur `"true"`, deux sous-options apparaissent :

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `visual_input_moderation` | Activer la modération Bria de l’image téléversée ; les images bloquées sont rejetées pendant le traitement. (par défaut : False) | BOOLEAN | Oui | True<br>False |
| `visual_output_moderation` | Modérer l’image agrandie avant qu’elle ne soit renvoyée. (par défaut : False) | BOOLEAN | Oui | True<br>False |

**Contraintes :**

* L’entrée image doit contenir exactement une image. Connectez une image unique, pas un lot.
* Le côté le plus court de l’image doit mesurer au moins 256 pixels, et le rapport d’aspect peut être au maximum de 15,9:1. Recadrez d’abord les images extrêmement allongées, sinon le nœud s’arrête avec une erreur.
* Les images de plus de 16,8 mégapixels (4096x4096) provoquent une erreur, sauf si `auto_downscale` est activé ; dans ce cas, l’image est réduite avant d’être agrandie.
* Un résultat de plus de 70 mégapixels provoque une erreur, sauf si `auto_downscale` est activé ; dans ce cas, le facteur est abaissé automatiquement.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `IMAGE` | L’image agrandie. | IMAGE |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/BriaUpscaleExact/fr.md)

---
**Source fingerprint (SHA-256):** `742dea806e8fd2ac108a17f4e9c75498b26eff92c4982de7b4b7ecbb4e6253a8`
