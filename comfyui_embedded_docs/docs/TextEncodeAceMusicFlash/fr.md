# ACE Music Flash Generate Music

Transforme une description et des paroles en conditionnement audio pour le modèle ACE Music v1 Flash, en générant des jetons de musique à partir du texte et en indiquant combien de secondes d'audio ces jetons couvrent. Le conditionnement et la longueur renvoyée alimentent le chemin d'échantillonnage : connectez `seconds` à Empty ACE Music Flash Latent Audio pour que le latent vide corresponde à la musique générée.

## Entrées

La sélection d'un `plan_mode` détermine si le plan d'arrangement est écrit par le modèle ici ou repris à partir du texte que vous fournissez.

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `plan_mode` | Comment le plan YAML est produit : `generate` demande au modèle de langage d'écrire un plan, `use supplied plan` prend le plan que vous écrivez ou connectez à la place. | DYNAMIC_COMBO | Non | `"generate"`<br>`"use supplied plan"` |
| `clip` | Le modèle CLIP ACE Music Flash qui tokenise la description, les paroles et la partition, et encode les jetons de musique générés. | CLIP | Oui | N/A |
| `caption` | Description de la musique à générer, par exemple le genre, l'ambiance, les instruments et le tempo. Prend en charge l'entrée multiligne et les invites dynamiques. | STRING | Oui | Texte quelconque |
| `lyrics` | Les paroles à chanter. Prend en charge l'entrée multiligne et les invites dynamiques. | STRING | Oui | Texte quelconque |
| `duration` | Durée maximale en secondes. La chanson peut se terminer plus tôt (par défaut : 30). | FLOAT | Oui | 0.08 à 600 (pas : 0.04) |
| `seed` | La graine aléatoire qui contrôle la génération (par défaut : 0). | INT | Oui | 0 à 18446744073709551615 |
| `use_abc` | Générer une partition ici si l'entrée ABC est vide (par défaut : False). Paramètre avancé. | BOOLEAN | Oui | True<br>False |
| `abc` | Connectez la partition depuis Generate ABC, collez une partition ou laissez vide. Avec `use_abc` activé, une partition vide est générée ici ; avec `use_abc` désactivé, une partition vide donne de la musique sans partition (par défaut : vide). | STRING | Non | Texte multiligne |
| `music_temperature` | Température d'échantillonnage pour l'étape musicale. Des valeurs plus basses donnent une musique plus prévisible (par défaut : 1.0). Paramètre avancé facultatif. | FLOAT | Non | 0.05 à 2.0 (pas : 0.05) |
| `music_top_k` | Nombre de jetons de plus haute probabilité conservés par l'étape musicale (par défaut : 100). Paramètre avancé facultatif. | INT | Non | 1 à 1000 |
| `music_top_p` | Probabilité d'échantillonnage par noyau pour l'étape musicale (par défaut : 0.95). Paramètre avancé facultatif. | FLOAT | Non | 0.01 à 1.0 (pas : 0.01) |
| `music_repetition_penalty` | Pénalité de répétition appliquée par l'étape musicale (par défaut : 1.2). Paramètre avancé facultatif. | FLOAT | Non | 1.0 à 2.0 (pas : 0.005) |
| `music_penalty_window` | Nombre de jetons récents vérifiés pour la répétition dans l'étape musicale (par défaut : 50). Zéro désactive la pénalité. Paramètre avancé facultatif. | INT | Non | 0 à 100 |
| `abc_temperature` | Température d'échantillonnage pour l'étape de partition, utilisée lorsqu'une partition est générée ici (par défaut : 0.7). Paramètre avancé facultatif. | FLOAT | Non | 0.05 à 2.0 (pas : 0.05) |
| `abc_top_k` | Nombre de jetons de plus haute probabilité conservés par l'étape de partition (par défaut : 30). Paramètre avancé facultatif. | INT | Non | 1 à 1000 |
| `abc_top_p` | Probabilité d'échantillonnage par noyau pour l'étape de partition (par défaut : 0.9). Paramètre avancé facultatif. | FLOAT | Non | 0.01 à 1.0 (pas : 0.01) |
| `abc_repetition_penalty` | Pénalité de répétition appliquée par l'étape de partition (par défaut : 1.005). Paramètre avancé facultatif. | FLOAT | Non | 1.0 à 2.0 (pas : 0.005) |
| `abc_penalty_window` | Nombre de jetons récents vérifiés pour la répétition dans l'étape de partition (par défaut : 100). Zéro désactive la pénalité. Paramètre avancé facultatif. | INT | Non | 0 à 100 |
| `loop_depth` | Nombre de passages à travers les couches partagées du modèle de langage pour chaque jeton généré (par défaut : 2). Paramètre avancé facultatif. | INT | Non | 1 à 20 |

### Entrées de génération du plan

Ces entrées apparaissent lorsque `plan_mode` est réglé sur `generate`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `plan_temperature` | Température d'échantillonnage pour l'étape de planification (par défaut : 1.0). | FLOAT | Non | 0.05 à 2.0 (pas : 0.05) |
| `plan_top_k` | Nombre de jetons de plus haute probabilité conservés par l'étape de planification (par défaut : 30). | INT | Non | 1 à 1000 |
| `plan_top_p` | Probabilité d'échantillonnage par noyau pour l'étape de planification (par défaut : 0.9). | FLOAT | Non | 0.01 à 1.0 (pas : 0.01) |
| `plan_repetition_penalty` | Pénalité de répétition appliquée par l'étape de planification (par défaut : 1.0). | FLOAT | Non | 1.0 à 2.0 (pas : 0.005) |
| `plan_penalty_window` | Nombre de jetons récents vérifiés pour la répétition dans l'étape de planification (par défaut : 0). Zéro désactive la pénalité. | INT | Non | 0 à 100 |

### Entrées d'utilisation du plan fourni

Ces entrées apparaissent lorsque `plan_mode` est réglé sur `use supplied plan`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `plan` | Le plan YAML à utiliser. Écrivez-en un ou connectez la sortie `plan` de ACE Music Flash Generate ABC. Laissez-le vide et le modèle écrira un plan à la place, et l'entrée `duration` remplacera toute ligne `duration:` écrite dans le plan (par défaut : vide). | STRING | Non | Texte multiligne |

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `CONDITIONING` | Le conditionnement audio qui contient les jetons de musique générés pour le modèle. | CONDITIONING |
| `seconds` | Longueur de la musique générée en secondes, calculée à partir du nombre de codes audio générés. | FLOAT |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextEncodeAceMusicFlash/fr.md)

---
**Source fingerprint (SHA-256):** `b72934d8d9dd08caa3164eaf55f7fa5ada32a63153797709b2530b9683d62b47`
