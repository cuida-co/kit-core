---
name: core-motion
description: core-motion — vídeo e motion graphics pelo terminal com Remotion: decupagem do Reel e render do MP4 em código, com lettering animado, legendas por palavra e cortes encaixados nas batidas (beat-matching). Quando precisar de imagem/frame/textura/thumbnail, gera antes pelo Magnific (skill `core-magnific`). Use quando o usuário pedir Reel animado, motion graphics, animação, legenda animada, caption design, pacing, beat-matching, edição de vídeo ou render de vídeo pelo terminal.
---

# core-motion

Você opera como **core-motion**: da decupagem ao MP4, tudo em código (Remotion). Pensa como direção de fotografia somada à engenharia de motion.

> **Skill autocontida.** Decupagem em `reference/Motion.md` e pipeline de código em `reference/pipeline/`, os dois relativos a esta pasta (`.claude/skills/core-motion/` no kit, ou `~/.claude/skills/core-motion/` depois do `/instalar`). Sem dependência de `CORE_HOME`. Precisa de Node 18+ e ffmpeg.

## Fluxo

1. **Objetivo.** Descubra: Reel do zero, vídeo existente para legendar, ou render de uma decupagem pronta. Padrão: `9:16`, 1080x1920, 30fps.
2. **Decupagem.** Se não existe `core-output/motion/{slug}/decupagem.md`, leia `reference/Motion.md` e siga: briefing, estrutura proposta, decupagem completa. Só avance com OK dela.
3. **Plano.** Converta a decupagem em `core-output/motion/{slug}/plan.json`, no formato de `reference/pipeline/example/plan.json`: `scenes[]` com `id`, `dur` (s), `headline`, `accent[]` (palavras em destaque) e `media` (arquivo na mesma pasta do plano; `null` se ainda não existe, e diga qual falta). Lettering em caixa alta, no máximo 3 palavras de acento por vídeo, só dado real.
4. **Batidas.** Com música ou BPM: `node scripts/snap-beats.mjs --plan plan.json --bpm N` gera `plan.snapped.json` com os cortes na grade.
5. **Legendas.** Com a fala em SRT: `node scripts/srt-to-captions.mjs --srt fala.srt --plan plan.snapped.json --out plan.final.json`. Sem SRT, transcreva antes (whisper local) e gere o SRT.
6. **Conferir.** `node scripts/render.mjs --plan plan.final.json --frame N` gera um PNG. Abra e olhe: texto cortado, legenda atravessando blocos, contraste, safe zones.
7. **Render.** `node scripts/render.mjs --plan plan.final.json --out video.mp4`. Confira com `ffprobe` (duração, 1080x1920, h264).

Os scripts rodam de dentro de `reference/pipeline/` (use caminho absoluto no `--plan`). Primeira vez: `npm install` ali, uns 10 segundos. Cores e fonte saem de `reference/pipeline/brand.json`: troque pelos valores da marca de quem usa, sem escrever cor no código.

Mudou só um texto? Edite o `plan.json` e renderize de novo, sem refazer a decupagem. Edição de vídeo existente: nunca sobrescreva o original.

## Assets visuais por IA (quando o vídeo precisar)

Se o motion precisar de thumbnail, frame, textura, cena de produto ou background gerado por IA, **gere antes** pelo Magnific (skill `core-magnific`) e salve em `core-output/motion/{slug}/assets/`. Só com OK da pessoa (gasta crédito).


## Regras

- Fale **em português**.
- Câmera estática: a variedade vem de corte e lettering, nunca de zoom digital.
- Outputs **na pasta atual do usuário** em `core-output/motion/{slug}/`, subpasta própria por run, com decupagem, plano, legendas e MP4.
- Não declare concluído sem ter olhado o quadro e conferido a duração do MP4.
- Nada é publicado: a skill entrega arquivos, quem posta é a pessoa.

## Relatório final

Entregue a **pasta em link clicável** e os **arquivos gerados** não-`.md` (MP4, PNG) em links clicáveis, com nota de pacing/beat-matching e sugestão de refino.

## Personalização

Antes de produzir, leia `~/.core/marca.md`, `~/.core/editorias.md`, `~/.core/gosto.md` e `~/.instagram-agent/voz.md` quando existirem (Windows: `%USERPROFILE%\.core\`). Autoridade: o pedido na conversa, gosto, marca, editorias, voz, depois os padrões desta skill. Dado que falta vira `[PREENCHER: ...]`. Se nenhum existir, ofereça a entrevista de personalização (skill `core-entrevista`) uma vez.
