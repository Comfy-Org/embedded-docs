# ACE Music Flash Generate ABC

Crée une partition de chanson en notation ABC à partir d'une description et de paroles, ainsi qu'un plan YAML qui décrit l'arrangement. La partition et le plan sont renvoyés sous forme de texte modifiable, vous pouvez donc les lire, les corriger ou les réécrire avant tout rendu, et les deux peuvent être connectés au nœud ACE Music Flash Generate Music. Le modèle de langage ACE Music v1 Flash les écrit tous les deux, sauf si vous fournissez votre propre plan, auquel cas seule la partition est générée.

## Entrées

La sélection d'un `plan_mode` détermine si le plan est écrit par le modèle ici ou repris du texte que vous fournissez.

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `plan_mode` | Comment le plan YAML est produit : `generate` demande au modèle de langage d'écrire un plan, `use supplied plan` prend le plan que vous écrivez ou connectez à la place. | DYNAMIC_COMBO | Non | `"generate"`<br>`"use supplied plan"` |
| `clip` | Le modèle CLIP ACE Music Flash qui tokenise la description et les paroles et décode la partition et le plan générés. | CLIP | Oui | N/A |
| `caption` | Description de la musique à écrire, par exemple le genre, l'ambiance, les instruments et le tempo. Prend en charge l'entrée multiligne et les prompts dynamiques. | STRING | Oui | Texte quelconque |
| `lyrics` | Les paroles à mettre en musique. Prend en charge l'entrée multiligne et les prompts dynamiques. | STRING | Oui | Texte quelconque |
| `duration` | Durée en secondes qui est écrite dans le plan (par défaut : 30). La chanson rendue suit l'entrée `duration` de ACE Music Flash Generate Music, elle peut donc se terminer plus tôt que cette valeur. | FLOAT | Oui | 0.08 à 600 (pas : 0.04) |
| `seed` | La graine aléatoire qui contrôle la génération (par défaut : 0). | INT | Oui | 0 à 18446744073709551615 |
| `max_abc_tokens` | Nombre maximum de tokens dans la partition ABC générée (par défaut : 8192). Paramètre avancé. | INT | Oui | 1 à 8192 |
| `abc_temperature` | Température d'échantillonnage pour l'étape de partition. Des valeurs plus faibles donnent une partition plus prévisible (par défaut : 0.7). Paramètre avancé facultatif. | FLOAT | Non | 0.05 à 2.0 (pas : 0.05) |
| `abc_top_k` | Nombre de tokens de plus haute probabilité conservés par l'étape de partition (par défaut : 30). Paramètre avancé facultatif. | INT | Non | 1 à 1000 |
| `abc_top_p` | Probabilité d'échantillonnage par noyau pour l'étape de partition (par défaut : 0.9). Paramètre avancé facultatif. | FLOAT | Non | 0.01 à 1.0 (pas : 0.01) |
| `abc_repetition_penalty` | Pénalité de répétition appliquée par l'étape de partition (par défaut : 1.005). Paramètre avancé facultatif. | FLOAT | Non | 1.0 à 2.0 (pas : 0.005) |
| `abc_penalty_window` | Nombre de tokens récents vérifiés pour la répétition dans l'étape de partition (par défaut : 100). Zéro désactive la pénalité. Paramètre avancé facultatif. | INT | Non | 0 à 100 |
| `loop_depth` | Nombre de passages à travers les couches partagées du modèle de langage pour chaque token généré (par défaut : 2). Paramètre avancé facultatif. | INT | Non | 1 à 20 |

### Entrées de génération du plan

Ces entrées apparaissent lorsque `plan_mode` est défini sur `generate`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `plan_temperature` | Température d'échantillonnage pour l'étape de plan (par défaut : 1.0). | FLOAT | Non | 0.05 à 2.0 (pas : 0.05) |
| `plan_top_k` | Nombre de tokens de plus haute probabilité conservés par l'étape de plan (par défaut : 30). | INT | Non | 1 à 1000 |
| `plan_top_p` | Probabilité d'échantillonnage par noyau pour l'étape de plan (par défaut : 0.9). | FLOAT | Non | 0.01 à 1.0 (pas : 0.01) |
| `plan_repetition_penalty` | Pénalité de répétition appliquée par l'étape de plan (par défaut : 1.0). | FLOAT | Non | 1.0 à 2.0 (pas : 0.005) |
| `plan_penalty_window` | Nombre de tokens récents vérifiés pour la répétition dans l'étape de plan (par défaut : 0). Zéro désactive la pénalité. | INT | Non | 0 à 100 |

### Entrées d'utilisation du plan fourni

Ces entrées apparaissent lorsque `plan_mode` est défini sur `use supplied plan`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `plan` | Le plan YAML à utiliser. Écrivez-le en YAML de style bloc sans marqueur de fin de document (`...`), car un mapping de flux sur une seule ligne ou un `...` final échoue une fois la ligne `duration:` ajoutée, ou connectez la sortie `plan` d'un nœud ACE Music Flash Generate ABC séparé, car connecter la propre sortie de ce nœud crée un cycle de dépendance. Laissez-le vide et le modèle écrit un plan à la place. L'entrée `duration` remplace toute ligne `duration:` dans le plan (par défaut : vide). | STRING | Non | Texte multiligne |

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `abc` | La partition générée en notation ABC. Modifiez-la ou connectez-la à l'entrée `abc` de ACE Music Flash Generate Music. | STRING |
| `plan` | Le plan utilisé pour la chanson, avec sa ligne `duration:` définie sur la `duration` de ce nœud. En mode `generate`, ou lorsqu'un plan fourni est vide, le modèle de langage l'écrit ; sinon, c'est le plan que vous avez fourni. | STRING |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/AceMusicFlashGenerateABC/fr.md)

---
**Source fingerprint (SHA-256):** `e52c05757240d38b2947657c345bb151a6a2b29c421aca04d5150792c7ad64ea`
