# Générer du texte

Le nœud Generate Text utilise un modèle CLIP pour produire du texte à partir d'un prompt. Contrairement à l'ancien nœud à pièce jointe unique, il accepte des piles extensibles d'images, de vidéos et de fichiers audio comme contexte supplémentaire, ce qui permet d'alimenter tout un ensemble de références dans un seul nœud. Vous contrôlez la longueur de sortie, l'utilisation ou non de l'échantillonnage, ainsi que l'application ou non du template de chat et du mode de réflexion propres au modèle. Un état de modèle connecté transporte une conversation d'un tour à l'autre.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `clip` | Le modèle CLIP utilisé pour tokeniser le prompt et générer le texte. | CLIP | Oui | - |
| `prompt` | Le prompt qui guide la génération. Prend en charge plusieurs lignes et les prompts dynamiques (par défaut : chaîne vide). | STRING | Oui | - |
| `images` | Groupe extensible de 50 images maximum, `image1` à `image50`, utilisées comme contexte visuel pour le modèle. | AUTOGROW | Non | 0 à 50 images |
| `vidéos` | Groupe extensible de 100 entrées vidéo maximum, `video1` à `video100`. Chaque vidéo est un lot de trames supposées à 24 FPS et sous-échantillonnées en interne au taux d'images du modèle. | AUTOGROW | Non | 0 à 100 vidéos |
| `audio` | Groupe extensible de 100 entrées audio maximum, `audio1` à `audio100`, utilisées comme contexte audio pour le modèle. | AUTOGROW | Non | 0 à 100 fichiers audio |
| `max_length` | Nombre maximal de tokens à générer (par défaut : 512). | INT | Oui | 1 à 32768 |
| `sampling_mode` | `on` échantillonne la sortie et révèle les paramètres d'échantillonnage ci-dessous. `off` génère de manière gloutonne sans échantillonnage aléatoire. | DYNAMIC_COMBO | Oui | `"on"`<br>`"off"` |
| `réflexion` | Fonctionne en mode réflexion si le modèle le prend en charge (par défaut : False). | BOOLEAN | Non | True ou False |
| `use_default_template` | Utilise le prompt système ou le template de chat intégré si le modèle en dispose (par défaut : True). Paramètre avancé. | BOOLEAN | Non | True ou False |
| `mtp` | Décodage spéculatif. `"auto"` utilise le MTP natif adaptatif lorsqu'il est disponible ou, à défaut, le brouillon DFlash intégré lorsqu'il existe, et adapte la profondeur et l'étendue du brouillon aux correspondances de tokens et au coût d'exécution observés, `"2"` à `"5"` fixent une profondeur de brouillon constante, et les modes `tree` fixent à la fois l'étendue et la profondeur. `"dflash8"` et `"dflash16"` fixent la largeur de vérification DFlash intégrée, et `"dflash auto"` bascule de manière adaptative entre elles. `"off"` utilise la génération ordinaire. Les modes MTP natifs n'ont aucun effet sur les checkpoints sans poids MTP. `"dflash8"`, `"dflash16"` et `"dflash auto"` ont besoin d'un checkpoint avec un brouillon DFlash et lèvent une erreur sans lui (un brouillon DFlash fonctionne même sans tête MTP native), et `"dflash16"` nécessite aussi un backend avec prise en charge de la vérification sur 16 lignes. La sortie échantillonnée diffère de la génération ordinaire pour la même graine (par défaut : `"auto"`). | COMBO | Non | `"auto"`<br>`"off"`<br>`"dflash8"`<br>`"dflash16"`<br>`"dflash auto"`<br>`"2"`<br>`"3"`<br>`"4"`<br>`"5"`<br>`"tree2s1"`<br>`"tree2s2"`<br>`"tree3s1"`<br>`"tree4s1m8"` |
| `system_prompt` | Remplace le prompt système dans le template de chat du modèle. Ignoré lorsque le template par défaut n'est pas utilisé. Connectez une entrée STRING au lieu de saisir dans le nœud (par défaut : vide). | STRING | Non | - |
| `état du modèle` | Poursuit la conversation détenue par cet état de modèle et l'étend avec ce tour. Le prompt doit être un tour de texte unique. | MODEL_STATE | Non | - |

### Paramètres d'échantillonnage (lorsque `sampling_mode` vaut `"on"`)

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `temperature` | Contrôle le caractère aléatoire de la sortie. Des valeurs plus faibles rendent la sortie plus prévisible, des valeurs plus élevées la rendent plus créative (par défaut : 0.7). | FLOAT | Oui | 0.01 à 2.0 |
| `top_k` | Limite le bassin d'échantillonnage aux K tokens suivants les plus probables. Une valeur de 0 désactive le filtre (par défaut : 64). | INT | Oui | 0 à 1000 |
| `top_p` | Échantillonnage par noyau : conserve le plus petit ensemble de tokens les plus probables dont la probabilité cumulée atteint cette valeur (par défaut : 0.95). | FLOAT | Oui | 0.0 à 1.0 |
| `min_p` | Probabilité minimale qu'un token doit atteindre pour rester dans le bassin (par défaut : 0.05). | FLOAT | Oui | 0.0 à 1.0 |
| `repetition_penalty` | Pénalise les tokens qui ont déjà été générés afin de réduire les répétitions. Une valeur de 1.0 n'applique aucune pénalité (par défaut : 1.05). | FLOAT | Oui | 0.0 à 5.0 |
| `presence_penalty` | Pénalise les nouveaux tokens selon qu'ils sont déjà apparus dans le texte, encourageant le modèle à aborder de nouveaux sujets (par défaut : 0.0). | FLOAT | Oui | 0.0 à 5.0 |
| `seed` | Nombre utilisé pour initialiser le générateur de nombres aléatoires afin d'obtenir des résultats reproductibles (par défaut : 0). | INT | Oui | 0 à 18446744073709551615 |

**Remarque :** Connectez un `model_state` renvoyé par un tour précédent, ou par Save Model State, pour poursuivre une conversation : le tour est ajouté à cet état et une copie est renvoyée, de sorte que le même état peut être réutilisé. Lorsque l'état contient déjà une conversation, `system_prompt` n'est pas envoyé à nouveau.

**Remarque :** Les paramètres d'échantillonnage ci-dessus n'existent que lorsque `sampling_mode` vaut `"on"`. Avec `"off"`, le nœud génère du texte sans échantillonnage aléatoire et les paramètres sont masqués.

**Remarque :** Lorsque la sortie du modèle ouvre un bloc de raisonnement avec `<think>`, le nœud le sépare : `generated_text` contient la réponse et `thinking` contient le raisonnement avec la balise d'ouverture supprimée. Sinon, `generated_text` contient tout ce que le modèle a produit et `thinking` est vide. Le raisonnement qui a été coupé par `max_length` reste dans `generated_text`.

## Sorties

| Nom de sortie | Description | Type de données |
| --- | --- | --- |
| `texte généré` | Le texte généré par le modèle, avec tout bloc de raisonnement séparé dans la sortie `thinking`. | STRING |
| `réflexion` | Le bloc de raisonnement produit par le modèle, avec la balise d'ouverture `<think>` supprimée. Vide lorsque le modèle n'a produit aucun bloc de raisonnement. | STRING |
| `état du modèle` | Une copie de l'état d'entrée étendue par ce tour ; l'entrée reste telle qu'elle était. | MODEL_STATE |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TextGenerateV2/fr.md)

---
**Source fingerprint (SHA-256):** `714f5044d4b47be63287151e9e2fe1f0986d69d1e92aaef0e47333e823aad287`
