# Kling 4.5 Draft to Final

Rend un brouillon Kling 4.5 480p sous forme de la même vidéo en 1080p, avec les mêmes plans, mouvements et audio. Fournissez la sortie `draft_id` d'une exécution Kling 4.5 Text to Video ou Image to Video en 480p, ou un ID de brouillon collé. Chaque exécution est facturée à nouveau au tarif 1080p pour la durée du brouillon.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `model` | Sélecteur de modèle. `"kling-4.5-preview"` finalise les brouillons en 1080p. La sélection d'un modèle révèle ses entrées ci-dessous. | DYNAMIC_COMBO | Oui | `"kling-4.5-preview"` |

### Entrées kling-4.5-preview

Ces entrées apparaissent lorsque `model` est défini sur `"kling-4.5-preview"`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `draft_id` | La sortie `draft_id` d'une exécution Kling 4.5 Text to Video ou Image to Video en 480p, ou un ID de brouillon collé. Réglez le contrôle de graine de ce nœud Text to Video ou Image to Video sur fixe avant de générer le brouillon ; modifier le contrôle par la suite ne restaure pas la graine examinée, de sorte que l'exécution suivante génère un nouveau brouillon au lieu de réutiliser celui que vous avez examiné. Seul un brouillon généré par ce compte au cours des 14 derniers jours peut être finalisé. Par défaut : chaîne vide. | STRING | Oui | - |
| `resolution` | Résolution de la vidéo finale rendue. Kling 4.5 Draft to Final ne rend qu'en 1080p. | COMBO | Oui | `"1080p"` |

**Contraintes et comportement :**

* Le `draft_id` doit être une chaîne non vide.
* Seul un brouillon généré par le compte actuel au cours des 14 derniers jours peut être finalisé.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `video` | La vidéo générée, téléchargée depuis le fournisseur une fois la tâche terminée. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45DraftToFinalNode/fr.md)

---
**Source fingerprint (SHA-256):** `3b717e33919589b86b6da0ce1d31e932a4bca1b87c6b5c161ad786dcbac594e2`
