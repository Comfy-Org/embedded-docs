# VEED Fabric 2.0

Transforme une image fixe et une piste audio de parole en une vidéo parlante avec synchronisation labiale grâce à VEED Fabric 2.0. Conçu pour les longues prises, jusqu'à 5 minutes ; la vidéo dure aussi longtemps que l'audio.

## Entrées

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `image` | Image avec un visage clairement visible. La vidéo est en 16:9, 9:16, 1:1 ou proche de 3:2 ou 2:3 ; l'image est recadrée au format le plus proche parmi ceux-ci. | IMAGE | Oui | - |
| `audio` | Parole à synchroniser, de 1 à 300 secondes. Définit la durée de la vidéo. | AUDIO | Oui | 1 à 300 secondes |
| `resolution` | Résolution de sortie. Par défaut : `"1080p"`. | COMBO | Oui | `"720p"`<br>`"1080p"`<br>`"2k"` |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats sont non déterministes quelle que soit la graine. Par défaut : 42. | INT | Oui | 0 à 2147483647 |

**Contraintes et comportement :**

* La piste audio de parole doit durer entre 1 et 300 secondes ; la vidéo dure aussi longtemps que l'audio.
* L'image est recadrée au rapport d'aspect pris en charge le plus proche : 16:9, 9:16, 1:1, 3:2 ou 2:3.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `VIDEO` | La vidéo parlante : l'image d'entrée animée pour correspondre à la piste audio de parole. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/VeedFabric2Node/fr.md)

---
**Source fingerprint (SHA-256):** `47a63f668e3a532db689874bd6e6b60c8ce62043cafdc5c77dff67d83faf509c`
