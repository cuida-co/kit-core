---
description: Atalho do desdobramento (core-social) — pasta com texto e imagens vira peças para Instagram Feed, Stories e LinkedIn.
---

# /desdobrar — atalho do desdobramento

Pasta de entrada: $ARGUMENTS

1. Leia `core-social/CLAUDE.md` e siga `core-social/.claude/skills/desdobrar/SKILL.md` com essa pasta. Script: `core-social/scripts/desdobrar.py`.
2. A pasta precisa de 1 `.txt` com legenda ou briefing e 1 ou mais imagens. Sem pasta no pedido: pergunte o caminho antes de qualquer coisa.
3. Saída em `<pasta>/desdobramento/`, finais em `<pasta>/desdobramento/output/`.
4. As peças saem pelo pipe da skill `core-magnific` e gastam crédito: simular custo e pedir OK antes. Nada é publicado.
5. Chamado de dentro de outra skill: rode como subfluxo e volte para a skill de origem ao terminar.
