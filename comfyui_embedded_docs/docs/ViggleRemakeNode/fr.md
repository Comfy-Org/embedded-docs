# Viggle Remake

Remplace les personnes dans une vidéo par des personnages issus d'images avec Viggle Remake, en conservant le mouvement, la caméra, le timing et l'audio de la vidéo. Le coût est proportionnel à la durée de la vidéo conductrice. Trois modes contrôlent l'ampleur de la planification effectuée par le modèle avant le montage.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `vidéo` | La vidéo conductrice, jusqu'à 100 Mo : 5 à 16 s pour normal et planner, 5 à 60 s pour agent. La sortie est à 24 ips. | VIDEO | Oui | 5 à 16 secondes (planner, normal)<br>5 à 60 secondes (agent) |
| `mode` | planner planifie d'abord le montage, environ 736p. normal est le moins cher : 480p, un personnage, et il peut restyler la scène. agent laisse un agent IA piloter tout le montage, environ 736p, et accepte des vidéos jusqu'à 60 s. | DYNAMIC_COMBO | Oui | `"planner"`<br>`"normal"`<br>`"agent"` |

### Entrées planner

Ces entrées apparaissent lorsque `mode` est réglé sur `"planner"`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `characters` | Jusqu'à 10 personnages, une image chacun, numérotés dans l'ordre de connexion. | AUTOGROW | Oui | 1 à 10 images |
| `targets` | Une ligne par personnage, dans l'ordre : quelle personne il remplace, p. ex. 'la danseuse en rouge'. Laisser vide pour remplacer la personne principale par le personnage 1 ; les autres personnages sont alors inutilisés. Par défaut : chaîne vide. | STRING | Oui | - |
| `seed` | La graine contrôle si le nœud doit être ré-exécuté ; les résultats sont non déterministes quelle que soit la graine. Par défaut : 42. | INT | Oui | 0 à 2147483647 |

### Entrées normal

Ces entrées apparaissent lorsque `mode` est réglé sur `"normal"`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `character` | Remplace la personne principale de la vidéo. | IMAGE | Oui | - |
| `seed` | La graine contrôle si le nœud doit être ré-exécuté ; les résultats sont non déterministes quelle que soit la graine. Par défaut : 42. | INT | Oui | 0 à 2147483647 |

### Entrées agent

Ces entrées apparaissent lorsque `mode` est réglé sur `"agent"`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `characters` | Jusqu'à 10 personnages, une image chacun, numérotés dans l'ordre de connexion. | AUTOGROW | Oui | 1 à 10 images |
| `instruction` | Décrivez le montage en termes simples, p. ex. 'remplacer la danseuse en blanc par le premier personnage'. Par défaut : chaîne vide. | STRING | Oui | - |
| `seed` | La graine contrôle si le nœud doit être ré-exécuté ; les résultats sont non déterministes quelle que soit la graine. Par défaut : 42. | INT | Oui | 0 à 2147483647 |

**Contraintes et comportement :**

* Chaque entrée de personnage prend exactement une image ; un lot génère une erreur. Choisissez une image par entrée.
* La vidéo conductrice doit faire jusqu'à 100 Mo et durer 5 à 16 secondes en modes `planner` et `normal`, ou 5 à 60 secondes en mode `agent`.
* En mode `planner`, `targets` nécessite une ligne par personnage connecté ; plus de lignes que de personnages génère une erreur. Avec un `targets` vide, le personnage 1 remplace la personne principale.
* La sortie est à 24 ips.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `VIDEO` | La vidéo montée : la vidéo conductrice avec les personnes remplacées par les personnages que vous avez connectés. | VIDEO |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ViggleRemakeNode/fr.md)

---
**Source fingerprint (SHA-256):** `109b4d91000580f8b13211fd61b91e7b71ccd5483f085e92204dda4aace80c61`
