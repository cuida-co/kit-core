---
description: Aciona o Time de Agentes Criativos (core-team).
---

# /team — roteador

1. `core-team/` é a raiz do projeto. Todo caminho relativo citado pelo comando (`squads/`, `_opensquad/`, `skills/`, `scripts/`, `Campanhas/`) é relativo a essa pasta.
2. Leia e siga integralmente `core-team/.claude/commands/team.md` e `core-team/_opensquad/core/runner.pipeline.md`.
3. Comandos `npm run ...` rodam dentro de `core-team`. Onde o comando citar `$CORE_HOME`, use o caminho absoluto da raiz deste repositório.
4. O PDF (`render-project-document`) usa o pacote `playwright`. Instale uma vez com `npm install` dentro de `core-team` e renderize apontando para um Chromium já instalado, sem baixar navegador:

   ```bash
   cd "core-team"
   CORE_TEAM_BROWSER_PATH="/Applications/Comet.app/Contents/MacOS/Comet" npm run render-project-document -- "Campanhas/{campaign_slug}"
   ```

   O navegador roda em perfil temporário, sem tocar nos dados do Comet. Sem essa variável, o script usa o navegador do próprio playwright, que só existe depois de `npx playwright install`.

5. Nada é publicado, enviado ou gerado com custo (Higgsfield CLI) sem aprovação explícita da pessoa.
