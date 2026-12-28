# Topaz Video Enhance

Le nœud Topaz Video Enhance met à l'échelle une vidéo en FullHD ou 4K avec un modèle Topaz Starlight ou Astra et peut fluidifier son mouvement grâce à l'interpolation d'images. Choisissez un `upscaler_model`, un `interpolation_model`, ou les deux ; le nœud envoie la vidéo à l'API Topaz et renvoie le résultat amélioré.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `video` | Vidéo d'entrée à traiter. | VIDEO | Oui | - |
| `upscaler_model` | Modèle utilisé pour mettre la vidéo à l'échelle. Chaque option affiche ses propres sous-paramètres ci-dessous ; sélectionner `"Disabled"` désactive la mise à l'échelle et ne laisse que l'interpolation d'images. | DYNAMIC_COMBO | Oui | `"Starlight 2.7"`<br>`"Starlight Fast 3"`<br>`"Astra 2"`<br>`"Disabled"` |
| `interpolation_model` | Modèle utilisé pour interpoler les images. Sélectionner `"Disabled"` désactive l'interpolation. | DYNAMIC_COMBO | Oui | `"Disabled"`<br>`"apo-8"` |

Les sections ci-dessous listent les sous-paramètres affichés pour chaque option non désactivée.

### Entrées Starlight 2.7

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `upscaler_resolution` | Résolution de sortie cible de la mise à l'échelle. La 4K est limitée à 2000 images d'entrée. | COMBO | Oui | `"FullHD (1080p)"`<br>`"4K (2160p)"` |
| `sharpness` | Netteté de la mise à l'échelle ; des valeurs plus faibles donnent un rendu plus doux (par défaut : 5). | INT | Oui | 1 à 5 |

### Entrées Starlight Fast 3

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `upscaler_resolution` | Résolution de sortie cible de la mise à l'échelle. | COMBO | Oui | `"FullHD (1080p)"`<br>`"4K (2160p)"` |

### Entrées Astra 2

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `upscaler_resolution` | Résolution de sortie cible de la mise à l'échelle. Astra 2 est limité à 1500 images d'entrée. | COMBO | Oui | `"FullHD (1080p)"`<br>`"4K (2160p)"` |
| `creativity` | 0 reste fidèle à la source, 1 ajoute le plus de nouveaux détails (par défaut : 0.5). | FLOAT | Oui | 0.0 à 1.0 (pas : 0.1) |
| `prompt` | Décrivez ce qui se trouve dans la vidéo au lieu de donner des instructions (par défaut : vide). | STRING | Oui | Texte multiligne |
| `sharp` | Netteté de la source avant la mise à l'échelle : 0 la floute, 0.5 la laisse inchangée, 1 l'accentue (par défaut : 0.5). Paramètre avancé. | FLOAT | Oui | 0.0 à 1.0 (pas : 0.01) |
| `realism` | Rapproche le résultat du réalisme photographique ; 0 utilise la valeur par défaut du modèle (par défaut : 0.0). Paramètre avancé. | FLOAT | Oui | 0.0 à 1.0 (pas : 0.01) |

### Entrées apo-8

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `interpolation_frame_rate` | Fréquence d'images de sortie (par défaut : 60). | INT | Oui | 15 à 240 |
| `interpolation_slowmo` | Facteur de ralenti appliqué à la vidéo d'entrée. Par exemple, 2 rend la sortie deux fois plus lente et double la durée (par défaut : 1). Paramètre avancé. | INT | Oui | 1 à 16 |
| `interpolation_duplicate` | Analyse l'entrée pour détecter les images en double et les supprimer (par défaut : False). Paramètre avancé. | BOOLEAN | Oui | False<br>True |
| `interpolation_duplicate_threshold` | Sensibilité de détection des images en double (par défaut : 0.01). Paramètre avancé. | FLOAT | Oui | 0.001 à 0.1 (pas : 0.001) |

**Contraintes importantes :**

- Au moins l'un des paramètres `upscaler_model` ou `interpolation_model` doit être activé ; si les deux sont sur `"Disabled"`, le nœud lève une erreur.
- `"Starlight Fast 3"` et `"Astra 2"` ne prennent pas en charge les vidéos HDR. Utilisez `"Starlight 2.7"` ou connectez une vidéo SDR.
- `"Starlight 2.7"` en `"4K (2160p)"` est limité à 2000 images d'entrée.
- `"Astra 2"` est limité à 1500 images d'entrée et son `prompt` accepte au maximum 2000 caractères.
- `"FullHD (1080p)"` limite le petit côté de la sortie à 1080 pixels et le grand côté à 1920 pixels, tandis que `"4K (2160p)"` les limite à 2160 et 3840 pixels. La sortie conserve le rapport d'aspect de l'entrée, est mise à l'échelle pour respecter ces limites, et sa largeur et sa hauteur sont arrondies aux nombres pairs.
- Plusieurs paramètres (`sharp`, `realism`, `interpolation_slowmo`, `interpolation_duplicate`, `interpolation_duplicate_threshold`) sont marqués comme avancés dans l'interface et peuvent être masqués par défaut.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `video` | Vidéo améliorée après application des filtres de mise à l'échelle et d'interpolation sélectionnés. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TopazVideoEnhanceV3/fr.md)

---
**Source fingerprint (SHA-256):** `6b426bd071edcaeced19fe66cb78807f50fd8e50a2ad61a0a6239b052557b0f2`
