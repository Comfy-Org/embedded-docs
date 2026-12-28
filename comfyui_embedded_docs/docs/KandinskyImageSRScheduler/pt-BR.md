# Agendador Kandinsky ImageSR

O nó Kandinsky ImageSR Scheduler constrói a programação de sigmas para o Kandinsky ImageSR, que refina uma imagem ampliada em uma única etapa Euler. Amplie a imagem com bicúbica por `scale`, divida-a em blocos de 1024x1024 ou maiores com 25% de sobreposição, codifique-os com o VAE do FLUX.1, amostre a etapa única e mescle os blocos decodificados com a mesma sobreposição. Blocos maiores pontuam ligeiramente mais alto e usam mais VRAM.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Intervalo |
|-----------|-------------|-----------|----------|-------|
| `escala` | O fator pelo qual a imagem foi ampliada, 4 para qualquer valor maior. Valores entre 1, 2 e 4 interpolam entre os níveis de referência (padrão: 2.0). | FLOAT | Sim | 1.0 a 4.0 (passo: 0.01) |
| `criatividade` | Valores mais altos geram mais detalhes novos. Valores fracionários interpolam entre os níveis de referência (padrão: 4.0). | FLOAT | Sim | 0.0 a 8.0 (passo: 0.1) |

**Nota:** `creativity` define o sigma inicial da etapa única. A saída é uma programação de dois valores que termina em zero.

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
|-------------|-------------|-----------|
| `SIGMAS` | Uma programação de sigmas de dois valores para a única etapa Euler do Kandinsky ImageSR. | SIGMAS |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/KandinskyImageSRScheduler/pt-BR.md)

---
**Source fingerprint (SHA-256):** `586cab5f56865ad4282f4f5aefc34e00318bfdd6f350889b4012172391c32ba9`
