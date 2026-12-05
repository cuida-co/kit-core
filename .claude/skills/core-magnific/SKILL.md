---
name: core-magnific
description: core-magnific — gera imagem e carrossel pelo Magnific gastando o mínimo de crédito: etapa 1 só imagem sem texto, etapa 2 cards, no máximo 3 referências com um papel cada, logo e wordmark por código, retoque pontual de uma palavra, regerar só o que falhou, checklist de QA. Use quando o pedido for gerar imagem, slide, carrossel, capa ou asset visual e a pessoa usa Magnific (Spaces, MCP). Vale também para qualquer skill core que precise de imagem.
---

# core-magnific

Caminho padrão de geração visual do kit: **Magnific** (MCP `claude.ai Mag`).

Regra mãe: **crédito é gasto a cada geração pelo MCP.** Nada roda sem OK explícito da pessoa, e o custo é conferido antes.

## Antes de qualquer geração

1. Chame `magnific_start` uma vez por sessão (plano, créditos, projeto padrão, brand kits).
2. Confirme: projeto, quantidade, formato (carrossel Instagram: 4:5, 1080x1350), resolução, referências, pasta de saída.
3. **Simule o custo** (`simulate_cost`, ou `simulate_spaces` a partir de um nó) e mostre o total. Espere o OK.
4. Se a pessoa tem um Space de carrossel, **use o Space**: duplique a página, troque só os textos, rode. Não recrie do zero.

## O pipe (poupa crédito)

**Etapa 1 — só imagem, sem texto.** Gere o fundo/identidade do slide sem nenhuma palavra: 2 variações por slide, resolução 2k. Escolha uma. Texto gerado junto com a imagem é o que mais faz refazer.

**Etapa 2 — cards.** Sobre a imagem escolhida, o slide recebe o texto. Prompt nesta ordem fixa:

1. `VISUAL BRIEF` — campo, textura, paleta fechada em HEX, margens em px, o que é proibido (gradiente, linhas, formas de letra).
2. `REFERENCE IMAGES` — no máximo **3**, cada uma com **um papel escrito** ("estilo da capa: usar só o visual, nunca as palavras"). Sem papel escrito, não anexe.
3. `SLIDE ROLE` — capa, miolo, virada ou CTA, e o modelo de composição.
4. `COMPOSITION` — zonas por % da altura, alinhamento, quantas linhas, o que fica vazio.
5. `TEXT CONTENT` — cada bloco entre aspas, exatamente como vai aparecer, com "não parafrasear, não omitir, não inventar".
6. `TYPOGRAPHY` — tamanhos relativos, cor por função, palavras de destaque.
7. `NO-GO` — lista curta do que não pode aparecer.

**Logo e wordmark: nunca por IA.** Reserve a zona vazia no prompt (ex.: 18% inferior) e aplique o arquivo oficial por código (Pillow) depois.

**Retoque pontual.** Uma palavra errada: `images_retouch` só naquela palavra. Não regere o slide.

**Regerar só o que falhou.** Rode o checklist abaixo slide a slide e regere apenas os que reprovaram, mudando uma coisa por vez no prompt.

## Checklist de QA (por slide)

- Todo texto presente, sem palavra inventada, acentos corretos.
- Nenhuma palavra cortada ou na margem (64 px laterais, 80 px topo e base).
- Palavras de destaque na cor certa, e só elas.
- Zona do logo vazia.
- Mesma textura e paleta do slide 1.
- Contraste legível no celular (reduza a imagem para 25% e leia).

## Modelos

Use os que o Space da pessoa já define (hoje: `seedream-4-5` em 2k para imagem, `grok-imagine-2` para variações). Para listar: `images_models_list`. Não troque de modelo no meio de um carrossel.

## Entrega

Saídas em `core-output/{skill}/{run_slug}/` com prompts, parâmetros, IDs das gerações e finais. Informe a pasta e os arquivos em link. Nada é publicado.

## Personalização

Antes de produzir, leia `~/.core/marca.md`, `~/.core/editorias.md`, `~/.core/gosto.md` e `~/.instagram-agent/voz.md` quando existirem (Windows: `%USERPROFILE%\.core\`). Autoridade: o pedido na conversa, gosto, marca, editorias, voz, depois os padrões desta skill. Dado que falta vira `[PREENCHER: ...]`. Se nenhum existir, ofereça a entrevista de personalização (skill `core-entrevista`) uma vez.
