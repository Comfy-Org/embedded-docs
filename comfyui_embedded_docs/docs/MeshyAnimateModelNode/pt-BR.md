# Meshy: Animar Modelo

Este nó aplica uma ação de animação da biblioteca ou um clipe de Video to Motion a um personagem 3D previamente riggado usando o serviço Meshy. Ele recebe um ID de tarefa de uma operação de rigging anterior e, ou um ID de ação que seleciona uma animação da biblioteca, ou um ID de tarefa de movimento do nó Meshy: Video to Motion; em seguida, retorna o modelo animado nos formatos GLB e FBX.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `rig_task_id` | O ID exclusivo da tarefa de uma operação de rigging de personagem Meshy concluída anteriormente. | MESHY_RIGGED_TASK_ID, STRING | Sim | N/A |
| `action_id` | O número do ID da ação de animação a ser aplicada. Visite https://docs.meshy.ai/en/api/animation-library para obter uma lista de valores disponíveis. Usado apenas quando `motion_task_id` está vazio. (padrão: 0) | INT | Não | 0 a 1264 |
| `motion_task_id` | O ID de tarefa de um clipe de Video to Motion reproduzido em vez de `action_id`. O rig deve ser bípede. | MESHY_MOTION_TASK_ID, STRING | Não | - |

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `arquivo_do_modelo` | Um identificador de string para o modelo animado. Esta saída é fornecida apenas para compatibilidade com versões anteriores. | STRING |
| `GLB` | O arquivo do modelo 3D animado no formato GLB. | FILE3DGLB |
| `FBX` | O arquivo do modelo 3D animado no formato FBX. | FILE3DFBX |

**Nota:** Um clipe selecionado com `motion_task_id` pode voltar sem arquivo FBX; nesse caso a saída `FBX` fica vazia e apenas o GLB é retornado.

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyAnimateModelNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `7eca28b2c6b8aed95f7aeacdd73abc2c880599d5986eb5a73dbd4bca5fea5682`
