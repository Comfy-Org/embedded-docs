# Gemini Nano Banana 3 SVG

O nó SVG do Gemini Nano Banana 3 transforma um design em um SVG em camadas editável, edita um design SVG existente ou cria um novo a partir de um prompt de texto, usando o modo de camadas SVG do Gemini Nano Banana 3.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `imagens` | Designs opcionais para converter ou imagens de referência, até 14. Slot expansível: conecte imagens a `image_1` até `image_14`. | AUTOGROW | Sim | Até 14 imagens |
| `prompt` | Descreva o SVG a criar, ou a conversão e as edições a aplicar ao design de entrada (padrão: vazio, pelo menos 1 caractere). | STRING | Sim | Texto multilinha (pelo menos 1 caractere) |
| `resolução` | Nitidez das fotos incorporadas ao SVG quando ampliadas ou impressas. Ambas têm a mesma aparência em tamanho normal. | COMBO | Sim | `"1K"`<br>`"2K"` |
| `nível de raciocínio` | Níveis mais altos adicionam mais detalhes vetoriais, mas levam mais tempo e custam mais (padrão: `"MEDIUM"`). | COMBO | Sim | `"MINIMAL"`<br>`"MEDIUM"`<br>`"HIGH"` |
| `semente` | O modelo ignora o `seed`. Altere-o para executar o nó novamente com as mesmas entradas (padrão: 42). | INT | Sim | 0 a 18446744073709551615 |
| `prompt do sistema` | Instruções fundamentais que determinam o comportamento de uma IA (padrão: prompt de sistema de imagem do Gemini integrado). | STRING | Não | Texto multilinha |

**Observação:** O `prompt` deve conter pelo menos um caractere que não seja espaço em branco. `system_prompt` é uma entrada avançada; quando deixado vazio, o nó não usa nenhuma instrução de sistema além do padrão do modelo.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `svg` | O documento SVG em camadas gerado. | SVG |
| `imagem` | Renderização do design final feita pelo próprio Google. | IMAGE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/GeminiNanoBanana3SVG/pt-BR.md)

---
**Source fingerprint (SHA-256):** `7e245f690130f5086b7f407f774cb5e607c4e5081af0ffaa84cf0901178d4f07`
