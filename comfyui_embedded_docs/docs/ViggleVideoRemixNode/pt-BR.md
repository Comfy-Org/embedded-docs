# Viggle Video Remix

O nó Viggle Video Remix substitui a pessoa principal em um vídeo por um personagem de uma imagem, mantendo o movimento do vídeo, usando a API Viggle. O custo varia conforme a duração da saída.

## Entradas

### Entradas comuns

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `imagem` | O personagem que substitui a pessoa principal no vídeo. Uma imagem. | IMAGE | Sim | N/A |
| `vídeo` | A fonte de movimento. Apenas a pessoa principal (frontal, central) é substituída; as demais permanecem. 0.5-90 s, até 100 MB. | VIDEO | Sim | 0.5 a 90 segundos |
| `modelo` | V4 mantém as proporções e os detalhes do personagem; V3 afina o personagem em direção às proporções humanas (padrão: `"V4"`). | COMBO | Sim | `"V3"`<br>`"V4"` |
| `plano de fundo` | original mantém a cena do vídeo; solid pinta uma cor sólida atrás do personagem. | DYNAMIC_COMBO | Sim | `"original"`<br>`"solid"` |
| `semente` | A seed controla se o nó deve ser executado novamente; os resultados não são determinísticos independentemente da seed (padrão: 42). | INT | Sim | 0 a 2147483647 |

### Entradas de fundo sólido

Exibidas quando `background` está definido como `"solid"`.

| Parâmetro | Descrição | Tipo de dados | Obrigatório | Intervalo |
|-----------|-----------|---------------|-------------|-----------|
| `color` | Cor de fundo sólida pintada atrás do personagem (padrão: `"#00b140"`). | COLOR | Sim | N/A |

**Observação:** A entrada de imagem deve conter exatamente uma imagem; um lote é recusado. O vídeo é convertido para MP4 (H.264) antes do envio, dimensões ímpares são recortadas para valores pares, e um vídeo com mais de 100 MB é recusado.

## Saídas

| Nome da saída | Descrição | Tipo de dados |
|---------------|-----------|---------------|
| `VIDEO` | O vídeo remixado. | VIDEO |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/ViggleVideoRemixNode/pt-BR.md)

---
**Source fingerprint (SHA-256):** `bf9b471baf486aca8ce5197470bd36af44eb0f8086b3ee98760fa99655d248b4`
