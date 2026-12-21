# Hi3D: Imagem para Modelo

Gere um modelo 3D a partir de uma única imagem com o Hi3D v3.0. Escolha um nível: o Flash é o mais rápido e escolhe sua própria contagem de faces; Quality e Master permitem definir um limite de faces para a malha final. O nó retorna um arquivo: um GLB texturizado ou um STL simples para impressão.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `imagem` | Imagem do objeto a ser transformado em modelo 3D. | IMAGE | Sim | Imagem única |
| `modelo` | Nível de qualidade. `"Flash"` é o mais rápido e escolhe sua própria contagem de faces; `"Quality"` e `"Master"` permitem definir `face_count` até 2.000.000 e 5.000.000 de faces. Selecionar um nível revela suas entradas `texture`, `remove_background`, `format` e `seed`. | DYNAMIC_COMBO | Sim | `"Flash"`<br>`"Quality"`<br>`"Master"` |

### Entradas do Flash

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `texture` | `"geometry only"` ignora a texturização, `"texture"` adiciona o mapa de cor, `"texture + PBR"` adiciona um mapa de rugosidade metálica (padrão: `"texture + PBR"`). | COMBO | Sim | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `remove_background` | Recorta o sujeito do fundo (padrão: True). Desative para construir a cena inteira, incluindo o fundo. | BOOLEAN | Sim | True / False |
| `format` | Formato do arquivo de saída (padrão: `"GLB"`). STL não tem textura. | COMBO | Sim | `"GLB"`<br>`"STL"` |
| `seed` | Semente que controla se o nó é executado novamente; os resultados são não determinísticos independentemente da semente (padrão: 42). | INT | Sim | 0 a 2147483647 |

### Entradas do Quality

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `texture` | `"geometry only"` ignora a texturização, `"texture"` adiciona o mapa de cor, `"texture + PBR"` adiciona um mapa de rugosidade metálica (padrão: `"texture + PBR"`). | COMBO | Sim | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `face_count` | Número de faces na malha gerada (padrão: 2000000). | INT | Sim | 100000 a 2000000 (passo 10000) |
| `remove_background` | Recorta o sujeito do fundo (padrão: True). Desative para construir a cena inteira, incluindo o fundo. | BOOLEAN | Sim | True / False |
| `format` | Formato do arquivo de saída (padrão: `"GLB"`). STL não tem textura. | COMBO | Sim | `"GLB"`<br>`"STL"` |
| `seed` | Semente que controla se o nó é executado novamente; os resultados são não determinísticos independentemente da semente (padrão: 42). | INT | Sim | 0 a 2147483647 |

### Entradas do Master

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `texture` | `"geometry only"` ignora a texturização, `"texture"` adiciona o mapa de cor, `"texture + PBR"` adiciona um mapa de rugosidade metálica (padrão: `"texture + PBR"`). | COMBO | Sim | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `face_count` | Número de faces na malha gerada (padrão: 5000000). | INT | Sim | 100000 a 5000000 (passo 10000) |
| `remove_background` | Recorta o sujeito do fundo (padrão: True). Desative para construir a cena inteira, incluindo o fundo. | BOOLEAN | Sim | True / False |
| `format` | Formato do arquivo de saída (padrão: `"GLB"`). STL não tem textura. | COMBO | Sim | `"GLB"`<br>`"STL"` |
| `seed` | Semente que controla se o nó é executado novamente; os resultados são não determinísticos independentemente da semente (padrão: 42). | INT | Sim | 0 a 2147483647 |

**Nota:** `"Flash"` não tem entrada `face_count`; ele mesmo escolhe a contagem de faces.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `model_3d` | O modelo 3D gerado no formato selecionado. | FILE3D |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DImageToModelNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `df3a70b35d8d4d98ab0a7460e9aa7da697eca0a369b3fea9fc0762b92369e043`
