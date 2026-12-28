# Rigging do Rodin 3D

O nó Rodin 3D Rigging adiciona um esqueleto e pesos de skinning a um personagem ou criatura 3D, com uma animação predefinida opcional, usando a API Rodin. Ele recebe um id de tarefa do Rodin ou um arquivo de modelo 3D e retorna o modelo com rig.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `rodin_task_id` | Id de tarefa de um nó Rodin Gen-2.5. Vincule este ou `model_3d`. | RODIN_TASK_ID, STRING | Não | N/A |
| `model_3d` | Um arquivo GLB, FBX, OBJ, STL ou USDZ de um personagem, em pé e virado para frente: +Y para cima e +Z para frente, ou +Z para cima e -Y para frente para STL. Vincule este ou `rodin_task_id`. | FILE3DGLB, FILE3DFBX, FILE3DOBJ, FILE3DSTL, FILE3DUSDZ, FILE3DANY | Não | N/A |
| `esqueleto` | auto escolhe o esqueleto mais próximo. Escolha um manualmente para adicionar uma animação. | DYNAMIC_COMBO | Sim | `"auto"`<br>`"human"`<br>`"quadruped"`<br>`"bird"`<br>`"dragon"`<br>`"kaiju"` |
| `skinning_method` | Como a superfície acompanha os ossos. Tente a outra opção se partes esticarem ou rasgarem. Entrada avançada (padrão: `"core"`). | COMBO | Sim | `"shell"`<br>`"core"` |
| `semente` | Não é enviado ao Rodin. Altere-o para executar novamente com as mesmas entradas (padrão: 42). | INT | Sim | 0 a 2147483647 |

### Entradas do auto

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `export_format` | Com model_3d, fbx quebra as texturas de modelos que têm mapas de normal, metálico ou rugosidade; use glb, ou rodin_task_id em vez de model_3d (padrão: `"glb"`). | COMBO | Sim | `"glb"`<br>`"fbx"` |

### Entradas do human

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `animation` | Clipe de animação predefinida para executar no rig. `none` não adiciona animação (padrão: `"none"`). | COMBO | Sim | `"none"`<br>Várias opções disponíveis (220 animações humanas) |
| `in_place` | Manter uma animação em loop, como uma caminhada no lugar, em vez de avançar (padrão: False). | BOOLEAN | Sim | False<br>True |
| `export_format` | Com model_3d, fbx quebra as texturas de modelos que têm mapas de normal, metálico ou rugosidade; use glb, ou rodin_task_id em vez de model_3d. Os esqueletos Unreal Engine 5, Unity e ActorCore precisam de rodin_task_id de um modelo Gen-2.5; modelos feitos no modo Fast ou com polygon_count 2K-Triangle ou 20K-Triangle não são suportados (padrão: `"glb"`). | COMBO | Sim | `"glb"`<br>`"fbx"`<br>`"fbx (Unreal Engine 5)"`<br>`"fbx (Unity)"`<br>`"fbx (ActorCore)"` |

### Entradas do quadruped

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `animation` | Clipe de animação predefinida para executar no rig. `none` não adiciona animação (padrão: `"none"`). | COMBO | Sim | `"none"`<br>Várias opções disponíveis (187 animações de quadrúpedes) |
| `in_place` | Manter uma animação em loop, como uma caminhada no lugar, em vez de avançar (padrão: False). | BOOLEAN | Sim | False<br>True |
| `export_format` | Com model_3d, fbx quebra as texturas de modelos que têm mapas de normal, metálico ou rugosidade; use glb, ou rodin_task_id em vez de model_3d (padrão: `"glb"`). | COMBO | Sim | `"glb"`<br>`"fbx"` |

### Entradas do bird

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `animation` | Clipe de animação predefinida para executar no rig. `none` não adiciona animação (padrão: `"none"`). | COMBO | Sim | `"none"`<br>`"fly (bird_000001)"`<br>`"fly start (bird_000000)"`<br>`"glide (bird_000002)"`<br>`"hovering (bird_000003)"`<br>`"idle standing (bird_000004)"`<br>`"run (bird_000005)"`<br>`"walk (bird_000006)"` |
| `in_place` | Manter uma animação em loop, como uma caminhada no lugar, em vez de avançar (padrão: False). | BOOLEAN | Sim | False<br>True |
| `export_format` | Com model_3d, fbx quebra as texturas de modelos que têm mapas de normal, metálico ou rugosidade; use glb, ou rodin_task_id em vez de model_3d (padrão: `"glb"`). | COMBO | Sim | `"glb"`<br>`"fbx"` |

### Entradas do dragon

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `animation` | Clipe de animação predefinida para executar no rig. `none` não adiciona animação (padrão: `"none"`). | COMBO | Sim | `"none"`<br>Várias opções disponíveis (187 animações de quadrúpedes) |
| `in_place` | Manter uma animação em loop, como uma caminhada no lugar, em vez de avançar (padrão: False). | BOOLEAN | Sim | False<br>True |
| `export_format` | Com model_3d, fbx quebra as texturas de modelos que têm mapas de normal, metálico ou rugosidade; use glb, ou rodin_task_id em vez de model_3d (padrão: `"glb"`). | COMBO | Sim | `"glb"`<br>`"fbx"` |

### Entradas do kaiju

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `animation` | Clipe de animação predefinida para executar no rig. `none` não adiciona animação (padrão: `"none"`). | COMBO | Sim | `"none"`<br>Várias opções disponíveis (220 animações humanas) |
| `in_place` | Manter uma animação em loop, como uma caminhada no lugar, em vez de avançar (padrão: False). | BOOLEAN | Sim | False<br>True |
| `export_format` | Com model_3d, fbx quebra as texturas de modelos que têm mapas de normal, metálico ou rugosidade; use glb, ou rodin_task_id em vez de model_3d (padrão: `"glb"`). | COMBO | Sim | `"glb"`<br>`"fbx"` |

**Observação:** Vincule exatamente um entre `rodin_task_id` e `model_3d`; um loader sem arquivo conta como vazio. Os formatos de exportação Unreal Engine 5, Unity e ActorCore precisam de `rodin_task_id` de um nó Rodin Gen-2.5 em vez de `model_3d`.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `model_file` | O modelo 3D com rig no formato de exportação selecionado, com a animação escolhida quando uma estiver definida. | FILE3DANY |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Rodin3D_Rigging/pt-BR.md)

---
**Source fingerprint (SHA-256):** `374ba1bce958123db385fa85848efe709eed674314b7d458a20415bbc8c5fe14`
