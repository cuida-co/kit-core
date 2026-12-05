# Kit Core

sistemas Core para usar com o Claude Code (e o Codex): imagem, filme de produto, DNA de marca, carrossel de notícia, Instagram, time de agentes e motion.

## Instalar

1. Instale o Claude Code (Mac, Linux ou Windows) pela documentação oficial.
2. Conecte o Magnific ao Claude Code (conector `claude.ai Mag`, login uma vez). Sem isso, os sistemas entregam só prompt e plano, sem imagem nem vídeo.
3. Abra esta pasta no terminal e rode `claude`.
4. Teste: `/image um retrato numa janela com luz de fim de tarde`.

As skills já vêm em `.claude/skills/` e carregam sozinhas quando você abre esta pasta no `claude`. Para usar os sistemas em qualquer pasta, e não só aqui, rode `/instalar`. Ele transforma cada produto numa skill em `~/.claude/skills/` (roteiro em `.claude/skill-factory.md`).

## Comandos

| Comando | O que faz |
|---|---|
| `/image` | Prompt cinematográfico e render de imagem (Magnific). |
| `/product` | Campanha cinematográfica: roteiro, personagens, frames, vídeo; anúncio de produto a partir de foto. |
| `/dna` | Cria, audita e usa o DNA criativo de uma marca, com PDF. |
| `/carrossel` | Carrossel de notícia com rotina, Notion e render. |
| `/social` | Instagram Agent: Reels com nota no gancho, legenda, carrossel, stories, plano da semana, perfil, métricas, comentários, direct e humanizador. |
| `/desdobrar` | Pasta com texto + imagens vira peças para Feed, Stories e LinkedIn. |
| `/team` | Time de agentes criativos para campanha completa. |
| `/motion` | Decupagem de Reel animado e vídeo em código (Remotion): lettering, legendas por palavra e cortes nas batidas. Precisa de Node 18+ e ffmpeg. |
| `/entrevista` | Entrevista de 10 a 15 min que escreve a sua voz, marca, editorias e gosto. Todas as skills passam a produzir com a sua cara. |
| `/instalar` | Instala os produtos como skills globais. |

## Estrutura

```text
Magnific (MCP):
  images_generate
    prompt:      <prompt do slide/imagem>
    referências: <até 3, cada uma com papel escrito>
    formato:     <aspect ratio> · resolução: <1k|2k|4k>
  creations_wait(<id da geração>) → URL de saída
  (antes do lote: simulate_cost e OK da pessoa)
```
