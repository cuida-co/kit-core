# Kit Core

sistemas Core para usar com o Claude Code (e o Codex): imagem, filme de produto, DNA de marca, carrossel de notícia, Instagram, time de agentes e motion.

## Instalar

1. Instale o Claude Code (Mac, Linux ou Windows) pela documentação oficial.
2. Instale o Higgsfield CLI e faça login uma vez: `npm install -g @higgsfield/cli` e `higgsfield auth login`. Sem isso, os sistemas entregam só prompt e plano, sem imagem nem vídeo.
3. Abra esta pasta no terminal e rode `claude`.
4. Teste: `/image um retrato numa janela com luz de fim de tarde`.

Para usar os sistemas em qualquer pasta, e não só aqui, rode `/instalar`. Ele transforma cada produto numa skill em `~/.claude/skills/` (roteiro em `.claude/skill-factory.md`).

## Comandos

| Comando | O que faz |
|---|---|
| `/image` | Prompt cinematográfico e render de imagem (Nano Banana 2). |
| `/product` | Campanha cinematográfica: roteiro, personagens, frames, vídeo; anúncio de produto a partir de foto. |
| `/dna` | Cria, audita e usa o DNA criativo de uma marca, com PDF. |
| `/carrossel` | Carrossel de notícia com rotina, Notion e render. |
| `/social` | Instagram Agent: Reels com nota no gancho, legenda, carrossel, stories, plano da semana, perfil, métricas, comentários, direct e humanizador. |
| `/desdobrar` | Pasta com texto + imagens vira peças para Feed, Stories e LinkedIn. |
| `/team` | Time de agentes criativos para campanha completa. |
| `/motion` | Decupagem de Reel de motion graphics. |
| `/instalar` | Instala os produtos como skills globais. |

## Estrutura

```
CLAUDE.md            regras e roteamento (AGENTS.md aponta pra ele)
.claude/commands/    um roteador por comando
.claude/skill-factory.md
core-images/         /image (guia + scripts/render_image.py)
core-cinematic/      /product (guias, _template/, campaigns/, product-ad-cinema/)
core-dna/            /dna
core-carrossel/      /carrossel
core-social/         /social e /desdobrar (instagram-agent/ + desdobrar)
core-team/           /team
core-motion/         /motion
modelo/              modelos de ata, decisão e ficha de cliente
```

## O que ainda não está pronto

- **core-motion:** só a decupagem. O pipeline de código que gera o vídeo (Remotion, legendas, beat-matching) não está no repositório.
