# MAGI-2 Texte vers vidéo

Génère une vidéo à partir d’un prompt texte avec le modèle MAGI-2. Le nœud envoie le prompt et les paramètres sélectionnés à l’API MAGI, puis renvoie une vidéo 1080p de 4 à 30 secondes avec audio natif lorsque `generate_audio` est activé. Le résultat varie d’une exécution à l’autre même si la graine reste inchangée.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `prompt` | Description textuelle de la vidéo à générer. Doit contenir au moins un caractère non blanc. Par défaut : vide. | STRING | Oui | Texte multiligne, jusqu’à 15 000 caractères |
| `duration` | Durée de la vidéo de sortie en secondes. Par défaut : 5. | INT | Oui | 4 à 30 secondes (pas : 1) |
| `aspect_ratio` | Format d’image de la vidéo de sortie. Par défaut : 16:9. | COMBO | Oui | "16:9"<br>"9:16"<br>"1:1"<br>"4:3"<br>"3:4"<br>"21:9" |
| `resolution` | Résolution de la vidéo de sortie. | COMBO | Oui | "1080p" |
| `generate_audio` | Indique si la vidéo de sortie contient une piste audio native. Par défaut : true. | BOOLEAN | Oui | true<br>false |
| `seed` | Graine utilisée pour la génération. Modifier la graine relance le nœud ; les résultats de MAGI-2 varient même avec la même graine. Par défaut : 42. | INT | Oui | 0 à 4294967295 |

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `video` | Le fichier vidéo généré. Inclut une piste audio lorsque `generate_audio` est activé. | VIDEO |

**Contraintes :**

- Le prompt est obligatoire ; un prompt vide ou composé uniquement d’espaces est rejeté.
- `duration` accepte uniquement des secondes entières, de 4 à 30.

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Magi2TextToVideoApi/fr.md)

---
**Source fingerprint (SHA-256):** `02ac46f508842236ee20904b31cd9fdf665fac9a14eb2bc0a7245170f5f71157`
