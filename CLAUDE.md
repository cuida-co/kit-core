# Kit Core

Este repositório reúne os sistemas Core. Este arquivo é a única fonte de regras da raiz. Cada produto tem um `CLAUDE.md` próprio com as regras dele; depois de rotear, siga o da pasta.

## Comandos

| Comando | Produto | Roteador | Primeira leitura |
|---|---|---|---|
| `/image` | core-images | `.claude/commands/image.md` | `core-images/imageprompts.md` |
| `/product` | core-cinematic | `.claude/commands/product.md` | `core-cinematic/CLAUDE.md` |
| `/dna` | core-dna | `.claude/commands/dna.md` | `core-dna/CLAUDE.md` |
| `/carrossel` | core-carrossel | `.claude/commands/carrossel.md` | `core-carrossel/00-README.md` |
| `/social` | core-social (Instagram Agent) | `.claude/commands/social.md` | `core-social/CLAUDE.md` |
| `/desdobrar` | core-social (atalho do desdobramento) | `.claude/commands/desdobrar.md` | `core-social/.claude/skills/desdobrar/SKILL.md` |
| `/team` | core-team | `.claude/commands/team.md` | `core-team/.claude/commands/team.md` |
| `/motion` | core-motion | `.claude/commands/motion.md` | `core-motion/Motion.md` |
| `/entrevista` | core-entrevista | `.claude/commands/entrevista.md` | `.claude/skills/core-entrevista/` |
| `/instalar` | Skill-Factory | `.claude/skill-factory.md` | — |

Quando um comando for acionado, carregue o roteador correspondente e siga. Sem comando explícito, escolha pela intenção:

- imagem, prompt visual, Magnific → `/image`
- filme, vídeo de produto, campanha cinematográfica, anúncio de produto, vídeo cinematográfico → `/product`
- identidade de marca, DNA criativo, tom de voz, auditoria de marca → `/dna`
- carrossel de notícia, rotina diária com Notion → `/carrossel`
- qualquer coisa de Instagram: Reels, roteiro, gancho, legenda, carrossel de Instagram, stories, plano da semana, perfil, métricas, comentários, direct → `/social`
- adaptar uma pasta com texto e imagens para Feed, Stories e LinkedIn → `/desdobrar`
- time de agentes, campanha completa multiagente → `/team`
- motion graphics, Reel animado, legenda animada, beat-matching, render de vídeo em código → `/motion`
- personalizar o kit, preencher voz, marca, editorias ou gosto → `/entrevista`
- transformar os produtos em skills e usar em qualquer projeto → `/instalar`

## Uma dona por tarefa

| Tarefa | Dona |
|---|---|
| Roteiro de Reels | `ig-reels` (core-social) |
| Carrossel de Instagram | `ig-carrossel` (core-social) |
| Carrossel de notícia com Notion e rotina | `core-carrossel/` |
| Plano editorial de Instagram | `ig-semana` (core-social) |
| Roteiro de filme, comercial ou clipe | `core-cinematic/SCRIPT_AI_SYSTEM.md` |
| Anúncio vertical de produto a partir de foto | `core-cinematic/product-ad-cinema/SKILL.md` |

No core-team, os agentes Roteiro e Planejamento usam essas mesmas donas para Instagram.

## Regras gerais

- Português do Brasil. Mac e Windows: todo comando Unix precisa de alternativa Windows antes de virar treinamento.
- Toda geração visual usa **Magnific** (MCP) pelo pipe da skill `core-magnific`: etapa 1 só imagem sem texto, etapa 2 cards, no máximo 3 referências com um papel escrito cada, logo e wordmark por código (nunca por IA), retoque pontual de palavra errada, regerar só o que falhou. Modelo: o que o Space da pessoa define; sem Space, `images_models_list`.
- Antes de gerar: confirme formato, resolução, referências e pasta de saída, **simule o custo** (`simulate_cost`) e mostre o total. Toda geração gasta crédito e só roda com OK explícito da pessoa.
- **Personalização:** antes de produzir copy, imagem, roteiro ou vídeo, leia `~/.core/marca.md`, `~/.core/editorias.md`, `~/.core/gosto.md` e `~/.instagram-agent/voz.md` quando existirem. Autoridade: o pedido na conversa, depois gosto, marca, editorias, voz, depois os padrões do kit. Dado que falta vira `[PREENCHER: ...]`, nunca invenção. Se nenhum existir, ofereça `/entrevista` uma vez.
- Saídas: cada execução em `core-output/{skill}/{run_slug}/`, na pasta de onde a pessoa chamou, com prompts, parâmetros, logs e finais. Exceções: core-social escreve em `{pasta-de-entrada}/desdobramento/`; core-cinematic escreve em `core-cinematic/campaigns/{campanha}/`.
- Ao terminar, informe a pasta final e os arquivos gerados (não `.md`) em links clicáveis.
- Nada é publicado, postado, comentado ou enviado pela conta de ninguém. Os sistemas escrevem e geram; quem publica é a pessoa.
- Comando pago, externo ou que depende de credencial: confirme que a configuração existe antes.
- `CORE_HOME` é a raiz deste repositório. Onde um produto citar essa variável e ela não existir, use o caminho absoluto da raiz.
- Não misture sistemas: depois de rotear, siga as regras da pasta do produto. Exceção: qualquer produto que precise desdobrar uma pasta em Feed, Stories e LinkedIn chama `/desdobrar` como subfluxo.
