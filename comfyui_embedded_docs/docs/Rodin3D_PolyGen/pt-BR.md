# Rodin 3D Low-Poly Inteligente

O nó Rodin 3D Smart Low-Poly cria um modelo low-poly limpo a partir de imagens, um prompt de texto, uma tarefa Rodin ou um modelo 3D existente, usando a API Rodin. Você escolhe o número de faces e o modo de malha, e o resultado pode receber textura na mesma chamada.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `fonte` | O que usar para construir o modelo low-poly. | DYNAMIC_COMBO | Sim | `"images"`<br>`"text"`<br>`"Rodin task"`<br>`"3D model"` |
| `semente` | Não é enviado ao Rodin. Altere-o para executar novamente com as mesmas entradas (padrão: 42). | INT | Sim | 0 a 2147483647 |

Cada opção de fonte mostra suas próprias entradas de fonte, além das configurações de low-poly dessa fonte, listadas abaixo.

### Entradas de imagens

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `images` | 1 a 5 vistas do mesmo objeto. Slot expansível: conecte imagens a `image_1` até `image_5`. | AUTOGROW | Sim | 1 a 5 imagens |
| `face_count` | Número aproximado de triângulos; um quad conta como dois. NGon geralmente retorna menos (padrão: 4000). | INT | Sim | 200 a 10000 |
| `mesh_mode` | Arquivos glb e stl sempre armazenam triângulos; use fbx ou obj para manter quads e n-gons (padrão: `"Quad"`). | COMBO | Sim | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj e stl vêm sem texturas (padrão: `"glb"`). | COMBO | Sim | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `material` | None retorna apenas a geometria e ignora as configurações de textura (padrão: `"PBR"`). | COMBO | Sim | `"PBR"`<br>`"Shaded"`<br>`"None"` |
| `texture_mode` | Nível de detalhe da textura (padrão: `"medium"`). | COMBO | Sim | `"extreme-low"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"extreme-high"` |
| `resolution` | Tamanho da textura: 2K para Basic e 4K para High, ou 6K e 12K com texture_mode extreme-high (padrão: `"Basic"`). | COMBO | Sim | `"Basic"`<br>`"High"` |
| `uhd_texture` | Aguça detalhes finos da textura e dobra o tamanho da textura de cor base, exceto com texture_mode extreme-high. Deixe desativado se o resultado apresentar artefatos (padrão: False). | BOOLEAN | Sim | False<br>True |

### Entradas de texto

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Descrição textual do modelo (padrão: vazio). | STRING | Sim | 1 a 1024 caracteres |
| `face_count` | Número aproximado de triângulos; um quad conta como dois. NGon geralmente retorna menos (padrão: 4000). | INT | Sim | 200 a 10000 |
| `mesh_mode` | Arquivos glb e stl sempre armazenam triângulos; use fbx ou obj para manter quads e n-gons (padrão: `"Quad"`). | COMBO | Sim | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj e stl vêm sem texturas (padrão: `"glb"`). | COMBO | Sim | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `material` | None retorna apenas a geometria e ignora as configurações de textura (padrão: `"PBR"`). | COMBO | Sim | `"PBR"`<br>`"Shaded"`<br>`"None"` |
| `texture_mode` | Nível de detalhe da textura (padrão: `"medium"`). | COMBO | Sim | `"extreme-low"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"extreme-high"` |
| `resolution` | Tamanho da textura: 2K para Basic e 4K para High, ou 6K e 12K com texture_mode extreme-high (padrão: `"Basic"`). | COMBO | Sim | `"Basic"`<br>`"High"` |
| `uhd_texture` | Aguça detalhes finos da textura e dobra o tamanho da textura de cor base, exceto com texture_mode extreme-high. Deixe desativado se o resultado apresentar artefatos (padrão: False). | BOOLEAN | Sim | False<br>True |

### Entradas da tarefa Rodin

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `rodin_task_id` | ID da tarefa de um nó Rodin Gen-2.5. As texturas são criadas novamente a partir das imagens ou do prompt dessa tarefa. | RODIN_TASK_ID, STRING | Sim | N/A |
| `face_count` | Número aproximado de triângulos; um quad conta como dois. NGon geralmente retorna menos (padrão: 4000). | INT | Sim | 200 a 10000 |
| `mesh_mode` | Arquivos glb e stl sempre armazenam triângulos; use fbx ou obj para manter quads e n-gons (padrão: `"Quad"`). | COMBO | Sim | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj e stl vêm sem texturas (padrão: `"glb"`). | COMBO | Sim | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `material` | None retorna apenas a geometria e ignora as configurações de textura (padrão: `"PBR"`). | COMBO | Sim | `"PBR"`<br>`"Shaded"`<br>`"None"` |
| `texture_mode` | Nível de detalhe da textura (padrão: `"medium"`). | COMBO | Sim | `"extreme-low"`<br>`"low"`<br>`"medium"`<br>`"high"`<br>`"extreme-high"` |
| `resolution` | Tamanho da textura: 2K para Basic e 4K para High, ou 6K e 12K com texture_mode extreme-high (padrão: `"Basic"`). | COMBO | Sim | `"Basic"`<br>`"High"` |
| `uhd_texture` | Aguça detalhes finos da textura e dobra o tamanho da textura de cor base, exceto com texture_mode extreme-high. Deixe desativado se o resultado apresentar artefatos (padrão: False). | BOOLEAN | Sim | False<br>True |

### Entradas de modelo 3D

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `model_3d` | Um arquivo GLB, FBX, OBJ, STL ou USDZ, +Y para cima, ou +Z para cima para STL. | FILE3DGLB, FILE3DFBX, FILE3DOBJ, FILE3DSTL, FILE3DUSDZ, FILE3DANY | Sim | N/A |
| `face_count` | Número aproximado de triângulos; um quad conta como dois. NGon geralmente retorna menos (padrão: 4000). | INT | Sim | 200 a 10000 |
| `mesh_mode` | Arquivos glb e stl sempre armazenam triângulos; use fbx ou obj para manter quads e n-gons (padrão: `"Quad"`). | COMBO | Sim | `"Quad"`<br>`"Triangle"`<br>`"NGon"` |
| `geometry_file_format` | obj e stl vêm sem texturas (padrão: `"glb"`). | COMBO | Sim | `"glb"`<br>`"fbx"`<br>`"obj"`<br>`"stl"` |
| `transfer_texture` | Transfere as texturas do próprio modelo para a malha low-poly. Um modelo feito com material Shaded sai preto; use a tarefa Rodin de origem para isso (padrão: True). | BOOLEAN | Sim | False<br>True |
| `resolution` | Tamanho da textura: 2K para Basic, 4K para High (padrão: `"Basic"`). | COMBO | Sim | `"Basic"`<br>`"High"` |

**Nota:** A opção images aceita no máximo 5 imagens; uma imagem em lote conta uma vez por frame. O prompt de texto deve ter de 1 a 1024 caracteres. `uhd_texture` é uma entrada avançada.

## Saídas

| Nome de saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `model_file` | O modelo 3D low-poly gerado no formato de arquivo selecionado. | FILE3DANY |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Rodin3D_PolyGen/pt-BR.md)

---
**Source fingerprint (SHA-256):** `0b1e11a35fc2ba7cb390d9280c362ad54b2761ae4e51cab782544e76a7c1e9f0`
