# ByteDance Seed3D 3.0: Image(s) to Mesh

Transformez des photos d'un objet en un maillage 3D non texturé avec ByteDance Seed3D 3.0, pour l'impression 3D ou comme modèle de base. La vue de face est requise ; une vue de dos corrige le côté que la vue de face ne peut pas montrer.

## Entrées

### Entrées communes

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `image_front` | Vue de face de l'objet. Requise. | IMAGE | Oui | — |
| `image_back` | Vue de dos facultative de l'objet. Une vue de dos corrige le côté que la vue de face ne peut pas montrer. | IMAGE | Non | — |
| `image_left` | Vue gauche facultative de l'objet. | IMAGE | Non | — |
| `image_right` | Vue droite facultative de l'objet. | IMAGE | Non | — |
| `image_top` | Vue de dessus facultative de l'objet. | IMAGE | Non | — |
| `image_bottom` | Vue de dessous facultative de l'objet. | IMAGE | Non | — |
| `geometry_quality` | Niveau de détail du maillage. Les fins reliefs de surface commencent à `high` ; les modèles `low` et `medium` mesurent environ 2 unités de large, `high` et au-delà environ 1. La sélection d'un niveau révèle `face_count`, et `geometry_detail` pour `high` et au-delà. (par défaut : `"low"`) | DYNAMIC_COMBO | Oui | `"low"`<br>`"medium"`<br>`"high"`<br>`"xhigh"`<br>`"ultra"` |
| `file_format` | Format du maillage de sortie. `glb` renvoie un maillage GLB ; `stl` et `3mf` renvoient un fichier prêt à imprimer mis à l'échelle selon `size_mm`. (par défaut : `"glb"`) | DYNAMIC_COMBO | Oui | `"glb"`<br>`"stl"`<br>`"3mf"` |
| `seed` | La graine détermine si le nœud doit être réexécuté ; les résultats sont non déterministes quel que soit la graine. (par défaut : 42) | INT | Oui | 0 à 2147483647 |

### Entrées de qualité géométrique

Ces entrées apparaissent sous `geometry_quality` ; `geometry_detail` n'est affiché que pour `high`, `xhigh` et `ultra`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `face_count` | Nombre de faces à générer. Les limites dépendent de `geometry_quality` : `low` 10 000 à 500 000 (par défaut 300 000), `medium` 30 000 à 1 000 000 (par défaut 500 000), `high` 30 000 à 2 000 000 (par défaut 1 500 000), `xhigh` 1 500 000 à 2 500 000 (par défaut 2 000 000), `ultra` 2 000 000 à 3 500 000 (par défaut 2 500 000). Pas de 1000. | INT | Oui | Dépend de `geometry_quality` |
| `geometry_detail` | `micro` conserve les fins détails de surface ; `smooth` privilégie des surfaces plus lisses. (par défaut : `"micro"`) | COMBO | Oui | `"micro"`<br>`"smooth"` |

### Entrées de format de fichier

Ces entrées apparaissent lorsque `file_format` est défini sur `stl` ou `3mf`.

| Paramètre | Description | Type de données | Requis | Plage |
|-----------|-------------|-----------------|--------|-------|
| `size_mm` | Longueur du côté le plus long du modèle en millimètres. (par défaut : 100) | INT | Oui | 1 à 1000 |

**Remarque :** Chaque image est complétée par des marges blanches afin d'atteindre un rapport d'aspect d'au plus 2,5:1 et est agrandie lorsque son côté court mesure moins de 300 pixels avant l'envoi. Un lot d'images compte comme sa première image.

## Sorties

| Nom de sortie | Description | Type de données |
|---------------|-------------|-----------------|
| `model_3d` | Le maillage 3D généré dans le format de fichier sélectionné. | FILE3DANY |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ByteDanceSeed3DImageToMesh/fr.md)

---
**Source fingerprint (SHA-256):** `a712e922acbb26b117e690864d947995ad7a4e9750194223d77591a1917fb4c1`
