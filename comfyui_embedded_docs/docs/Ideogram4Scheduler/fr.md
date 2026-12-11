# Planificateur Ideogram 4

Le nœud Ideogram 4 Scheduler génère une séquence de valeurs sigma (niveaux de bruit) pour le processus d’échantillonnage par diffusion, sur la base de la planification de référence Ideogram 4. Il crée une planification de bruit personnalisée qui s’adapte aux dimensions de l’image et permet un réglage fin via des paramètres statistiques.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `étapes` | Nombre d’étapes d’échantillonnage pour lesquelles générer la planification (par défaut : 20). La sortie contient `steps + 1` valeurs sigma. Utilisez 12 pour Ideogram 4.6. | INT | Oui | 1 à 200 |
| `largeur` | Largeur de l’image en pixels (par défaut : 1024). La résolution relative à une référence de 512×512 décale la planification du bruit. | INT | Oui | 256 à 8192 (pas : 16) |
| `hauteur` | Hauteur de l’image en pixels (par défaut : 1024). La résolution relative à une référence de 512×512 décale la planification du bruit. | INT | Oui | 256 à 8192 (pas : 16) |
| `mu` | Paramètre de moyenne de la distribution logit-normale, contrôlant le niveau de bruit central (par défaut : 0.0). Utilisez 1.25 pour Ideogram 4.6. | FLOAT | Oui | -10.0 à 10.0 (pas : 0.05) |
| `écart_type` | Paramètre d’écart type de la distribution logit-normale, contrôlant l’étendue des niveaux de bruit (par défaut : 1.75). Utilisez 2.25 pour Ideogram 4.6. | FLOAT | Oui | 0.1 à 5.0 (pas : 0.05) |
| `alpha` | Décalage de résolution de la moyenne de la planification, appliqué sous la forme `mu + alpha * log((width × height) / (512 × 512))` (par défaut : 0.5). Utilisez 0.25 pour Ideogram 4.6. | FLOAT | Non | 0.0 à 2.0 (pas : 0.05) |

Note : La planification est dérivée d’une distribution logit-normale sur le temps de référence. Le terme de résolution égal à `alpha * log((width × height) / (512 × 512))` est ajouté à `mu`, donc des images plus grandes ou plus petites décalent la planification par rapport à une référence de 512×512 pour la même valeur de `mu` ; avec `alpha` à 0, le terme est nul quelle que soit la taille de l’image. Ideogram 4 est la planification de référence ; pour Ideogram 4.6, utilisez `steps` 12, `mu` 1.25, `std` 2.25 et `alpha` 0.25.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `SIGMAS` | Un tenseur de valeurs sigma représentant la planification du bruit, de longueur égale à `steps + 1`. Les valeurs descendent d’un bruit élevé vers un bruit faible, la valeur finale étant fixée à 0.0 pour un débruitage complet. | SIGMAS |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram4Scheduler/fr.md)

---
**Source fingerprint (SHA-256):** `6a1a770ca8c23c5ac2e01c88a64d677a7fe127e57a24de9edf4853318efa8c51`
