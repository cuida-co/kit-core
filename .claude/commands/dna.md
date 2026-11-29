---
description: Constrói ou audita o DNA Criativo de uma marca (Nebu DNA) a partir de core/. Roteador reconstruído em 15/09/2026.
---

# /dna — roteador de `core/`

> Reconstruído em 15/09/2026. O comando original não foi encontrado; este arquivo só aponta para as instruções da pasta do produto.

Pedido: $ARGUMENTS

1. `core/Nebu DNA/` é a raiz do produto. Caminhos citados (`inteligencias/`, `projetos/`, `scripts/`) são relativos a essa pasta.
2. Leia e siga `Nebu DNA/CLAUDE.md` (Maestro do DNA). O guia humano é `Nebu DNA/👋 COMECE-AQUI.md`.
3. Cada marca vive em `projetos/{marca}/`, com `referencias/`, `resultado/` e um `CLAUDE.md` próprio. Antes de criar projeto novo, liste `projetos/`.
4. O PDF do DNA sai por `scripts/render-dna-pdf.py` (versão de 27/08), que roda no ambiente isolado `scripts/.venv` (reportlab e pillow, instalados em 16/09):

   ```bash
   cd "core/Nebu DNA"
   scripts/.venv/bin/python scripts/render-dna-pdf.py "projetos/{marca}"
   ```

   Se o `.venv` sumir: `python3 -m venv scripts/.venv && scripts/.venv/bin/pip install reportlab pillow`. O script usa as fontes Helvetica Neue LT de `~/Library/Fonts` e cai para Helvetica se faltarem.
5. Marca da Mozi ou de cliente que já tem `DNA.md` no vault: esse DNA é a verdade; o Nebu DNA atualiza, não recomeça do zero.
6. Notion é opcional. Nada é publicado, enviado ou gerado com custo sem aprovação explícita da Mozi.
