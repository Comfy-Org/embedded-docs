# Imagem MOSS

O nó MOSS Image gera uma imagem a partir de um prompt de texto com a API MOSS Image, opcionalmente guiada por caixas delimitadoras que posicionam objetos e texto no layout. Conecte caixas do nó Create Bounding Boxes para controlar onde os elementos ficam.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `prompt` | O que gerar. Com caixas delimitadoras, descreva aqui a cena e o estilo gerais. Prompt e caixas juntos funcionam melhor abaixo de 10.000 caracteres (padrão: vazio). | STRING | Sim | 1 a 32000 caracteres |
| `bounding_boxes` | Caixas opcionais do Create Bounding Boxes que posicionam objetos ou texto na imagem. As posições são relativas à tela, então informe a proporção de aspecto da imagem. | ARRAY | Não | N/A |
| `modelo` | SFT renderiza texto de forma mais confiável. Base é o modelo antes do ajuste fino, com uma aparência diferente (padrão: `"MOSS-Image-SFT-1.0"`). | COMBO | Sim | `"MOSS-Image-SFT-1.0"`<br>`"MOSS-Image-Base-1.0"` |
| `proporção_da_imagem` | Proporção de aspecto da imagem gerada (padrão: `"1:1"`). | COMBO | Sim | `"21:9"`<br>`"2:1"`<br>`"16:9"`<br>`"3:2"`<br>`"4:3"`<br>`"1:1"`<br>`"3:4"`<br>`"2:3"`<br>`"9:16"`<br>`"1:2"`<br>`"9:21"` |
| `resolução` | Nível de resolução de saída. Tamanhos 2K têm cerca do dobro do número de pixels de 1K (padrão: `"1K"`). | COMBO | Sim | `"1K"`<br>`"2K"` |
| `prompt_negativo` | O que mostrar menos. Não tem efeito com escala de orientação 1 (padrão: vazio). | STRING | Sim | Texto multilinha (até 32000 caracteres) |
| `aprimorar_prompt` | Deixe o MOSS reescrever o prompt com mais detalhes, o que ajuda mais em prompts curtos. Os resultados então variam mesmo com a mesma seed. Não é usado nem cobrado quando caixas delimitadoras estão conectadas (padrão: False). | BOOLEAN | Sim | False<br>True |
| `semente` | Seed para a geração (padrão: 42). | INT | Sim | 0 a 2147483647 |
| `escala_de_orientação` | O quão fielmente seguir o prompt. O MOSS recomenda 3 a 6, valores mais altos para prompts curtos (padrão: 3.0). | FLOAT | Sim | 1.0 a 10.0 (passo 0.1) |
| `etapas` | Menos etapas são mais rápidas, mas com menos detalhes. O MOSS recomenda pelo menos 50 (padrão: 50). | INT | Sim | 1 a 100 |
| `marca-d'água` | Se deve adicionar uma marca d'água "AI generated" à imagem (padrão: False). | BOOLEAN | Sim | False<br>True |

**Nota:** O prompt deve conter pelo menos um caractere e ambos os prompts são limitados a 32000 caracteres. Quando caixas delimitadoras estão conectadas, o prompt é enviado como uma descrição de layout construída a partir das caixas, e `prompt_enhance` é ignorado e não é cobrado.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `IMAGE` | A imagem gerada. | IMAGE |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/MossImageNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `75353d181e379346a63c3f719a308d74aa8c4de1ab0883c9db06f89da5e1c7c9`
