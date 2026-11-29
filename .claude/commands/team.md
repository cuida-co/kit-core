---
description: Aciona o Time de Agentes Criativos (Nebu Team) a partir de core/. Roteador reconstruído em 14/09/2026.
---

# /team — roteador de `core/`

> Reconstruído em 14/09/2026. O roteador original de `core/.claude/commands/` não foi encontrado; este arquivo só aponta para o comando real do Nebu Team.

1. `core/Nebu Team/` é a raiz do projeto. Todo caminho relativo citado pelo comando (`squads/`, `_opensquad/`, `skills/`, `scripts/`, `Campanhas/`) é relativo a essa pasta.
2. Leia e siga integralmente `Nebu Team/.claude/commands/team.md` e `Nebu Team/_opensquad/core/runner.pipeline.md`.
3. Comandos `npm run ...` rodam dentro de `core/Nebu Team`. Onde o comando citar `$NEBU_AGENT_LAB_HOME`, use o caminho absoluto de `core/`.
4. O PDF (`render-project-document`) usa o pacote `playwright`. Instale uma vez com `npm install` dentro de `core/Nebu Team` e renderize apontando para um Chromium já instalado, sem baixar navegador:

   ```bash
   cd "core/Nebu Team"
   HUMAN_TEAM_BROWSER_PATH="/Applications/Comet.app/Contents/MacOS/Comet" npm run render-project-document -- "Campanhas/{campaign_slug}"
   ```

   O navegador roda em perfil temporário, sem tocar nos dados do Comet. Sem essa variável, o script usa o navegador do próprio playwright, que só existe depois de `npx playwright install`.

5. Nada é publicado, enviado ou gerado com custo (Higgsfield CLI) sem aprovação explícita da Mozi.
