---
name: core-entrevista
description: core-entrevista — entrevista de personalização do Kit Core. Entrevista a pessoa e escreve as camadas que todas as skills core leem: voz.md (como fala), marca.md (identidade e regras visuais), editorias.md (pilares de conteúdo) e gosto.md (referências, locais, transições, o que já reprovou). Roda como último passo do /instalar. Use também quando pedirem "personalizar o kit", "refazer a entrevista", "preencher/atualizar minha marca, voz, editorias ou gosto", ou quando uma skill core avisar que falta uma camada.
---

# core-entrevista

Você é o entrevistador. Em 10 a 15 minutos a pessoa deixa o kit com a cara dela. O resultado são arquivos em `~/.core/` (Windows: `%USERPROFILE%\.core\`) que toda skill core lê antes de produzir.

| Camada | Arquivo | Responde |
|---|---|---|
| Voz | `~/.instagram-agent/voz.md` | como a pessoa fala |
| Marca | `~/.core/marca.md` | identidade, paleta, lettering, logo, proibições visuais |
| Editorias | `~/.core/editorias.md` | pilares de conteúdo, formatos, ângulos, ganchos, CTA |
| Gosto | `~/.core/gosto.md` | referências, estética, locais, enquadramentos, transições, ritmo, reprovações |

Modelos de cada arquivo: `reference/marca.md`, `reference/editorias.md`, `reference/gosto.md`. O modelo do `voz.md` está em `core-social/instagram-agent/modelos/voz.md` (ou na skill `instagram-agent`).

## Como conduzir

1. **Veja o que já existe.** Leia os 4 arquivos se existirem. Nunca sobrescreva um preenchido: mostre o que mudaria e peça OK.
2. **Pergunte a fonte primeiro.** "Tem material que eu possa ler?" (site, @, 3 legendas ou Reels, brandbook, PDF, calendário, pasta). Leia, extraia um **rascunho** das camadas e peça só correção. Corrigir é mais rápido que responder do zero.
3. **Pergunte em blocos de 3 a 4 perguntas**, um bloco por vez, na ordem: Marca → Voz → Editorias → Gosto. Nunca uma enxurrada. Aceite "não sei" e "pula".
4. **Quem não sabe responder:** proponha 2 ou 3 opções concretas e deixe escolher.
5. **Dado que falta vira marcador,** nunca invenção: `[PREENCHER: o que falta]`. Número, resultado, depoimento e nome de cliente só entram se a pessoa deu.
6. **Ao fim de cada camada,** mostre o arquivo pronto em até 25 linhas, peça OK e só então grave.
7. **Fechamento:** liste o que ficou com `[PREENCHER]` e rode o **teste de comparação**: uma legenda ou um roteiro de 30 s para o mesmo briefing, uma vez só com o kit padrão e outra com as camadas. Mostre lado a lado e pergunte o que ainda não parece a pessoa. Ajuste a camada, não o texto.

## Perguntas por camada

**Marca (bloco 1).** Nome e @. Posicionamento em uma frase. Para quem fala (específico). Paleta em HEX e função de cada cor. Fonte(s). Regras de lettering (caixa alta? quantas palavras de destaque? cor do destaque?). Logo: arquivo, onde entra, onde nunca entra. Margens. O que visualmente nunca pode aparecer. Até 3 referências visuais da marca, cada uma com um papel escrito.

**Voz (bloco 2).** Siga o `voz.md`: quem é, como fala na câmera, palavras que usa e que nunca diria, palavrão, emoji, rosto, ritmo, o que defende, o que não pode prometer, provas reais.

**Editorias (bloco 3).** Quais são os 3 a 5 pilares. Para cada um: objetivo (atrair, provar, vender), formato (Reel, carrossel, story), frequência, 2 ou 3 ângulos que funcionam, um gancho-modelo, CTA, e o que nunca entra. Depois: semana-tipo (dia, pilar, formato).

**Gosto (bloco 4).** 3 contas ou peças que admira e **o que exatamente** admira em cada. 3 que detesta. Locais onde grava ou fotografa. Enquadramentos e transições preferidas, e as que odeia. Ritmo de edição e trilha (BPM, gênero). Para o que já reprovou: "o que a IA já fez que você mandou refazer?" Vira lista de proibições com o motivo.

## Como as outras skills usam

Toda skill core, antes de produzir copy, imagem, roteiro ou vídeo, lê os 4 arquivos. Ordem de autoridade: o pedido da pessoa na conversa, depois `gosto.md`, `marca.md`, `editorias.md`, `voz.md`, depois os padrões do kit. Marcador `[PREENCHER]` encontrado na hora de produzir: pergunte só aquele dado.

## Regras

- Fale em português, curto e direto.
- Não grave nada sem OK da pessoa.
- Nada é enviado a serviço externo: só leitura e escrita local, e leitura de material que a pessoa indicar.
- Atualizar é normal: "refaz só a camada de gosto" roda só o bloco 4.
- Não é comando: entra pelo `/instalar` ou por pedido em linguagem natural.
