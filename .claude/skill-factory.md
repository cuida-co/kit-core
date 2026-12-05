# Skill-Factory — `/instalar`

Transforma cada produto do Kit Core numa skill autocontida do Claude Code, instalada em `~/.claude/skills/` (Windows: `%USERPROFILE%\.claude\skills\`), para a pessoa usar em qualquer pasta. O repositório continua igual: a instalação só copia.

## Fila de skills

| Skill | Pasta de origem | Entrada da skill |
|---|---|---|
| `core-image` | `core-images/` | `imageprompts.md` |
| `core-product` | `core-cinematic/` | `CLAUDE.md` → `COMECE-AQUI.md`; `_template/`; `product-ad-cinema/` |
| `core-dna` | `core-dna/` | `CLAUDE.md` + `scripts/render-dna-pdf.py` |
| `core-carrossel` | `core-carrossel/` | `00-README.md` |
| `core-social` | `core-social/` | `CLAUDE.md` (Instagram Agent + desdobramento) |
| `core-team` | `core-team/` | `.claude/commands/team.md` + `_opensquad/core/runner.pipeline.md` |
| `core-motion` | `core-motion/` | `Motion.md` + `pipeline/` (Remotion) |

O Instagram Agent tem instalador próprio: além da `core-social`, rode `python3 "core-social/instagram-agent/instalar.py"`, que instala as 13 skills `ig-` e a `instagram-agent` e cria `~/.instagram-agent/voz.md`.

As skills do kit já ficam em `.claude/skills/` neste repositório (padrão: carregam sozinhas ao abrir a pasta no Claude Code; uma pasta `Skills/` solta não carrega). O `/instalar` leva as skills para `~/.claude/skills/` só para uso fora do repositório.

`core-magnific` e `core-entrevista` não têm pasta de produto: são só skills (`.claude/skills/`). No `/instalar`, copie cada uma como está para `~/.claude/skills/{nome}/`.

## Fluxo obrigatório

1. **Ler.** Para cada produto da fila, ler a pasta de origem e a linha dele no `CLAUDE.md` da raiz.
2. **Apresentar a fila.** Mostrar a tabela acima com o que já existe em `~/.claude/skills/` (instalar ou atualizar). Perguntar se instala todas ou só algumas.
3. **Esperar OK explícito.** Nada é copiado antes disso.
4. **Criar uma skill por vez**, em fila:
   1. Criar `~/.claude/skills/{nome}/`.
   2. Copiar a pasta de origem inteira para `~/.claude/skills/{nome}/references/`, sem alterar os arquivos. Não copiar `node_modules/`, `.venv/`, `dist/`, `campaigns/*` (só o `README.md`), `output/` nem `core-output/`.
   3. Escrever `~/.claude/skills/{nome}/SKILL.md` no padrão da `anthropic-skills:skill-creator`:
      - `name` e `description` com as frases que a pessoa usa para pedir aquilo (tirar da tabela de roteamento do `CLAUDE.md` da raiz);
      - corpo curto que diz qual arquivo de `references/` ler primeiro e segue o roteador `.claude/commands/{comando}.md` do produto;
      - regra de caminho: todo caminho que no repositório começa pela pasta do produto (ou por `$CORE_HOME/{pasta}`) passa a apontar para `references/` desta skill;
      - regra de saída: `core-output/{skill}/{run_slug}/` na pasta atual da pessoa (core-social: `{pasta-de-entrada}/desdobramento/`; core-product: `core-output/product/campaigns/{campanha}/`, copiando `references/_template/`);
      - as regras gerais do `CLAUDE.md` da raiz que valem para o produto (Magnific via `core-magnific`, custo simulado e com OK, nada é publicado).
   4. Dependências de script, uma vez por skill, dentro da própria skill:
      - `core-dna`: `python3 -m venv references/scripts/.venv` e `references/scripts/.venv/bin/pip install reportlab pillow` (Windows: `references\scripts\.venv\Scripts\pip`).
      - `core-motion`: `npm install` dentro de `references/pipeline/` (Node 18+ e ffmpeg no computador).
   - `core-team`: `npm install` dentro de `references/` só se a pessoa for gerar o PDF.
   5. Conferir: o `SKILL.md` abre, todo arquivo citado existe em `references/`, e os scripts respondem `--help`.
5. **Entrevista (faz parte do `/instalar`).** Depois de instalar, carregue `core-entrevista` e siga o roteiro: de 10 a 15 minutos, escreve `voz.md`, `marca.md`, `editorias.md` e `gosto.md`. A pessoa pode pular uma camada ou todas; nesse caso avise que é só pedir "refaz a entrevista" ou "refaz só a camada de gosto" quando quiser. Se as camadas já existem, pergunte qual atualizar e não sobrescreva sem OK.
6. **Relatório final.** Lista do que foi instalado ou atualizado, o que falhou e por quê, e o lembrete: abrir uma sessão nova do Claude Code para as skills aparecerem; geração de imagem e vídeo precisa do conector Magnific logado.

## Regras

- Não usar instaladores antigos (`install/install.sh`, `install/install.ps1`, `install/install-global-commands.py`).
- Se o repositório tiver um `.gitignore` com `data/`, a pasta de conhecimento dos agentes do core-team (`squads/team/pipeline/data/`) ainda precisa ir para a skill: copiar pelo sistema de arquivos, não pelo `git ls-files`.
- Atualizar uma skill instalada substitui `references/` inteira e reescreve o `SKILL.md`. Avisar antes se a pessoa editou algo lá dentro.
