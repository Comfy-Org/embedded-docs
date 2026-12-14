# Criar Órbita de Câmera

Constrói um rig de câmeras ao redor do alvo da primeira câmera: um prato giratório por padrão, uma varredura inclinada quando `pitch` está definido e, opcionalmente, vistas diretas para baixo e para cima. Conecte uma malha em vez de uma câmera para orbitar uma câmera frontal que a enquadra. Render Mesh renderiza uma imagem por câmera e Bake Texture From Views as projeta de volta na malha.

## Entradas

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Range |
| --- | --- | --- | --- | --- |
| `camera_info` | Primeira câmera da órbita. Uma lista de câmeras orbita cada câmera nela. Uma malha parte de uma câmera frontal que a enquadra. | LOAD3D_CAMERA / MESH | Sim | - |
| `quantidade` | Câmeras uniformemente espaçadas ao longo da varredura. Padrão: 4. | INT | Sim | 1 a 64 |
| `guinada` | Giro total ao redor do alvo, na direção de yaw do Create Camera Info. Voltas completas param um passo antes da primeira câmera; outras varreduras terminam na última câmera. Padrão: 360.0. | FLOAT | Sim | -720.0 a 720.0 (passo 1.0) |
| `inclinação` | Inclinação total sobre o alvo, positiva subindo como o pitch do Create Camera Info; acima de 90 as câmeras passam por cima. Voltas completas fazem loop como `yaw`. Padrão: 0.0. | FLOAT | Sim | -720.0 a 720.0 (passo 1.0) |
| `polos` | Vistas diretas para baixo e/ou para cima no alvo, adicionadas após a órbita. O topo da imagem delas aponta para longe da câmera de entrada. Padrão: `"none"`. | DYNAMIC_COMBO | Sim | `"none"`<br>`"top"`<br>`"bottom"`<br>`"top and bottom"`<br>`"tilted top and bottom"` |
| `start_yaw` | Giro da câmera de entrada até a primeira câmera da órbita, na direção de yaw do Create Camera Info. Padrão: 0.0. | FLOAT | Não | -360.0 a 360.0 (passo 1.0) |
| `start_pitch` | Inclinação da câmera de entrada até a primeira câmera da órbita, positiva subindo como o pitch do Create Camera Info. Padrão: 0.0. | FLOAT | Não | -360.0 a 360.0 (passo 1.0) |

### Entradas de tilted top and bottom

Disponível quando `poles` está definido como `"tilted top and bottom"`.

| Parâmetro | Descrição | Tipo de Dados | Obrigatório | Range |
| --- | --- | --- | --- | --- |
| `tilt` | Graus que o par se inclina em relação a diretamente para baixo e para cima: o de cima em direção à câmera de entrada, o de baixo para longe dela. Padrão: 45.0. | FLOAT | Sim | -90.0 a 90.0 (passo 1.0) |

## Saídas

| Nome da Saída | Descrição | Tipo de Dados |
| --- | --- | --- |
| `camera_info` | A lista de câmeras do rig, em ordem de órbita seguida pelas vistas dos polos. | LOAD3D_CAMERA |

> Esta documentação foi gerada por IA. Se você encontrar erros ou tiver sugestões de melhoria, sinta-se à vontade para contribuir! [Editar no GitHub](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/CreateCameraOrbit/pt-BR.md)

---
**Source fingerprint (SHA-256):** `dd0b8c0fc325665a32b6e13371aabc18f4225c6ce488a84442798fc99c3ba62d`
