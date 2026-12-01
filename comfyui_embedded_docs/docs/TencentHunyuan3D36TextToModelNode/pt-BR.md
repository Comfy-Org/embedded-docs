# Hy3D 3.6: Text to Model

Gere um modelo 3D texturizado a partir de um prompt de texto com o Hunyuan3D 3.6 (Hy3D 3.6). Escolha um estilo e um orçamento de faces e, opcionalmente, retorne uma malha apenas de geometria, sem textura.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `prompt` | Descrição textual do modelo a ser gerado. Até 1024 caracteres. | STRING | Sim | 1 a 1024 caracteres |
| `style` | Estilo do modelo gerado. `qinghuaci` é porcelana azul e branca. (padrão: `"none"`) | COMBO | Sim | `"none"`<br>`"cartoon"`<br>`"china_style"`<br>`"cyberpunk"`<br>`"qinghuaci"`<br>`"sculpture"` |
| `face_count` | Quantidade aproximada de faces alvo; o resultado pode diferir. (padrão: 500000) | INT | Sim | 1000 a 2000000 |
| `generate_type` | O que o nó gera. `"Geometry"` retorna apenas uma malha sem textura no formato GLB. | DYNAMIC_COMBO | Sim | `"Normal"`<br>`"Geometry"` |
| `seed` | A seed controla se o nó deve ser reexecutado; os resultados não são determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 2147483647 |

### Entradas "Normal"

Essas entradas aparecem quando `generate_type` está definido como `"Normal"`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `texture_resolution` | Resolução das texturas geradas. (padrão: `"4k"`) | COMBO | Sim | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Gera mapas de material com renderização fisicamente baseada. (padrão: False) | BOOLEAN | Sim | True<br>False |
| `bake_lighting` | Grava a iluminação e as sombras na textura. Desativado, mantém cores base planas que são reiluminadas corretamente em aplicativos 3D. (padrão: False) | BOOLEAN | Sim | True<br>False |

**Restrições:**

* O prompt deve conter pelo menos 1 caractere e no máximo 1024 caracteres.
* `face_count` é apenas um alvo aproximado; o serviço pode retornar uma malha com uma contagem diferente.
* Com `generate_type` definido como `"Geometry"`, apenas a saída GLB é preenchida; as saídas OBJ e de textura permanecem vazias.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|---------------|-----------|---------------|
| `GLB` | O modelo gerado no formato GLB. | FILE3DGLB |
| `OBJ` | O modelo gerado no formato OBJ, com suas texturas. Vazio para execuções apenas de geometria. | FILE3DOBJ |
| `texture_image` | A textura de cor base. | IMAGE |
| `metallic` | O mapa metálico. | IMAGE |
| `normal` | O mapa normal. | IMAGE |
| `roughness` | O mapa de rugosidade. | IMAGE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36TextToModelNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `491a89d621e01e1e7bbb3d3eeb68b4a92e97576878c67bebd572451c8efca081`
