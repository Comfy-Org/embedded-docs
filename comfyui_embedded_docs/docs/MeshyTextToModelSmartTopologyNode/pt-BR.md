# Meshy: Texto para Modelo (Topologia Inteligente)

Este nó gera uma malha pronta para jogos a partir de um prompt de texto com uma contagem de faces desejada: triângulos com Meshy T2.5 e quads ou triângulos com Meshy T3 Preview. A topologia é construída com a contagem de polígonos solicitada em vez de ser decimada depois, de modo que o resultado fica pronto para uma engine de jogos sem uma etapa separada de retopologia. Os quads são mantidos na saída FBX; o GLB é triangulado.

## Entradas

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `modelo` | Seletor de modelo. `"meshy-t2.5"` constrói uma malha de triângulos; `"meshy-t3-preview"` constrói quads ou triângulos. Selecionar um modelo revela suas entradas abaixo. | DYNAMIC_COMBO | Sim | `"meshy-t2.5"`<br>`"meshy-t3-preview"` |
| `prompt` | A descrição em texto do modelo 3D a ser gerado. | STRING | Sim | 1 a 800 caracteres |
| `target_polycount` | Número aproximado de faces na malha gerada; com `"meshy-t3-preview"` e `"quad"`, ele visa o número de quads, então o resultado tem predominância de quads. Padrão: 15000. | INT | Sim | 100 a 30000 (triângulo)<br>100 a 15000 (quad) |
| `pose_mode` | A pose do personagem gerado. Uma string vazia solicita nenhuma pose específica. Esta é uma configuração avançada. Padrão: `""` (string vazia). | COMBO | Sim | `""`<br>`"A-pose"`<br>`"T-pose"` |
| `semente` | A seed controla se o nó deve ser executado novamente; os resultados não são determinísticos independentemente da seed. Padrão: 42. | INT | Sim | 0 a 2147483647 |

### Entradas do meshy-t3-preview

Disponível quando `model` está definido como `"meshy-t3-preview"`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `topology` | Topologia da malha gerada. Os quads são mantidos na saída FBX; o GLB é triangulado. Com `"quad"`, `target_polycount` conta quads e é limitado a 100 a 15000; com `"triangle"`, conta triângulos até 30000. Padrão: `"quad"`. | COMBO | Sim | `"quad"`<br>`"triangle"` |

**Restrições:**

* O prompt deve conter entre 1 e 800 caracteres.
* `target_polycount` define o número de faces a partir do qual a malha é construída, não um limite aplicado após a geração. No modo quad de `"meshy-t3-preview"`, ele conta quads (100 a 15000) e o resultado tem predominância de quads.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `meshy_task_id` | O identificador exclusivo da tarefa da API Meshy. | MESHY_TASK_ID, STRING |
| `GLB` | O modelo 3D gerado no formato GLB. | FILE3DGLB |
| `FBX` | O modelo 3D gerado no formato FBX. | FILE3DFBX |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MeshyTextToModelSmartTopologyNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `3095a4eb4c4a63228dabf15d82b4aa59344e01391dc1d9646528dfe15f269698`
