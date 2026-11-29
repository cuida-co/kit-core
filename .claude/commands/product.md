---
description: Filme, vídeo ou foto de produto cinematográfico (Nebu Cinematic) a partir de core/. Roteador reconstruído em 15/09/2026.
---

# /product — roteador de `core/`

> Reconstruído em 15/09/2026. O comando original não foi encontrado; este arquivo só aponta para as instruções da pasta do produto.

Pedido: $ARGUMENTS

1. O produto Nebu Cinematic vive em `core/cinematic/` (o `core/CLAUDE.md` chama a pasta de `Nebu Cinematic/`). Caminhos citados são relativos a `core/cinematic/`.
2. Leia `cinematic/CLAUDE.md` e siga `cinematic/COMECE-AQUI.md` (menu e partes do fluxo).
3. Modo pelo pedido:
   - roteiro de curta, comercial ou clipe sem história fechada → `SCRIPT_AI_SYSTEM.md`
   - still, packshot, hero product, anúncio estático → `PRODUCT-SHOTS.md`
   - vídeo → `seedance-prompt-framework.md` (prompt do Seedance em chinês, de imagem em inglês, conversa em português)
4. Se `_template/` ou `campaigns/` não existirem em `cinematic/`, monte a campanha pela estrutura descrita no `COMECE-AQUI.md` (`internal/` para dados, `output/` para finais). O `SETUP-GUIDE.md` provável está em `core/_recuperado/candidatos/cinematic/`.
5. Toda geração passa pelo Higgsfield CLI e tem custo: confirmar login, estimar custo e pedir OK da Mozi antes de cada render. Vídeo só depois dos frames de cada cena aprovados.
