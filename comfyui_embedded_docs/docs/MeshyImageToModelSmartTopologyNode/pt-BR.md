# Meshy: Imagem para Modelo (Topologia Inteligente)

Este nó gera uma malha pronta para jogos a partir de uma imagem de referência com uma contagem de faces alvo: triângulos com o Meshy T2.5 e quads ou triângulos com o Meshy T3 Preview. A topologia é construída com a contagem de polígonos solicitada, em vez de ser decimada depois, de modo que o resultado fica pronto para uma engine de jogos sem uma etapa separada de retopologia. Os quads são mantidos na saída FBX; o GLB é triangulado.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Range |
|-----------|-----------|---------------|-------------|-------|
| `modelo` | Seletor de modelo. `"meshy-t2.5"` gera uma malha de triângulos; `"meshy-t3-preview"` gera quads ou triângulos. Selecionar um modelo revela suas entradas abaixo. | DYNAMIC_COMBO | Sim | `"meshy-t2.5"`<br>`"meshy-t3-preview"` |
| `imagem` | A imagem de referência a partir da qual o modelo é gerado. | IMAGE | Sim | - |
| `target_polycount` | Número aproximado de faces na malha gerada; com `"meshy-t3-preview"` e `"quad"`, ele tem como alvo o número de quads, de modo que o resultado é predominantemente quad. Padrão: 15000. | INT | Sim | 100 a 30000 (triângulo)<br>100 a 15000 (quad) |
| `should_texture` | Determina se as texturas são geradas. `"false"` ignora a fase de texturização e retorna uma malha sem textura. | DYNAMIC_COMBO | Sim | `"true"`<br>`"false"` |
| `enable_pbr` | Gera Mapas PBR (metallic, roughness, normal) além da cor base. Esta entrada só está disponível quando `should_texture` está definido como `"true"`. Padrão: `False`. | BOOLEAN | Não | - |
| `texture_prompt` | Prompt de texto para orientar o processo de texturização. Máximo de 800 caracteres. Não pode ser usado ao mesmo tempo que `texture_image`. Esta entrada só está disponível quando `should_texture` está definido como `"true"`. Padrão: `""` (string vazia). | STRING | Não | 1 a 800 caracteres |
| `texture_image` | Imagem de referência para o processo de texturização. Apenas um entre `texture_image` ou `texture_prompt` pode ser usado ao mesmo tempo. Esta entrada só está disponível quando `should_texture` está definido como `"true"`. | IMAGE | Não | - |
| `texture_resolution` | Resolução da textura. Resoluções maiores capturam mais detalhes de superfície. Esta entrada só está disponível quando `should_texture` está definido como `"true"`. | COMBO | Não | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pose_mode` | A pose do personagem gerado. Uma string vazia solicita nenhuma pose específica. Esta é uma configuração avançada. Padrão: `""` (string vazia). | COMBO | Sim | `""`<br>`"A-pose"`<br>`"T-pose"` |
| `semente` | A seed controla se o nó deve ser executado novamente; os resultados são não determinísticos independentemente da seed. Padrão: 42. | INT | Sim | 0 a 2147483647 |

### Entradas do meshy-t3-preview

Disponível quando `model` está definido como `"meshy-t3-preview"`.

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Range |
|-----------|-----------|---------------|-------------|-------|
| `topology` | Topologia da malha gerada. Os quads são mantidos na saída FBX; o GLB é triangulado. Com `"quad"`, `target_polycount` conta quads e é limitado a 100 a 15000; com `"triangle"`, conta triângulos até 30000. Padrão: `"quad"`. | COMBO | Sim | `"quad"`<br>`"triangle"` |

**Nota:** As entradas `enable_pbr`, `texture_prompt`, `texture_image` e `texture_resolution` só estão disponíveis quando `should_texture` está definido como `"true"`.

**Restrições:**

* `target_polycount` define o número de faces a partir das quais a malha é construída, não um limite aplicado após a geração. No modo quad de `"meshy-t3-preview"`, ele conta quads (100 a 15000) e o resultado é predominantemente quad.
* Quando `should_texture` está definido como `"true"`, `texture_prompt` e `texture_image` não podem ser usados ao mesmo tempo. Se ambos forem fornecidos, o nó gera um erro.
* `texture_prompt` tem um comprimento máximo de 800 caracteres.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|---------------|-----------|---------------|
| `meshy_task_id` | O identificador único da tarefa da API Meshy. | MESHY_TASK_ID, STRING |
| `GLB` | O modelo 3D gerado no formato GLB. | FILE3DGLB |
| `FBX` | O modelo 3D gerado no formato FBX. | FILE3DFBX |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyImageToModelSmartTopologyNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `531e634e3604c1eee7b869107900a7fb3ec1742b44de0311e6c827e1699ac5df`
