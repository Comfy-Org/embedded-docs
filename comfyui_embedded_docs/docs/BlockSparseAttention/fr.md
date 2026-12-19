# Attention clairsemée par blocs du modèle

Le nœud **Block Sparse Attention** modifie un modèle afin que ses couches d'attention se concentrent uniquement sur les parties les plus pertinentes de l'entrée au lieu de tout traiter en une seule fois, ce qui réduit le travail de calcul nécessaire pour les longues séquences. Les économies augmentent avec la longueur de la séquence, car les séquences courtes sont généralement plus rapides avec une attention normale (dense).

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `model` | Le modèle à patcher. | MODEL | Oui | N/A |
| `selection` | Méthode utilisée pour choisir les blocs de clés pour une attention complète au niveau des tokens (affichée sous le nom `method`). <br>`spark-attn` : Spark-Attn (arXiv:2611.24256) ne nécessite pas d'entraînement ; il regroupe les tokens de chaque tête afin que chaque bloc contienne des clés similaires, conserve exactement un pourcentage fixe de blocs de clés et résume le reste par ligne de requête.<br>`sol-attn` : Sparsifying Online Attention utilise un seuil adaptatif sans entraînement pour chaque tête d'attention et chaque bloc de requêtes.<br>`sla` : Sparse-Linear Attention conserve un pourcentage fixe des blocs de clés ayant les meilleurs scores ; à utiliser uniquement avec des poids de modèle entraînés pour ce motif.<br>`vsa` : Video Sparse Attention (FastVideo) utilise un tuilage vidéo 3D et une branche d'attention grossière apprise ; nécessite des poids de modèle entraînés avec VSA, comme FastH3. | DYNAMIC_COMBO | Oui | `"spark-attn"`<br>`"sol-attn"`<br>`"sla"`<br>`"vsa"` |
| `start_percent` | Point de pourcentage à partir duquel l'attention parcimonieuse commence. Avant ce point, l'attention reste dense. Par défaut : 0.0. | FLOAT | Non | min : 0.0, max : 1.0, pas : 0.01 |
| `end_percent` | Point de pourcentage auquel l'attention parcimonieuse se termine. Après ce point, l'attention redevient dense. Par défaut : 1.0. | FLOAT | Non | min : 0.0, max : 1.0, pas : 0.01 |
| `dense_blocks` | Blocs Transformer qui s'exécutent toujours en mode dense, p. ex. '0, 1, 47-49'. Par défaut : "" (vide). Entrée avancée. | STRING | Non | Par défaut : "" |
| `min_tokens` | Les séquences plus courtes que cette valeur restent denses. Par défaut : 12288. Entrée avancée. | INT | Non | min : 0, max : 1048576, pas : 512 |
| `extra_tokens` | Tokens supplémentaires ayant les meilleurs scores auxquels chaque bloc de requêtes prête attention au-delà de ses blocs sélectionnés. Plus proche du mode dense pour davantage de temps d'attention ; 256 est recommandé, 0 désactive. Utilisé par sol-attn et sla ; ignoré par spark-attn et vsa. Par défaut : 256. Entrée avancée. | INT | Non | min : 0, max : 256, pas : 64 |
| `sink_conditioning` | MiniMax-H3 uniquement. `exact_kv` : chaque requête prête attention exactement aux lignes de texte/audio/référence empaquetées (coût d'environ 3 %). `exact_kv_and_rows` : exécute en outre les lignes de requêtes de l'audio cible en mode dense (préserve l'audio généré intact) ; avec spark-attn, chaque ligne de conditionnement. `text_and_audio` : comme `exact_kv_and_rows` pour le texte et l'audio uniquement, de sorte que les images/vidéos de référence et les images de guidage passent en mode parcimonieux avec la vidéo cible (plus rapide avec de grandes références). `off` désactive ce comportement. Par défaut : "exact_kv_and_rows". Entrée avancée. | COMBO | Non | `"exact_kv"`<br>`"exact_kv_and_rows"`<br>`"text_and_audio"`<br>`"off"` |
| `verbose` | Journalise si chaque forme d'attention a utilisé l'attention parcimonieuse ou pourquoi elle est restée dense. Par défaut : False. Entrée avancée. | BOOLEAN | Non | Par défaut : False |

### Entrées spark-attn

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `keep_percent` | Pourcentage de blocs de clés que chaque bloc de requêtes conserve exactement ; tous les autres blocs atteignent chaque ligne de requête sous la forme d'une clé de résumé pondérée. Une valeur plus élevée est plus proche du mode dense. Par défaut : 20.0. | FLOAT | Non | min : 0.5, max : 95.0, pas : 0.5 |

### Entrées sol-attn

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `tau` | Seuil en sigmas de la distribution des scores. Plus la valeur est élevée, plus l'attention est parcimonieuse : 1.0 conserve exactement environ 16 % des blocs de clés, 1.5 environ 7 %, 2.0 environ 2.7 %. Par défaut : 1.3. | FLOAT | Non | min : 0.0, max : 4.0, pas : 0.05 |

### Entrées sla

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `keep_percent` | Pourcentage de blocs de clés que chaque bloc de requêtes conserve exactement (les sinks et la diagonale s'y ajoutent). La sélection correspond à celle contre laquelle les LoRA de style SLA sont distillées ; sans un tel LoRA, une valeur plus élevée est plus proche du mode dense. Par défaut : 10.0. | FLOAT | Non | min : 0.5, max : 95.0, pas : 0.5 |

### Entrées vsa

| Paramètre | Description | Type de données | Obligatoire | Plage |
|-----------|-------------|-----------------|-------------|-------|
| `keep_percent` | Pourcentage de tuiles vidéo que chaque tuile de requête conserve ; les checkpoints entraînés avec VSA, comme FastH3-VSA, utilisent 10. Utilise les couches `to_gate_compress` du modèle pour la branche grossière lorsqu'elles sont présentes. Par défaut : 10.0. | FLOAT | Non | min : 0.5, max : 95.0, pas : 0.5 |

**Remarque :** Seuls les paramètres appartenant à la méthode actuellement sélectionnée sont affichés dans l'interface.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `model` | Le modèle avec l'attention parcimonieuse par blocs appliquée. | MODEL |

## Contraintes et limitations

- Les séquences plus courtes que `min_tokens`, les blocs listés dans `dense_blocks`, les étapes d'échantillonnage en dehors de la fenêtre `start_percent` à `end_percent` et les exécutions avec Pavage sans raccord actif reviennent au backend d'attention dense du modèle sélectionné par le nœud Model Attention Backend.
- `extra_tokens` est ignoré lorsque la méthode `spark-attn` ou `vsa` est sélectionnée : spark-attn remplace ces tokens par le résumé par ligne des blocs non sélectionnés, et les poids VSA ont été entraînés pour leur motif parcimonieux. Un message est consigné dans le journal pour VSA.
- La méthode `vsa` nécessite un modèle MiniMax-H3 ou PAN2 ; tout autre modèle déclenche une erreur. Si le modèle ne dispose pas des couches `to_gate_compress`, l'étape fine s'exécute sans la branche grossière et un avertissement est consigné dans le journal.
- `dense_blocks` est ignoré pour les modèles qui ne signalent pas d'indices de blocs, ce qui est indiqué dans le journal lorsque `verbose` est activé.
- `sink_conditioning` s'applique uniquement aux modèles MiniMax-H3 qui signalent une disposition correspondant à la longueur de séquence actuelle.

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/BlockSparseAttention/fr.md)

---
**Source fingerprint (SHA-256):** `d105853ea084935d0086a0976b7c49b19d9b92243fcb24e39c9a89cb187f1bcf`
