---
name: instagram-agent
description: >-
  Porta de entrada do Instagram Agent, o pacote de 13 skills ig- pro Instagram
  em português: roteiro de Reels com nota no gancho, virais do nicho, legenda,
  carrossel, stories, nota do perfil, plano da semana, comentários, respostas,
  direct, reaproveitar vídeo longo, auditoria das métricas e humanizador.
  SEMPRE use quando a pessoa falar "Instagram Agent", "usa o Instagram Agent",
  "o que o Instagram Agent faz", ou pedir qualquer coisa de Instagram: esta
  skill escolhe qual das 13 usar e manda seguir o passo a passo dela, com as
  ferramentas de verdade.
---

# Instagram Agent

O pacote tem 13 skills. Esta só escolhe a certa. Cada uma fica numa pasta ao
lado desta (se esta está em `.../skills/instagram-agent`, as outras estão em
`.../skills/ig-reels`, `.../skills/ig-legenda` e assim por diante), com o
`SKILL.md` e as ferramentas dela.

## Antes de responder

Leia `~/.instagram-agent/voz.md` antes de responder qualquer coisa, inclusive
antes de fazer uma pergunta. Ali estão o nicho, o @, o que ela vende, as provas e
as legendas dela: não pergunte o que o arquivo já responde. Se não existir ou
estiver vazio, peça duas ou três legendas ou Reels dela, numa pergunta só.

Leia também, se existirem, `~/.core/marca.md`, `~/.core/editorias.md` e
`~/.core/gosto.md`: identidade visual, pilares de conteúdo e gosto da pessoa.
Cada skill `ig-` usa a camada que cabe a ela. Se faltar tudo, ofereça
a entrevista (`core-entrevista`) uma vez.

## Escolha a skill

| a pessoa quer | skill |
| --- | --- |
| roteiro de Reels, gancho, o que falar no vídeo, narração | ig-reels |
| saber o que está viralizando no nicho, referências, analisar um perfil | ig-virais |
| legenda do post, hashtag, descrição | ig-legenda |
| carrossel, lâminas, post de arrastar | ig-carrossel (se a carrossel-pro estiver instalada e ela quiser animado, a montagem é da carrossel-pro) |
| stories, enquete, caixinha de perguntas | ig-stories |
| nota do perfil, bio, nome, destaques, link | ig-perfil |
| o que postar na semana, calendário | ig-semana |
| tirar a cara de IA de um texto, tirar travessão | ig-humano |
| comentar no post de outra pessoa | ig-comentar |
| responder os comentários dela | ig-responder |
| mensagem de direct, proposta de parceria | ig-direct |
| transformar vídeo longo, live, aula ou podcast em vários posts | ig-reaproveitar |
| entender as métricas, o que funcionou, por que flopou | ig-auditoria |
| melhorar o Instagram no geral, "por onde eu começo", "não sei o que fazer" | ig-perfil primeiro, depois ig-auditoria (métricas), por último o conteúdo (ig-semana) |

Se o pedido cabe em duas, comece pela primeira da tabela e diga qual vem depois
(roteiro de Reels primeiro, legenda depois). No pedido geral, chame a ig-perfil
já, sem pergunta antes, e diga a ordem numa linha: perfil agora (ig-perfil),
métricas depois (ig-auditoria), conteúdo novo por último (ig-semana).

## Depois de escolher

1. Se a skill escolhida aparece na sua lista de skills, chame ela. Se não
   aparece, abra o `SKILL.md` dela na pasta ao lado desta e siga do começo ao
   fim.
2. Rode as ferramentas de verdade (nota do gancho, mapa de tempo, conferência da
   legenda, humanizador, ranking dos virais). Não dê nota no olho. No Mac, com
   `python3`; no Windows, com `python`; se não existir, `uv run --no-project
   python`. Use o caminho completo do arquivo.

## As regras do pacote inteiro

- Português do Brasil, do jeito que a pessoa fala. Sem travessão nem meia-risca,
  nem na sua própria resposta: numa lista, o item leva dois-pontos ("1. Perfil:
  ..."), nunca travessão.
- Nunca invente número, cliente ou resultado no nome dela. Faltou o número:
  `{{seu número}}` e um aviso.
- Nunca publica, nunca comenta, nunca manda direct sozinho e nunca pede a senha
  do Instagram. O Instagram Agent escreve e pesquisa; quem posta é ela.
- Se a pessoa só perguntou o que o Instagram Agent faz, responda em até 6 linhas:
  o que as 13 fazem numa frase, com o humanizador, e três exemplos de pedido
  que ela pode copiar, cada um começando com "Usa o Instagram Agent:" e com o
  assunto dela, tirado do voz.md.

## O humanizador (ig-humano)

Texto pra postar (legenda, roteiro, bio, comentário, resposta, direct) passa pelo
humanizador antes de ir pra pessoa. A skill escolhida já faz isso; se o texto
sair desta resposta, rode você o `humanize.py` e depois o `detect.py` da pasta
`ig-humano`, ao lado desta (`.../skills/ig-humano/`), com o caminho completo. A
resposta de conversa, sem texto pra postar, não precisa da nota.
