# Hy3D 3.6: Text to Model

Gere um modelo 3D texturizado a partir de um prompt de texto com Hunyuan3D 3.6 (Hy3D 3.6). Escolha um estilo e um orçamento de faces e, opcionalmente, retorne uma malha somente de geometria sem textura.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `prompt` | Descrição textual do modelo a ser gerado. Até 1024 caracteres. | STRING | Sim | 1 a 1024 caracteres |
| `estilo` | Estilo do modelo gerado. `qinghuaci` é porcelana azul e branca. (padrão: `"none"`) | COMBO | Sim | `"none"`<br>`"cartoon"`<br>`"china_style"`<br>`"cyberpunk"`<br>`"qinghuaci"`<br>`"sculpture"` |
| `contagem de faces` | Contagem aproximada de faces alvo; o resultado pode diferir. (padrão: 500000) | INT | Sim | 1000 a 2000000 |
| `generate_type` | O que o nó gera. `"Geometry"` retorna apenas uma malha sem textura em GLB, que a saída OBJ também carrega. | DYNAMIC_COMBO | Sim | `"Normal"`<br>`"Geometry"` |
| `semente` | A seed controla se o nó deve ser executado novamente; os resultados são não determinísticos independentemente da seed. (padrão: 42) | INT | Sim | 0 a 2147483647 |

### Entradas "Normal"

Essas entradas aparecem quando `generate_type` está definido como `"Normal"`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `texture_resolution` | Resolução das texturas geradas. (padrão: `"4k"`) | COMBO | Sim | `"2k"`<br>`"4k"`<br>`"8k"` |
| `pbr` | Gerar mapas de material com renderização fisicamente baseada. (padrão: False) | BOOLEAN | Sim | True<br>False |
| `bake_lighting` | Fazer bake de iluminação e sombras na textura. Desativado mantém cores base planas que são reiluminadas corretamente em aplicativos 3D. (padrão: False) | BOOLEAN | Sim | True<br>False |

**Restrições:**

* O prompt deve conter pelo menos 1 caractere e no máximo 1024 caracteres.
* `contagem de faces` é apenas um alvo aproximado; a malha retornada pode ter uma contagem de faces diferente.
* A saída OBJ carrega o mesmo arquivo GLB sempre que a resposta da API não traz nenhum arquivo OBJ; execuções `"Geometry"` nunca retornam um, por isso a saída GLB contém a malha e as saídas de textura ficam vazias.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `GLB` | O modelo gerado no formato GLB. | FILE3DGLB |
| `OBJ` | O modelo gerado no formato OBJ. As texturas chegam pelas saídas de textura separadas. Quando a resposta não traz um arquivo OBJ, esta saída carrega o mesmo arquivo GLB da saída GLB. | FILE3DOBJ |
| `texture_image` | A textura de cor base. | IMAGE |
| `metálico` | O mapa metálico. Vazio em execuções somente de geometria; uma imagem preta 1x1 quando um resultado OBJ não tem mapa metálico. | IMAGE |
| `normal` | O mapa normal. Vazio em execuções somente de geometria; uma imagem preta 1x1 quando um resultado OBJ não tem mapa normal. | IMAGE |
| `rugosidade` | O mapa de rugosidade. Vazio em execuções somente de geometria; uma imagem preta 1x1 quando um resultado OBJ não tem mapa de rugosidade. | IMAGE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/TencentHunyuan3D36TextToModelNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `c178bffefd97ef71e3d1ee19179d4b6fce9fbcb6080c79ac07e96f33b832d2d4`
