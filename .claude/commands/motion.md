---
description: Motion graphics em código (core-motion): decupagem visual + pipeline Remotion com legendas por palavra e beat-matching.
---

# /motion — roteador

Pedido: $ARGUMENTS

1. `core-motion/` é a raiz do produto: `Motion.md` (agente de decupagem) e `pipeline/` (código Remotion).
2. **Decupagem:** leia e siga `core-motion/Motion.md`: briefing → estrutura proposta → decupagem completa. Salve em `core-output/motion/{run_slug}/decupagem.md`.
3. **Vídeo:** com a decupagem aprovada, carregue a skill `core-motion` (`.claude/skills/core-motion/SKILL.md`). Ela converte a decupagem em plano, encaixa os cortes nas batidas, gera as legendas e renderiza o MP4 com `core-motion/pipeline/`.
4. Só vá ao passo 3 depois do OK na decupagem.
