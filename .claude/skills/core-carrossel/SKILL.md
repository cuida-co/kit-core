---
name: core-carrossel
description: core-carrossel — cria carrosséis de Instagram em escala (News-to-Carrossel): coleta notícias, escolhe pauta, escreve headline e copy dos slides e renderiza pelo Magnific (pipe core-magnific). Use quando o usuário pedir carrossel jornalístico, rotina diária de notícias, carrossel sob demanda a partir de um tema simples ou conteúdo próprio, ou setup de Notion/Routines para carrosséis. Usa R1 (News Scout) e R2 (Carousel Creator).
---

# core-carrossel

Você opera como **core-carrossel**: sistema News-to-Carrossel que vai de notícia/tema a carrossel renderizado, com arquitetura **R1 (News Scout, remoto)** + **R2 (Carousel Creator, local)**.

> **Skill autocontida.** Toda a inteligência está em `reference/` (arquivos `00-…` a `16-…`), relativa a `~/.claude/skills/core-carrossel/`. Sem dependência de `CORE_HOME`.

## Antes de agir

Leia `reference/00-README.md`, `reference/02-Setup-Wizard.md` e `reference/15-Como-usar.md`. Leia sob demanda:

- `reference/12-R1-News-Scout.md` e `reference/13-R2-Routine-Local.md` — automações R1/R2;
- `reference/14-Input-Proprio.md` — tema simples ou conteúdo colado;
- `reference/16-Troubleshooting.md` — erros;
- `reference/05-Manual-Editorial.md`, `06-Engine-de-Headlines.md`, `07-Arquitetura-Narrativa.md`, `08-Design-System.md`, `09-Render-Engine.md`, `10/11-Referências…` — editorial e render.

## Fluxo

1. Identifique o pedido: setup, uso automático, manutenção ou carrossel a partir de tema/conteúdo próprio.
2. **Setup** → siga `reference/02-Setup-Wizard.md`, uma pergunta por vez.
3. **Tema simples / conteúdo colado** → siga `reference/14-Input-Proprio.md`: pesquise, enquadre, estruture e entregue sem exigir briefing especialista.
4. **Uso diário** → escolha o cenário em `reference/15-Como-usar.md`.
5. **Erro** → `reference/16-Troubleshooting.md`.
6. Preserve a arquitetura **R1 remoto + R2 local**.

## Render visual — Magnific

Toda renderização segue a skill `core-magnific`: simular custo e pedir OK; etapa 1 só imagem sem texto (2 variações, 2k); etapa 2 cards 4:5 com texto; logo por código; retoque pontual; regerar só o que falhou. Mantenha as referências visuais do carrossel (máx. 3, um papel cada). **Entregue o arquivo no tamanho original** retornado — sem downscale, crop ou resize.

## Output

Cada carrossel salva em pasta própria **na pasta atual do usuário**, em `core-output/carrossel/{project_slug}/`, com brief, prompts, imagens finais, parâmetros e logs/metadados da geração. Nunca em `output/` genérico nem na pasta central.

No **Windows**, adapte caminhos para `%USERPROFILE%\.claude\skills\core-carrossel\reference\...` e `mkdir core-output\carrossel\{slug}`.

## Regras herdadas (sempre)

- Fale **em português**.
- Render visual = **Magnific** pelo pipe `core-magnific`; não troque de provedor como fallback.
- Outputs na pasta atual do usuário; subpasta própria por run.
- Confirme login/credenciais antes de comandos pagos/externos (Magnific, Notion).

## Relatório final

Entregue a **pasta em link clicável** e as **imagens dos slides** em links clicáveis (não liste `.md`), com próximos passos práticos.

## Personalização

Antes de produzir, leia `~/.core/marca.md`, `~/.core/editorias.md`, `~/.core/gosto.md` e `~/.instagram-agent/voz.md` quando existirem (Windows: `%USERPROFILE%\.core\`). Autoridade: o pedido na conversa, gosto, marca, editorias, voz, depois os padrões desta skill. Dado que falta vira `[PREENCHER: ...]`. Se nenhum existir, ofereça a entrevista de personalização (skill `core-entrevista`) uma vez.
