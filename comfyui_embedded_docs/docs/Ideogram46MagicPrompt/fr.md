# Ideogram 4.6 Magic Prompt

Le nœud Ideogram 4.6 Magic Prompt développe un prompt court en une légende JSON structurée que lit Ideogram 4.6, en sollicitant le LoRA magic prompt conformément à son entraînement. Connectez des images de référence pour écrire à la place une légende d'instruction de modification ; la première image est celle qui est modifiée. La légende est renvoyée sous forme de chaîne JSON sur une seule ligne pour un encodeur de texte qui s'exécute sans le LoRA.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `clip` | Qwen3-VL-8B avec le LoRA magic prompt appliqué. Encodez la légende avec l'encodeur de texte sans le LoRA. | CLIP | Oui | N/A |
| `prompt` | Le prompt court à développer, ou la demande de modification lorsque des images de référence sont connectées. Prend en charge l'entrée multiligne et les prompts dynamiques. | STRING | Oui | Texte quelconque |
| `width` | Largeur de sortie. Seul son rapport d'aspect est utilisé, et uniquement lorsqu'aucune image de référence n'est connectée. Sans largeur ni hauteur, la passe de légende choisit elle-même le cadrage. | INT | Non | 16 à 16384 (pas : 16) |
| `height` | Hauteur de sortie. Seul son rapport d'aspect est utilisé, et uniquement lorsqu'aucune image de référence n'est connectée. | INT | Non | 16 à 16384 (pas : 16) |
| `seed` | La graine utilisée pour échantillonner la légende (par défaut : 0). | INT | Oui | 0 à 18446744073709551615 |
| `max_length` | Nombre maximal de tokens générés par passe de légende (par défaut : 2048). Entrée avancée. | INT | Oui | 1 à 32768 |
| `temperature` | Température d'échantillonnage ; 0 utilise un décodage glouton (par défaut : 0.7). Les valeurs par défaut correspondent aux paramètres d'échantillonnage du LoRA. Entrée avancée. | FLOAT | Oui | 0.0 à 2.0 (pas : 0.01) |
| `top_k` | Seuil d'échantillonnage top-k (par défaut : 20). Entrée avancée. | INT | Oui | 0 à 1000 |
| `top_p` | Seuil d'échantillonnage top-p (par défaut : 0.8). Entrée avancée. | FLOAT | Oui | 0.0 à 1.0 (pas : 0.01) |
| `images` | Images de référence extensibles ; la première est l'image en cours de modification et l'ordre correspond à la chaîne ReferenceLatent. | AUTOGROW | Non | 0 à 50 images |

**Remarque :** Le rapport d'aspect de `width` et `height` est réduit à sa plus simple expression et borné entre 1:6 et 6:1, la plage sur laquelle le LoRA a été entraîné. Sans images de référence, le nœud interroge le modèle deux fois : une première fois pour un brief structuré dans le rapport d'aspect demandé, puis pour la légende JSON, de sorte que `max_length` s'applique à chaque passe.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `caption` | La légende JSON structurée sous forme de chaîne sur une seule ligne. Sans images de référence, elle contient `high_level_description` et `compositional_deconstruction` ; avec des images de référence, elle contient `instruction_caption` avec les listes de modifications et d'éléments à conserver. | STRING |

## Contraintes et limitations

- Le nœud lève une erreur lorsque le modèle ne renvoie pas de JSON valide. Choisissez une autre graine ou augmentez `max_length`.
- Avec des images de référence, le rapport d'aspect du canevas cible indiqué par le modèle n'est pas lu : la taille de sortie provient du latent.
- Les boîtes englobantes et les autres champs de coordonnées sont supprimés de la légende, et le texte présent sur les objets reste un élément distinct.

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46MagicPrompt/fr.md)

---
**Source fingerprint (SHA-256):** `ff4445dcd86da8dad46ea7fb52a5bfa1b4303048203aaec5b20792a603dd38c5`
