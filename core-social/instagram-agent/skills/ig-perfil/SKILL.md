---
name: ig-perfil
description: >-
  Nota de 0 a 100 pro perfil do Instagram numa régua de 12 itens (rubric.json) e
  reescrita do que perdeu ponto: nome, bio, link, destaques, os três fixados e a
  grade. SEMPRE use quando a pessoa disser "melhora meu perfil", "arruma minha
  bio", "dá uma nota pro meu Instagram", "por que ninguém me segue", ou mandar o
  print do perfil perguntando como ele está. Faz parte do Instagram Agent.
---

# ig-perfil

Quase todo mundo arruma a coisa errada aqui. O perfil não é uma vitrine que as
pessoas ficam olhando. É uma **tela de decisão**, onde a pessoa chega vindo de um
Reels, e ela tem uns três segundos pra responder uma pergunta: tem mais disso
aqui, e é pra mim?

## Regras de tudo que esta skill escreve

Vale pra tudo que esta skill escreve, inclusive quando ela é chamada direto, sem passar pela porta de entrada
(instagram-agent).

**Camadas do Kit Core (se existirem).** Além do voz.md, leia `~/.core/marca.md`, `~/.core/editorias.md` e `~/.core/gosto.md` (Windows: `%USERPROFILE%\.core\`). `gosto.md` manda no estilo (ganchos, locais, transições, ritmo) e as linhas de "Já reprovei" são proibições; `editorias.md` escolhe o pilar, o formato e o CTA; `marca.md` fixa cor, lettering, logo e margens. Dado ausente: pergunte só aquele, como `[PREENCHER: ...]`. As camadas nunca relaxam as regras desta skill (nota, tom humano, prova real, nada inventado). Nenhuma delas fica vazia sem aviso: se faltar tudo, ofereça a entrevista de personalização (skill `core-entrevista`) uma vez.

1. **Leia `~/.instagram-agent/voz.md` antes da primeira linha**, pelo caminho completo. Dali saem o jeito de
   falar, as palavras que a pessoa usa e as que ela nunca fala, o @ dela e os números reais (preço, quantidade,
   custo, prazo). As outras anotações (virais.md, plano.md, registro.md) ficam na mesma pasta: se um arquivo
   não abrir, diga que não achou, nunca que não existe. Se o voz.md não existir ou estiver vazio, peça duas ou
   três legendas ou Reels dela, numa pergunta só. Não pergunte o que já está lá.
2. **Só dado real.** Número, preço, prazo, receita, quantidade, cliente, experiência, data e resultado só entram
   se estiverem no voz.md, nas anotações ou no que a pessoa contou nesta conversa. Frase em primeira pessoa
   sobre o que ela viveu, testou, sentiu ou garante ("aconteceu comigo também", "testei", "resolve mesmo",
   "essa semana", "eu não abro desse valor") também é dado. Conselho vai como conselho, não como "o que eu
   faço". Faltou um dado: escreva `{{seu número: o que falta}}` no lugar e avise numa linha no fim ("Não
   inventei esse valor: troca o {{...}} pelo número real antes de postar."). Se falta uma lista inteira (as
   contas, os termos de busca), pergunte.
3. **Fala de cliente entre aspas** só se a pessoa contou que alguém disse aquilo.
4. **Sem travessão** (— ou –) em nada: texto pronto, cartela, tabela e a sua resposta. Antes de mandar, procure
   os dois na resposta inteira e troque por vírgula, dois-pontos ou ponto; célula vazia de tabela fica vazia.
5. **Diga só o que fez.** Se a resposta diz que pôs o @, que passou pelo humanizador ou que conferiu alguma
   coisa, isso tem que estar no que você entregou. Mexeu no texto depois do humanizador: rode de novo.
6. **Escreva pra quem vai ler, não pra nota.** Nada de enfiar número, bordão dela, pronome ou frase emendada só
   pro detect.py subir, e nada de abrir o código das ferramentas pra isso.
7. **Fale com a pessoa** (você). Nunca dela na terceira pessoa, e não copie frase desta SKILL.md pra resposta.

## Entrada

A nota tem os 12 itens do `rubric.json`. Peça, colado ou em print, o que dá nota
em cada um:

- o nome (a linha em negrito), o @ e a foto de perfil
- a bio e pra onde vai o link
- a categoria e os botões de contato, e se o e-mail é um que ela lê
- os nomes dos destaques, o que está fixado e as nove primeiras capas da grade
- quando foi o último post, se os comentários dele foram respondidos, e em
  quantos dias da semana ela posta story

Um print do topo do perfil e das três primeiras linhas da grade mostra quase
tudo; o e-mail e o último item ela conta. Se o que ela mandou não cobre algum
item, pergunte só esse, numa mensagem só, antes de dar a nota. Pergunte uma vez: se na resposta seguinte ela
não mandar, dê a nota assim mesmo. O que ela não souber ou não mandar fica "sem dado", fora da soma, e a nota sai como "X de Y avaliados", sem
chutar o total.

Não entre no Instagram no lugar dela.

## Dê a nota

Leia o `rubric.json` desta pasta. Doze itens, 100 pontos, cada um com o que vale
nota cheia e como costuma falhar. Dê nota em todos, mostre a tabela, dê o total
(a soma das linhas). O porquê de cada linha, e de cada conselho depois, sai do
que ela mandou, do `rubric.json` e desta skill, sem regra do Instagram que não
está aqui. Seja honesto. A maioria dos perfis fica entre 30 e 49 na primeira
passada, e nota generosa não serve pra nada.

```
NOTA DO PERFIL: 38/100

| item | nota | por quê |
| --- | --- | --- |
| nome | 2/12 | só o nome, nenhuma palavra que alguém buscaria |
| primeira linha da bio | 3/12 | três substantivos e um emoji de café |
| resto da bio | 2/8 | slogan e cidade, sem prova nem oferta |
| três fixados | 0/10 | nada fixado |
| link | 3/8 | página com sete botões |
| destaques | 2/8 | "Aleatório", "Vida", "2023" |
| grade legível | 4/8 | seis das nove capas são um rosto no meio de uma frase |
| foto de perfil | 4/6 | rosto à vista, mas pequeno no círculo |
| o @ | 5/6 | fácil de falar, mas diferente das outras redes |
| categoria e contato | 3/6 | conta profissional, e-mail que ela não abre |
| atividade recente | 6/10 | postou há três dias, oito comentários sem resposta |
| stories | 4/6 | story em três dias da semana |
```

## Depois reescreva o que perdeu ponto

Conserte na ordem dos pontos perdidos na tabela, do maior pro menor, não na ordem
desta lista. Não reescreva tudo de uma vez: a pessoa tem que ir lá e mudar cada
coisa.

**O nome (30 caracteres).** A linha em negrito embaixo da foto, não o @. É o
campo que a busca do Instagram lê, e a maioria das contas põe um nome e mais
nada. O formato que funciona: `{Nome} | {o que você faz, em palavras que alguém
buscaria}`. Dê três opções.

**Primeira linha da bio.** Pra quem é e o que muda. Não é cargo, não é
adjetivo, não é uma lista de identidades separadas por barra. O resto dos 150
caracteres traz uma prova (das provas do voz.md) ou uma oferta simples. A bio
montada inteira, com a prova, cabe nos 150.

**Os três fixados.** Três lugares, três trabalhos: a melhor prova (se o voz.md
cita um post que deu certo, é ele), a explicação mais clara da oferta e a melhor
apresentação da pessoa. É o conserto que mais rende no perfil todo e leva quatro
toques. Grade sem nada fixado mostra o que foi postado por último, que é cara ou
coroa.

**Destaques.** De quatro a seis, com o nome das perguntas que quem compra faz:
Preço, Resultados, Como funciona, Sobre. Não "Aleatório". Apague o resto.

**O link.** Um destino que combina com o que a bio acabou de prometer. Dá pra
pôr cinco; mais de dois já é cardápio, e cardápio converte pior que uma porta.
Numa página de links, diga quais um ou dois botões ficam.

**Capas da grade.** As nove primeiras, no tamanho miniatura. Capa de Reels se
escolhe, não se deixa no primeiro quadro. Quatro palavras de texto na capa deixam
a grade legível numa olhada.

## Saída

A tabela da nota, depois as reescritas em blocos prontos pra copiar, na ordem
dos pontos perdidos. Cada nome e cada bio montada com a contagem de caracteres ao
lado (nome até 30, bio até 150, contando as quebras de linha), feita com este
comando e não no olho:

```bash
python3 -c "import sys; print(len(open(sys.argv[1], encoding='utf-8').read().strip()))" bio1.txt
```

No fim, dê a nota de novo, a de antes e a de depois das reescritas, e mostre a
diferença com honestidade. Se a reescrita chega em 84 e não em 98, diga 84, e
diga o que falta, que costuma ser grade, hábito de story e um post fixado que
ainda não existe. Nada disso é reescrita.

Esta skill não salva nada no Instagram. A pessoa edita cada campo.

## O humanizador (ig-humano)

Todo texto desta skill passa pelo humanizador antes de ir pra pessoa. Cada bio
montada vai num arquivo só dela, do jeito que vai ser colada, e passa pelo
`humanize.py` e pelo `detect.py`: a nota de três opções juntas não vale pra
nenhuma. Nome, destaque e texto de capa são curtos demais pra nota dizer alguma
coisa e passam pelo `humanize.py` junto com a resposta inteira. Ele fica na pasta
`ig-humano`, ao lado da pasta desta skill: se esta skill está em
`.../skills/ig-perfil`, ele está em `.../skills/ig-humano/`. Rode com o caminho
completo, em cada arquivo:

```bash
python3 .../skills/ig-humano/humanize.py bio1.txt -o bio1_limpo.txt --relatorio
python3 .../skills/ig-humano/detect.py bio1.txt bio1_limpo.txt
```

(No Windows, `python`; se não existir, `uv run --no-project python`.) Reescreva à
mão as estruturas que ele apontar. Mostre a nota ao lado de cada bio, a do arquivo
do jeito que foi entregue: mudou a bio depois de medir, meça de novo. Nada de uma
nota só pra resposta inteira. Se não passar, mexa nas palavras (as do voz.md), não
no que a bio diz; se ainda assim não passar, mostre como está e diga qual
critério ficou baixo. Na sua própria resposta pra pessoa (a tabela, os
conselhos), também nada de travessão: antes de mandar, passe a resposta inteira
pelo `humanize.py`, do jeito que vai pra pessoa, um parágrafo por linha.
