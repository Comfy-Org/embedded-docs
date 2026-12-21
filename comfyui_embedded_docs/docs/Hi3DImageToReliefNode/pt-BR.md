# Hi3D: Imagem para Relevo

Transforme uma imagem em uma malha de relevo imprimível com o Hi3D. Os tamanhos estão em milímetros, então o resultado vai direto para um fatiador.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `imagem` | Imagem a ser transformada em um relevo. | IMAGE | Sim | Imagem única |
| `modelo` | Versão do modelo de relevo Hi3D (padrão: `"pro"`). | COMBO | Sim | `"base"`<br>`"pro"` |
| `width_mm` | Largura da imagem inteira, incluindo as margens transparentes, em milímetros (padrão: 40). | INT | Sim | 20 a 600 |
| `height_mm` | Altura do relevo em milímetros (padrão: 1.3). | FLOAT | Sim | 0.1 a 50.0 (passo 0.1) |
| `estilo` | `"emboss"` eleva o sujeito, `"engrave"` o entalha (padrão: `"emboss"`). | COMBO | Sim | `"emboss"`<br>`"engrave"` |
| `plano de fundo` | `"remove"` recorta o relevo até o contorno do sujeito, `"keep"` o constrói sobre uma placa de base. Selecionar uma opção revela suas próprias entradas. | DYNAMIC_COMBO | Sim | `"remove"`<br>`"keep"` |
| `formato` | Formato do arquivo de saída (padrão: `"GLB"`). STL não tem cor. | COMBO | Sim | `"GLB"`<br>`"STL"` |
| `semente` | Semente que controla se o nó é executado novamente; os resultados não são determinísticos, independentemente da semente (padrão: 42). | INT | Sim | 0 a 2147483647 |

### Entradas do modo remover

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `strength` | Quanto da imagem ao redor do sujeito é recortado. Valores mais altos removem mais (padrão: 0.02). | FLOAT | Sim | 0.0 a 1.0 (passo 0.01) |

### Entradas do modo manter

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `base_shape` | Forma da placa de base (padrão: `"square"`). | COMBO | Sim | `"square"`<br>`"circle"` |
| `base_thickness_mm` | Espessura da placa de base em milímetros (padrão: 1.0). | FLOAT | Sim | 0.1 a 20.0 (passo 0.1) |

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|-------------|-------------|-----------|
| `model_3d` | A malha de relevo no formato selecionado. | FILE3D |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Hi3DImageToReliefNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `3ea79075f2625299aa590829c1694948dc1040c3b634c74399d2ad91f264535e`
