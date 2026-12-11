# Ideogram 4.6 Magic Prompt

Le nœud Ideogram 4.6 Magic Prompt développe une invite courte en la légende JSON structurée que lit Ideogram 4.6, en sollicitant le LoRA magic prompt de la manière dont il a été entraîné. Connectez des images de référence pour rédiger à la place une légende d'instruction de modification ; la première image est celle qui est modifiée. La légende est renvoyée sous forme de chaîne JSON sur une seule ligne, destinée à un encodeur de texte qui s'exécute sans le LoRA.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `clip` | Qwen3-VL-8B avec le LoRA magic prompt appliqué. Encodez la légende avec l'encodeur de texte sans le LoRA. | CLIP | Oui | N/A |
| `invite` | L'invite courte à développer, ou la requête de modification lorsque des images de référence sont connectées. Prend en charge une saisie multiligne et les invites dynamiques. | STRING | Oui | Texte quelconque |
| `largeur` | Largeur de sortie. Seul son rapport d'aspect est utilisé, et uniquement lorsque `largeur` et `hauteur` sont tous deux définis et qu'aucune image de référence n'est connectée. Si l'une des deux valeurs manque, la passe de légende choisit elle-même le cadrage et la valeur fournie est ignorée. | INT | Non | 16 à 16384 (pas : 16) |
| `hauteur` | Hauteur de sortie. Seul son rapport d'aspect est utilisé, et uniquement lorsque `largeur` et `hauteur` sont tous deux définis et qu'aucune image de référence n'est connectée. | INT | Non | 16 à 16384 (pas : 16) |
| `graine` | Graine utilisée pour échantillonner la légende (par défaut : 0). | INT | Oui | 0 à 18446744073709551615 |
| `longueur_max` | Nombre maximal de jetons générés par passe de légende (par défaut : 2048). Entrée avancée. | INT | Oui | 1 à 32768 |
| `température` | Température d'échantillonnage ; 0 utilise un décodage glouton (par défaut : 0.7). Les valeurs par défaut sont les paramètres d'échantillonnage du LoRA. Entrée avancée. | FLOAT | Oui | 0.0 à 2.0 (pas : 0.01) |
| `top_k` | Seuil de coupure d'échantillonnage top-k (par défaut : 20). Entrée avancée. | INT | Oui | 0 à 1000 |
| `top_p` | Seuil de coupure d'échantillonnage top-p (par défaut : 0.8). Entrée avancée. | FLOAT | Oui | 0.0 à 1.0 (pas : 0.01) |
| `images` | Emplacements d'images de référence extensibles, jusqu'à 50 ; la première est l'image en cours de modification et l'ordre correspond à la chaîne ReferenceLatent. Un emplacement peut contenir un lot d'images, et chaque image du lot compte comme sa propre référence. | AUTOGROW | Non | 0 à 50 emplacements |

**Remarque :** Le rapport d'aspect de `largeur` et `hauteur` est réduit à ses termes les plus simples et limité entre 1:6 et 6:1, la plage sur laquelle le LoRA a été entraîné. Sans images de référence, le nœud interroge le modèle deux fois : une fois pour une consigne structurée dans le rapport d'aspect demandé, puis pour la légende JSON ; `longueur_max` s'applique donc à chaque passe.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `caption` | La légende JSON structurée sous forme de chaîne sur une seule ligne. Sans images de référence, elle contient normalement `high_level_description` et `compositional_deconstruction` ; avec des images de référence, elle contient normalement `instruction_caption` avec les listes de modifications et d'éléments à conserver. Le JSON renvoyé n'est pas validé : ces champs ou listes peuvent donc être absents. | STRING |

## Contraintes et limitations

- Le nœud lève une erreur lorsque le modèle ne renvoie aucun JSON valide. Choisissez une autre graine ou augmentez `longueur_max`.
- Avec des images de référence, le rapport de canevas cible indiqué par le modèle n'est pas lu : la taille de sortie provient du latent.
- Le texte sur objet reste son propre élément. Pour une légende texte-vers-image, le nœud supprime le `aspect_ratio` de premier niveau et le champ `bbox` de chaque élément, et avec des images de référence les listes d'instructions ne conservent que leurs entrées `type` et `desc`. Les autres champs renvoyés par le modèle sont conservés.

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Ideogram46MagicPrompt/fr.md)

---
**Source fingerprint (SHA-256):** `ff4445dcd86da8dad46ea7fb52a5bfa1b4303048203aaec5b20792a603dd38c5`
