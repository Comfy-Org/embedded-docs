# Enregistrer Image

Le nœud SaveImage enregistre les images d'entrée sous forme de fichiers PNG dans votre répertoire de sortie ComfyUI. Il peut intégrer des métadonnées de workflow, telles que le prompt, dans chaque fichier enregistré, et il renvoie les images inchangées afin qu'elles puissent toujours être utilisées par d'autres nœuds.

## Entrées

| Paramètre | Description | Type de données | Requis | Plage |
| --- | --- | --- | --- | --- |
| `images` | Les images à enregistrer. | IMAGE | Oui | - |
| `préfixe_du_nom_de_fichier` | Le préfixe du fichier à enregistrer. Il peut inclure des informations de formatage telles que `%date:yyyy-MM-dd%` ou `%Empty Latent Image.width%` pour inclure des valeurs provenant de nœuds (par défaut : "ComfyUI"). | STRING | Oui | - |

Le nœud reçoit également deux entrées masquées, `prompt` et `extra_pnginfo`, qui sont automatiquement renseignées par ComfyUI avec le prompt du workflow et les informations PNG supplémentaires. Lorsque les métadonnées sont activées, ces informations sont intégrées sous forme de métadonnées textuelles dans chaque fichier PNG enregistré.

Le nom de fichier de chaque image enregistrée est construit à partir de `filename_prefix`, d'un emplacement optionnel `%batch_num%` qui est remplacé par la position de l'image dans le lot, et d'un compteur à cinq chiffres, par exemple `ComfyUI_00001_.png`. Les images sont écrites avec un niveau de compression PNG de 4.

**Remarque :** Le préfixe peut contenir des espaces réservés, remplacés par des valeurs : `%date:yyyy-MM-dd%` par la date, `%Empty Latent Image.width%` par la valeur d'un widget d'un autre nœud, et `%width%`, `%height%`, `%year%`, `%month%`, `%day%`, `%hour%`, `%minute%`, `%second%` par la taille de l'image et des valeurs de temps. Les espaces réservés de date et de valeur de nœud sont remplis par l'interface ComfyUI au moment de la mise en file, ils ne sont donc développés que lorsque le préfixe est saisi dans ce champ ; un préfixe qui arrive d'un autre nœud par un lien ne passe pas par cette étape, donc ces espaces réservés restent littéraux, tandis que le backend remplace toujours ceux de taille et de temps. L'exception est un nœud Primitive avec **Run widget replace on values** activé : il développe les espaces réservés de date et de valeur de nœud avant d'envoyer le préfixe, donc la valeur liée n'est plus littérale dans ce cas.

## Sorties

| Nom de sortie | Description | Type de données |
| --- | --- | --- |
| `images` | Les images d'entrée d'origine, renvoyées inchangées après avoir été enregistrées sur le disque. | IMAGE |
| `ui` | Un résultat uniquement destiné à l'interface utilisateur contenant la liste des fichiers image enregistrés (nom de fichier, sous-dossier et type) pour affichage dans le front-end. | UI_RESULT |

> Cette documentation a été générée par IA. Si vous trouvez des erreurs ou avez des suggestions d'amélioration, n'hésitez pas à contribuer ! [Modifier sur GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/SaveImage/fr.md)

---
**Source fingerprint (SHA-256):** `4a718495fd0801304d2bc3afee859e6b9839f9aba8e929bb9ba90ae6a229a750`
