---
description: Entrevista de personalização (core-entrevista): escreve voz, marca, editorias e gosto para todas as skills core.
---

# /entrevista — roteador

Pedido: $ARGUMENTS

1. Carregue a skill `core-entrevista` (`.claude/skills/core-entrevista/SKILL.md`) e siga o roteiro.
2. Sem argumento: rode as 4 camadas em ordem (marca, voz, editorias, gosto). Com argumento (`marca`, `voz`, `editorias` ou `gosto`): rode só aquela.
3. Os arquivos ficam em `~/.core/` (`voz.md` em `~/.instagram-agent/`). Nada é gravado sem OK da pessoa.
