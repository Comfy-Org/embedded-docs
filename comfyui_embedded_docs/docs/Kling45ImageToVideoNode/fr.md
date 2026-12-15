# Kling 4.5 Image to Video

Génère une vidéo avec audio qui commence sur une première image, se termine sur une dernière image, ou les deux, d’une durée de 3 à 45 secondes, à l’aide du modèle Kling 4.5. La vidéo adopte le rapport d’aspect de la première image, ou de la dernière image lorsqu’elle est la seule. À 480p, le résultat est un brouillon : connectez la sortie `draft_id` du nœud à Kling 4.5 Draft to Final pour générer la même vidéo en 1080p.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `model` | Sélecteur de modèle. `"kling-4.5-preview"` génère des brouillons 480p ou des versions finales 1080p, de 3 à 45 secondes. La sélection d’un modèle révèle ses entrées ci-dessous. | DYNAMIC_COMBO | Oui | `"kling-4.5-preview"` |

### Entrées kling-4.5-preview

Ces entrées apparaissent lorsque `model` est défini sur `"kling-4.5-preview"`. Au moins une des entrées d’image doit être connectée.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `first_frame` | Image facultative sur laquelle la vidéo démarre. | IMAGE | Non | - |
| `last_frame` | Image facultative sur laquelle la vidéo se termine. | IMAGE | Non | - |
| `prompt` | Description facultative du mouvement. Requise lorsque seul `last_frame` est connecté. Désignez les images connectées, dans l’ordre, par `@Image1` et `@Image2` ; un `last_frame` connecté seul est `@Image1`. Par défaut : chaîne vide. | STRING | Oui | Texte multiligne |
| `resolution` | Résolution de la vidéo de sortie. Un résultat 480p est un brouillon : Kling 4.5 Draft to Final le transforme en la même vidéo en 1080p. Par défaut : `"480p"`. | COMBO | Oui | `"480p"`<br>`"1080p"` |
| `duration` | Durée de la vidéo générée en secondes. Par défaut : 5. | INT | Oui | 3 à 45 |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats ne sont pas déterministes quelle que soit la graine. Par défaut : 42. | INT | Oui | 0 à 2147483647 |

**Contraintes et comportement :**

* Connectez `first_frame`, `last_frame`, ou les deux ; au moins une image est requise.
* Lorsque seul `last_frame` est connecté, un prompt doit être fourni.
* Chaque image doit mesurer au moins 300x300 pixels avec un rapport d’aspect compris entre 2:5 et 5:2.
* Un prompt qui mentionne `@ImageN` lève une erreur lorsque moins de N images sont connectées.
* Seuls les résultats 480p sont des brouillons. Lorsque `resolution` est défini sur `"1080p"`, déconnectez la sortie `draft_id` ; un `draft_id` lié lève une erreur.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `video` | La vidéo générée, téléchargée depuis le fournisseur une fois la tâche terminée. | VIDEO |
| `draft_id` | ID Kling d’un résultat 480p. Connectez-le à Kling 4.5 Draft to Final pour générer la version finale 1080p. | STRING |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45ImageToVideoNode/fr.md)

---
**Source fingerprint (SHA-256):** `dfa325f64d7385864852f2d9d415befb884c3cd70d5bc069ce089ce4bdd43f58`
