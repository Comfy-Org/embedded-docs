# Hi3D: Dividir modelo

Corte um modelo em partes imprimíveis com Hi3D. Cada parte é retornada como uma malha separada em um único arquivo GLB, de modo que ele é aberto como um kit em um visualizador 3D ou fatiador.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `model_3d` | Modelo a dividir. GLB, STL ou OBJ, até 200 MB. | FILE3D | Sim | GLB<br>STL<br>OBJ |
| `mode` | `"character"` divide uma figura seguindo um layout de partes; `"general"` divide qualquer modelo em partes por forma. Selecionar um modo revela suas próprias entradas. | DYNAMIC_COMBO | Sim | `"character"`<br>`"general"` |
| `seed` | Semente que controla se o nó é executado novamente; os resultados não são determinísticos independentemente da semente (padrão: 42). | INT | Sim | 0 a 2147483647 |

### Entradas do modo Character

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `template` | Layout de partes para cortar a figura (padrão: `"6 parts: head, torso, 2 arms, 2 legs"`). | COMBO | Sim | `"2 parts: head, body"`<br>`"3 parts: head, torso with arms, legs"`<br>`"4 parts: head, torso with arms, 2 legs"`<br>`"4 parts: head with torso, 2 arms, legs"`<br>`"5 parts: head with torso, 2 arms, 2 legs"`<br>`"6 parts: head, torso, 2 arms, 2 legs"` |
| `joint` | Estilo de conexão entre as partes (padrão: `"ball"`). | COMBO | Sim | `"none"`<br>`"ball"`<br>`"dovetail"`<br>`"pin"` |
| `merge_joints` | Anexa as juntas às partes em vez de torná-las peças separadas (padrão: True). Ignorado quando `joint` é `"none"`. | BOOLEAN | Sim | True / False |

### Entradas do modo General

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `detail` | Quão finamente o modelo é dividido (padrão: `"medium"`). | COMBO | Sim | `"low"`<br>`"medium"`<br>`"high"` |

**Nota:** A entrada deve ser GLB, STL ou OBJ. O nó verifica o formato antes do upload e rejeita outros formatos.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `GLB` | Um arquivo GLB com cada parte como uma malha separada. | FILE3DGLB |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DSplitModelNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `d1f50abfffe008c836d4d58146494d8cdd42ba89c130f51b62305032b6851e20`
