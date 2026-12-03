---
description: Constrói ou audita o DNA Criativo de uma marca (core-dna).
---

# /dna — roteador

Pedido: $ARGUMENTS

1. `core-dna/` é a raiz do produto. Caminhos citados (`inteligencias/`, `projetos/`, `scripts/`) são relativos a essa pasta.
2. Leia e siga `core-dna/CLAUDE.md` (Maestro do DNA). O guia humano é `core-dna/👋 COMECE-AQUI.md`.
3. Cada marca vive em `projetos/{marca}/`, com `referencias/`, `resultado/` e um `CLAUDE.md` próprio. Antes de criar projeto novo, liste `projetos/`.
4. O PDF do DNA sai por `scripts/render-dna-pdf.py` , que roda no ambiente isolado `scripts/.venv` (reportlab e pillow):

   ```bash
   cd "core-dna"
   scripts/.venv/bin/python scripts/render-dna-pdf.py "projetos/{marca}"
   ```

   Se o `.venv` sumir: `python3 -m venv scripts/.venv && scripts/.venv/bin/pip install reportlab pillow`. O script usa as fontes Helvetica Neue LT de `~/Library/Fonts` e cai para Helvetica se faltarem.
5. Marca que já tem DNA em `projetos/{marca}/`: esse DNA é a verdade; o core-dna atualiza, não recomeça do zero.
6. Notion é opcional. Nada é publicado, enviado ou gerado com custo sem aprovação explícita da pessoa.
