# Kling 4.5 Text to Video

Génère une vidéo avec audio à partir d'une invite textuelle avec le modèle Kling 4.5. En 480p, le résultat est un brouillon : connectez la sortie `draft_id` du nœud à Kling 4.5 Draft to Final pour générer la même vidéo en 1080p.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `model` | Sélecteur de modèle. `"kling-4.5-preview"` génère des brouillons 480p ou des versions finales 1080p, d'une durée de 3 à 45 secondes. La sélection d'un modèle affiche ses entrées ci-dessous. | DYNAMIC_COMBO | Oui | `"kling-4.5-preview"` |

### Entrées kling-4.5-preview

Ces entrées apparaissent lorsque `model` est défini sur `"kling-4.5-preview"`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Description textuelle de la vidéo à générer. Doit contenir au moins un caractère. | STRING | Oui | Texte multiligne |
| `resolution` | Résolution de la vidéo de sortie. Un résultat 480p est un brouillon : Kling 4.5 Draft to Final le transforme en la même vidéo en 1080p. Par défaut : `"480p"`. | COMBO | Oui | `"480p"`<br>`"1080p"` |
| `aspect_ratio` | Ratio d'aspect de la vidéo de sortie. Par défaut : `"16:9"`. | COMBO | Oui | `"16:9"`<br>`"9:16"`<br>`"1:1"`<br>`"21:9"`<br>`"4:3"`<br>`"3:4"` |
| `duration` | Durée de la vidéo générée en secondes. Par défaut : 5. | INT | Oui | 3 à 45 |
| `seed` | La graine contrôle si le nœud doit être réexécuté ; les résultats ne sont pas déterministes quelle que soit la graine. Par défaut : 42. | INT | Oui | 0 à 2147483647 |

**Contraintes et comportement :**

* Seuls les résultats 480p sont des brouillons. Lorsque `resolution` est défini sur `"1080p"`, déconnectez la sortie `draft_id` ; un `draft_id` lié génère une erreur.
* La sortie `draft_id` identifie la tâche afin qu'un résultat 480p puisse être généré ultérieurement en 1080p par Kling 4.5 Draft to Final.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `video` | La vidéo générée, téléchargée depuis le fournisseur une fois la tâche terminée. | VIDEO |
| `draft_id` | ID Kling d'un résultat 480p. Connectez cette sortie à Kling 4.5 Draft to Final pour générer la version finale 1080p. | STRING |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45TextToVideoNode/fr.md)

---
**Source fingerprint (SHA-256):** `564dac82fd84aba9fc4716c8d0eb0e1256e5cd7947e644ee12e18c18731045f6`
