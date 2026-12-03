---
description: Prompt de imagem cinematográfica como diretor de fotografia (core-images).
---

# /image — roteador

Pedido: $ARGUMENTS

1. `core-images/` é a raiz do produto.
2. Leia e siga `core-images/imageprompts.md`.
3. Siga o fluxo da seção 0 do guia: entender o pedido, perguntar só aspect ratio e resolução, gerar o prompt e salvar em `core-output/image/{run_id}/prompt.txt`.
4. Render: `python3 "core-images/scripts/render_image.py" check-cli` e, com OK da pessoa (tem custo), `python3 "core-images/scripts/render_image.py" render core-output/image/{run_id}/prompt.txt --aspect-ratio 4:5 --resolution 2k --output-dir core-output/image/{run_id}` (com `--reference arquivo.png` quando houver referência).
5. Marca com DNA no `core-dna/projetos/{marca}/`: o DNA manda na direção visual.
