# Meshy: Modelo de Edição

O nó Meshy: Edit Model remodela um modelo Meshy sem textura a partir de um prompt de uma frase, usando a API da Meshy. O resultado é um novo GLB high-poly sem textura que o nó Texture Model pode texturizar como está.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Range |
|-----------|-------------|-----------|----------|-------|
| `meshy_task_id` | ID da tarefa de um modelo Meshy sem textura: Text to Model, Image ou Multi-Image to Model com textura desativada, ou uma edição anterior. Modelos texturizados, Smart Topology e low-poly são recusados. Conecte este ou `model_3d`. | MESHY_TASK_ID, STRING | Não | N/A |
| `model_3d` | Um arquivo GLB sem textura e estanque para editar em vez de um ID de tarefa; a Meshy recusa arquivos texturizados e arquivos com furos. Conecte este ou `meshy_task_id`. | FILE3DGLB, FILE3DFBX, FILE3DOBJ, FILE3DSTL, FILE3DUSDZ, FILE3DANY | Não | N/A |
| `reference_images` | Até 5 imagens mostrando como a alteração deve ficar. Slot expansível: conecte imagens a `image_1` até `image_5`. | AUTOGROW | Não | Até 5 imagens |
| `prompt` | Uma frase descrevendo uma alteração de forma: adicionar, remover, ampliar ou remodelar uma parte. O modelo inteiro pode mudar. Para cor ou material, use Texture Model. | STRING | Sim | 1 a 600 caracteres |
| `semente` | Não enviado à Meshy. Altere-o para executar a edição novamente com as mesmas entradas (padrão: 42). | INT | Sim | 0 a 2147483647 |

**Nota:** Conecte exatamente um de `meshy_task_id` e `model_3d`. `model_3d` aceita apenas arquivos GLB. As imagens de referência podem ser agrupadas em lote; o número total de quadros conta para o limite de 5.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `meshy_task_id` | ID da tarefa do modelo editado, para nós Meshy posteriores. | MESHY_TASK_ID, STRING |
| `GLB` | GLB high-poly sem textura. O Texture Model o recebe como está; ele está acima do limite de rigging, então o Rig Model o recusa. | FILE3DGLB |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyEditModelNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `abcdf95c0dfbfed13bad5b789db900b01efe46cbc0118b25ce3e09179f3c8abf`
