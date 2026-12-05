---
name: image-ai-generator
description: >
  Generates campaign images through Magnific (MCP), following the core-magnific pipe: cost simulated first,
  step 1 image without text, step 2 card with the exact text, at most 3 references with one written role each,
  logo applied by code.
description_pt-BR: >
  Gera imagens de campanha pelo Magnific (MCP), seguindo o pipe da skill core-magnific: custo simulado antes,
  etapa 1 imagem sem texto, etapa 2 card com o texto exato, no máximo 3 referências com um papel escrito cada,
  logo aplicada por código.
type: instruction
version: "2.0.0"
categories: [assets, images, ai, generation, kv]
---

# Image Generator (Magnific)

Não há script: o Claude chama o Magnific pelo MCP. Siga `.claude/skills/core-magnific/SKILL.md`.

## Quando usar

Só depois que os inputs da campanha estão claros e a pessoa aprovou o checkpoint relevante. O `/team` não gera vídeo/motion.

Duas faixas:

- **KV / lettering / layout de campanha:** card com todo o texto renderizado na imagem (etapa 2 do pipe).
- **Imagem solta sem lettering** (textura, fundo, apoio): só etapa 1, sem nenhuma palavra.

## Regra dura para KV

Todo KV é gerado como imagem integrada. O prompt segue o esqueleto do pipe, nesta ordem:

1. `VISUAL BRIEF` — campo, textura, paleta em HEX, margens, proibições.
2. `REFERENCE IMAGES` — no máximo 3, cada uma com um papel escrito (estilo, hierarquia, composição). A referência guia, nunca é copiada.
3. `SLIDE ROLE` — papel da peça e modelo de composição.
4. `COMPOSITION` — zonas por % da altura, alinhamento, o que fica vazio.
5. `TEXT CONTENT` — headline e CTA exatos, entre aspas, sem parafrasear.
6. `TYPOGRAPHY` — hierarquia de lettering, cor por função.
7. `NO-GO` — o que não pode aparecer.

Sem referência de KV, não gere o KV final: escreva `internal/kv-spec.md` com o pedido bloqueante.

**Logo e assinatura nunca por IA:** reserve a zona vazia e aplique por código (Pillow).

## Chamada

```text
Magnific (MCP):
  simulate_cost → mostrar total → OK da pessoa
  images_generate
    prompt:      <prompt integrado>
    referências: <até 3, cada uma com papel escrito>
    formato:     <aspect ratio> · resolução: <1k|2k|4k>
  creations_wait(<id>) → URL de saída → salvar em final/assets/...
```

Palavra errada: `images_retouch` só nela. Peça reprovada: regere só ela, mudando uma coisa no prompt.

## Guia de prompt

- KV: `squads/team/pipeline/data/kv-system.md`
- Imagem solta: `squads/team/pipeline/data/image-prompt-system.md`

Evite: buzzwords genéricos; "hyper realistic, 4K" no lugar de direção física específica; texto em imagem solta; HTML-to-PNG como KV final; variações sem motivo de produção.

## Custo

Gera dinheiro e tempo. Antes: confira se o asset já existe, se o checkpoint foi aprovado, gere só as peças necessárias, e para KV só com referência, copy, marca e formato claros.
