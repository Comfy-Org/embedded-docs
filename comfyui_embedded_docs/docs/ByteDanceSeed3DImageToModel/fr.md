# ByteDance Seed3D 3.0: Image(s) to Model

Transformez les photos d'un objet en un modèle 3D texturé avec ByteDance Seed3D 3.0. La vue de face est obligatoire ; une vue de dos corrige le côté que la vue de face ne peut pas montrer. Le nœud renvoie également les cartes de couleur de base, de métallicité et de rugosité de la texture générée.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `image_front` | Vue de face de l'objet. Obligatoire. | IMAGE | Oui | — |
| `image_back` | Vue de dos facultative de l'objet. Une vue de dos corrige le côté que la vue de face ne peut pas montrer. | IMAGE | Non | — |
| `image_left` | Vue de gauche facultative de l'objet. | IMAGE | Non | — |
| `image_right` | Vue de droite facultative de l'objet. | IMAGE | Non | — |
| `image_top` | Vue de dessus facultative de l'objet. | IMAGE | Non | — |
| `image_bottom` | Vue de dessous facultative de l'objet. | IMAGE | Non | — |
| `geometry_quality` | Niveau de détail du maillage. Les reliefs de surface fins commencent à `high` ; les modèles `low` et `medium` font environ 2 unités de large, `high` et au-delà environ 1. La sélection d'un niveau révèle `face_count`, et `geometry_detail` pour `high` et au-delà. (par défaut : `"low"`) | DYNAMIC_COMBO | Oui | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"`<br>`"ultra"` |
| `texture_resolution` | Résolution des cartes de texture générées. (par défaut : `"4k"`) | COMBO | Oui | `"4k"`<br>`"8k"` |
| `file_format` | Format du fichier de modèle 3D. (par défaut : `"glb"`) | COMBO | Oui | `"glb"`<br>`"usdz"` |
| `seed` | La graine détermine si le nœud doit être réexécuté ; les résultats sont non déterministes quelle que soit la graine. (par défaut : 42) | INT | Oui | 0 à 2147483647 |

### Entrées de qualité géométrique

Ces entrées apparaissent sous `geometry_quality` ; `geometry_detail` n'est affiché que pour `high`, `xhigh` et `ultra`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `face_count` | Nombre de faces à générer. Les limites dépendent de `geometry_quality` : low 10 000 à 500 000 (par défaut 300 000), medium 30 000 à 1 000 000 (par défaut 500 000), high 30 000 à 2 000 000 (par défaut 1 500 000), xhigh 1 500 000 à 2 500 000 (par défaut 2 000 000), ultra 2 000 000 à 3 500 000 (par défaut 2 500 000). Pas : 1000. | INT | Oui | Dépend de `geometry_quality` |
| `geometry_detail` | `micro` conserve les détails fins de surface ; `smooth` favorise des surfaces plus lisses. (par défaut : `"micro"`) | COMBO | Oui | `"micro"`<br>`"smooth"` |

**Remarque :** Chaque image est complétée de blanc jusqu'à un rapport d'aspect maximal de 2,5:1 et agrandie lorsque son petit côté fait moins de 300 pixels avant l'envoi. Un lot d'images est compté comme sa première image.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `model_3d` | Le modèle 3D texturé généré dans le format de fichier sélectionné. | FILE3DANY |
| `base_color` | La carte de couleur de base de la texture générée. | IMAGE |
| `metallic` | La carte de métallicité, extraite de la texture de métallicité-rugosité. | IMAGE |
| `roughness` | La carte de rugosité, extraite de la texture de métallicité-rugosité. | IMAGE |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeed3DImageToModel/fr.md)

---
**Source fingerprint (SHA-256):** `6df8810b9a8e84b3a9c9b596bbdebb3ec027add1d2db5b45d7add2b556513077`
