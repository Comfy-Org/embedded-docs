# Hi3D: Várias vistas para modelo

Construa um modelo 3D a partir de uma vista frontal e, opcionalmente, de vistas traseira, esquerda e direita com o Hi3D v3.0. Os ângulos extras preenchem as superfícies que uma única imagem não consegue mostrar. Os níveis Quality e Master definem quantas faces a malha final terá, e o resultado é um único arquivo GLB ou STL.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `front` | Vista frontal do objeto. Obrigatório. | IMAGE | Sim | Imagem única |
| `back` | Vista traseira opcional do objeto. | IMAGE | Não | Imagem única |
| `left` | Vista opcional do lado esquerdo do objeto. | IMAGE | Não | Imagem única |
| `right` | Vista opcional do lado direito do objeto. | IMAGE | Não | Imagem única |
| `model` | Nível de qualidade. `"Quality"` permite definir `face_count` em até 2,000,000 de faces; `"Master"`, em até 5,000,000. Ao selecionar um nível, suas entradas `texture`, `face_count`, `remove_background`, `format` e `seed` são exibidas. | DYNAMIC_COMBO | Sim | `"Quality"`<br>`"Master"` |

### Entradas do Quality

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `texture` | `"geometry only"` ignora a texturização, `"texture"` adiciona o mapa de cores, `"texture + PBR"` adiciona um mapa de metalicidade-rugosidade (padrão: `"texture + PBR"`). | COMBO | Sim | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `face_count` | Número de faces na malha gerada (padrão: 2000000). | INT | Sim | 100000 a 2000000 (passo 10000) |
| `remove_background` | Recorta o objeto do fundo (padrão: True). Desative para construir a cena inteira, incluindo o fundo. | BOOLEAN | Sim | True / False |
| `format` | Formato do arquivo de saída (padrão: `"GLB"`). STL não possui textura. | COMBO | Sim | `"GLB"`<br>`"STL"` |
| `seed` | Seed que controla se o nó é executado novamente; os resultados não são determinísticos independentemente da seed (padrão: 42). | INT | Sim | 0 a 2147483647 |

### Entradas do Master

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `texture` | `"geometry only"` ignora a texturização, `"texture"` adiciona o mapa de cores, `"texture + PBR"` adiciona um mapa de metalicidade-rugosidade (padrão: `"texture + PBR"`). | COMBO | Sim | `"geometry only"`<br>`"texture"`<br>`"texture + PBR"` |
| `face_count` | Número de faces na malha gerada (padrão: 5000000). | INT | Sim | 100000 a 5000000 (passo 10000) |
| `remove_background` | Recorta o objeto do fundo (padrão: True). Desative para construir a cena inteira, incluindo o fundo. | BOOLEAN | Sim | True / False |
| `format` | Formato do arquivo de saída (padrão: `"GLB"`). STL não possui textura. | COMBO | Sim | `"GLB"`<br>`"STL"` |
| `seed` | Seed que controla se o nó é executado novamente; os resultados não são determinísticos independentemente da seed (padrão: 42). | INT | Sim | 0 a 2147483647 |

**Observação:** Apenas `front` é obrigatório. Conecte qualquer combinação de `back`, `left` e `right`, ou deixe-as vazias.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|---------------|-----------|---------------|
| `model_3d` | O modelo 3D gerado no formato selecionado. | FILE3D |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DMultiViewToModelNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `76ffb4b80bd3c47e7d32a3a59c10f284ed756083342115194097bae93a459cd5`
