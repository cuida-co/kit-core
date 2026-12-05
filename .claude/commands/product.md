---
description: Filme, vídeo ou foto de produto cinematográfico (core-cinematic).
---

# /product — roteador

Pedido: $ARGUMENTS

1. O produto core-cinematic vive em `core-cinematic/`. Caminhos citados são relativos a `core-cinematic/`.
2. Leia `core-cinematic/CLAUDE.md` e siga `core-cinematic/COMECE-AQUI.md` (menu e partes do fluxo).
3. Modo pelo pedido:
   - roteiro de curta, comercial ou clipe sem história fechada → `SCRIPT_AI_SYSTEM.md`
   - still, packshot, hero product, anúncio estático → `PRODUCT-SHOTS.md`
   - vídeo → `seedance-prompt-framework.md` (prompt do Seedance em chinês, de imagem em inglês, conversa em português)
   - anúncio vertical de 15s a partir de uma foto de produto → `product-ad-cinema/SKILL.md`
4. Campanha nova: copie `_template/` para `campaigns/{nome}/` e preencha os `{{PLACEHOLDER}}` de `internal/` (Parte 1 do `COMECE-AQUI.md`). Setup do ambiente: `SETUP-GUIDE.md`.
5. Toda geração passa pelo Magnific (skill `core-magnific`) e gasta crédito: simular custo e pedir OK da pessoa antes de cada render. Vídeo só depois dos frames de cada cena aprovados.
