# Tripo: Smart UV

Tripo: Smart UV refaz o unwrap das UVs de um modelo e remapeia suas texturas, rig e animação para o novo layout. Use-o quando o layout de UV original de um modelo não for utilizável, por exemplo após retopologia ou quando as costuras de textura precisarem ser refeitas. O modelo de entrada não deve exceder 80.000 triângulos (um quad conta como dois), então reduza modelos maiores com Tripo: Retopology ou um `face_limit` primeiro.

> **Nota:** O Tripo mantém os registros de tarefas em seus servidores por até 7 dias (em vigor a partir de 1º de dezembro de 2026). Um ID de tarefa mais antigo que isso não pode mais ser resolvido, então executar novamente um workflow salvo após esse período falha neste nó. Execute novamente os nós Tripo a montante que produziram a tarefa ou reimporte um modelo baixado com **Tripo: Import Model**. Baixe o modelo antes que o período termine: um ativo expirado não pode ser recuperado do registro da tarefa.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `model_task_id` | ID de tarefa do modelo que será desdobrado novamente. Use um ID de tarefa de modelo de um nó de geração do Tripo (`text_to_model`, `image_to_model` ou `multiview_to_model`), ou de Tripo: Retopology ou Tripo: Import Model, que também retornam um ID de tarefa de modelo. A entrada também aceita IDs de tarefa rig, retarget e segment, mas o endpoint Smart UV pode rejeitá-los. | MODEL_TASK_ID | Sim | ID de tarefa do Tripo |
| `bake` | Grava (bake) as texturas existentes no novo layout de UV. Desativado, ignora o bake e retorna o modelo sem suas texturas de cor (padrão: True). | BOOLEAN | Sim | `True`<br>`False` |

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `ID da tarefa do modelo` | ID da tarefa de UV concluída. Pode ser passado para outros nós do Tripo, por exemplo Tripo: Texture. | MODEL_TASK_ID |
| `GLB` | O modelo no formato do modelo de origem: FBX quando a origem é FBX, como uma malha de quads, e GLB caso contrário. As saídas GLB e FBX trazem o mesmo arquivo. | FILE_3D_GLB |
| `FBX` | O modelo no formato do modelo de origem: FBX quando a origem é FBX, como uma malha de quads, e GLB caso contrário. As saídas GLB e FBX trazem o mesmo arquivo. | FILE_3D_FBX |
| `atlas de UV` | O layout de UV renderizado do modelo como uma imagem. | IMAGE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TripoSmartUVNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `97351560ee1d174d69ab6a785231bb4419727aa58c824623aa1b2a073a3aa0eb`
