---
description: Prompt de imagem cinematográfica como diretor de fotografia (Nebu Images) a partir de core/. Roteador reconstruído em 15/09/2026.
---

# /image — roteador de `core/`

> Reconstruído em 15/09/2026. O comando original não foi encontrado; este arquivo só aponta para as instruções da pasta do produto.

Pedido: $ARGUMENTS

1. `core/Nebu Images/` é a raiz do produto.
2. Leia e siga `Nebu Images/imageprompts.md` (versão do `/image`). O `core/imageprompts.md` é a versão genérica anterior; não use como fluxo.
3. Siga o fluxo da seção 0 do guia até o prompt: entender o pedido, perguntar só aspect ratio e resolução, gerar o prompt e salvar em `Nebu Images/output/{run_id}/prompt.txt`.
4. **Render bloqueado:** `Nebu Images/scripts/render_image.py` não foi recuperado, então o comando de render do guia não roda. Entregue o prompt salvo. Render pelo Higgsfield CLI só com OK da Mozi (tem custo), conferindo a sintaxe em `higgsfield --help` antes.
5. Para marca com `DNA.md`, o DNA manda na direção visual. Complemento de método: `Mente/Base/Engine/visual/prompt-cinematografico.md`.
