---
name: ig-humano
description: >-
  Tira a cara de IA de qualquer texto com o humanize.py (travessão, mais de 230
  chavões de IA em português, caracteres invisíveis) e dá a nota no painel de
  cinco critérios do detect.py. SEMPRE use quando a pessoa disser "humaniza",
  "isso tá com cara de IA", "tira os travessões", "tira os chavões", "isso
  parece ChatGPT", e também antes de mostrar pra pessoa qualquer legenda,
  roteiro, comentário, resposta ou direct escrito pelas outras skills ig-. Faz
  parte do Instagram Agent.
---

# ig-humano

Duas ferramentas ficam nesta pasta e as duas rodam de verdade. Use as duas. Não
faça isso no olho.

```bash
python3 .../ig-humano/humanize.py rascunho.txt --relatorio   # limpa e mostra o que mudou
python3 .../ig-humano/detect.py rascunho.txt                 # nota nos cinco critérios
python3 .../ig-humano/detect.py antes.txt depois.txt         # prova a diferença
```

Como rodar: os arquivos ficam na pasta desta skill; chame com o caminho completo
deles. No Mac, `python3`; no Windows, `python`. Se o comando não existir, use
`uv run --no-project python` no lugar. Nada sai do computador.

As duas leem o `slop.json`: mais de 230 palavras e frases de chavão em português
com troca simples (respeitando gênero e número), 18 tipos de caractere
invisível, as trocas de tipografia e 17 estruturas. O último bloco é só do
Instagram: o vocabulário que só aparece em legenda e narração. O arquivo é pra
ser editado. Se a pessoa usa sempre uma palavra que o léxico tira, tire ela do
arquivo.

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

## Por que isso pesa mais no Instagram do que parece

Legenda é curta e roteiro é falado em voz alta. Uma frase com cara de texto
escrito numa legenda de 600 caracteres é uma parte maior do texto do que a mesma
frase num artigo, e uma narração que ninguém falaria naturalmente fica óbvia no
primeiro take. A pista aqui não é um detector marcando o post. É alguém passando
reto por uma coisa que parece de marca, ou a criadora tropeçando no próprio
roteiro.

## O que é consertado sozinho

**1. Caracteres invisíveis.** Espaços e juntores de largura zero, juntor de
palavra, hífen invisível, BOM, caracteres de etiqueta, separadores invisíveis,
espaços sem quebra e estreitos. Teclado não produz isso. Eles sobrevivem ao
copiar e colar, são invisíveis em qualquer editor e são a coisa mais mecânica do
texto gerado. O `humanize.py` apaga todos, inclusive qualquer caractere de
formatação que ele não conheça pelo nome.

**2. Tipografia.** Travessão vira vírgula (no começo da linha, vira hífen de
lista), meia-risca vira hífen (solta entre duas palavras, vira vírgula), aspas
curvas viram retas, reticências de um caractere viram três pontos. O travessão é
o que mais importa: ele vira vírgula e depois a pontuação dobrada e os pontos
órfãos que sobram são limpos. Antes de valor em dinheiro o traço é conta: vira
"menos" ("menos R$ 76,80", MENOS em linha toda em maiúscula) ou "a" entre dois
valores ("R$ 10 a R$ 20"). Se o traço era só uma pausa antes do valor, troque o
"menos" por dois-pontos à mão.

**3. Os chavões.** "vale ressaltar que", "no mundo atual", "desempenha um papel
fundamental", "potencializar", "alavancar", "jornada", "virada de chave",
"divisor de águas", "além disso", "em suma", mais o bloco do Instagram: "para de
rolar a tela", "neste vídeo", "segue pra mais dicas", "marca alguém que precisa
ver isso", "deixa seu like". Cada um vira uma palavra simples ou é apagado, com a
maiúscula mantida e sem mexer em link.

## O que NÃO é consertado sozinho

As estruturas são **apontadas, não reescritas**, porque mudar o formato de uma
frase pede julgamento:

- "Não é só X, é Y" e "não só X, mas também Y"
- "Não é sobre X. É sobre Y."
- Trincas (três itens em fila)
- Pergunta de uma palavra numa linha sozinha: "O resultado?"
- A enrolação de vídeo: "neste vídeo eu vou te mostrar"
- Lista com emoji no lugar do marcador
- Três ou mais palavras gritadas em seguida
- Muro de hashtag
- Isca no automático: "segue pra mais", "marca alguém que", "dá dois toques"
- "O algoritmo ama"

Essa lista é trabalho seu. Reescreva cada linha apontada à mão, mantendo o
sentido, e rode o `detect.py` de novo. É essa parte que mais mexe na nota, e é a
parte que um script não faz.

## Os cinco critérios

O `detect.py` dá nota de 0 a 100 pra cinco sinais. Quanto maior, mais humano:

| critério | o que mede | cara de máquina |
| --- | --- | --- |
| RITMO | variação do tamanho das frases | toda frase do mesmo tamanho |
| CONCRETO | números, nomes, coisas concretas a cada 100 palavras (um `{{seu número: ...}}` marcado conta) | substantivo abstrato, nenhum número |
| CHAVÕES | chavões do léxico a cada 100 palavras | vocabulário de banco de frases |
| DIGITAL | invisíveis, travessões e meias-riscas, aspas curvas a cada mil caracteres | tipografia perfeita demais |
| VOZ | marcas do português falado (pra, tá, né, a gente), pessoa, estruturas | nada de fala, revelações montadas |

O veredito pesa a média em 60% e o **critério mais fraco** em 40%, porque um
sinal só já basta. PASSOU precisa de 70 ou mais, com nenhum critério abaixo de
55; de 50 pra cima sem isso é REVISAR, e abaixo de 50 é CARA DE IA. Texto curto
não é julgado em tudo: com menos de 6 frases o RITMO não conta, com menos de 4
frases ou 25 palavras o CONCRETO também não, e com menos de 25 palavras a VOZ
também não. Link e @ não contam como palavra; número por extenso ("quatro horas")
conta como concreto. Roteiro, cartela, lâmina, tela de story e lista de ganchos
(uma ideia por linha) rodam com `--telas`: o RITMO não conta, porque o tempo disso
quem mede é o `beats.py`. Nesses casos o painel mostra `(não conta)`, diz que a
nota fala só de marca de máquina (não de voz nem de verdade) e o veredito sai dos
outros critérios. Quando o mais fraco é CONCRETO, o painel avisa que é só com dado
real.

## Diga isso com honestidade

São cinco regras simples, no estilo dos sinais em que os detectores públicos
reparam. Rodam inteiras no computador da pessoa e nada é enviado. **Não** são o
GPTZero, o Originality, o Copyleaks, o Winston ou o Turnitin, não chamam esses
serviços e não prometem o veredito deles. Consertar o que elas medem costuma
mexer nesses números, porque medem as mesmas coisas por baixo. Essa é a
afirmação. Não faça uma maior no nome da pessoa, e não diga pra ninguém que o
texto é indetectável.

## Ordem das coisas

1. `humanize.py rascunho.txt -o limpo.txt --relatorio`
2. Leia as estruturas apontadas. Reescreva essas linhas você mesmo. Quando o
   texto precisa de concreto, use os dados reais do voz.md (preço, tamanho,
   prazo, como encomendar). E tire as palavras que o voz.md diz que ela nunca
   fala, mesmo que o relatório não aponte.
3. `detect.py rascunho.txt limpo.txt` pra mostrar o antes e o depois.
4. Se o veredito não for PASSOU, conserte o critério mais fraco que a saída
   apontar só com o que é verdade: dado real da pessoa (voz.md, o que ela contou
   nesta conversa) ou `{{seu número: o que falta}}`. Rode de novo. Duas rodadas é
   normal. Cinco quer dizer que o rascunho foi escrito por fórmula, e o conserto
   é outro rascunho, não mais rodadas. Texto natural e verdadeiro em REVISAR é
   melhor que texto inventado em PASSOU: se pra subir teria que inventar ou
   piorar a frase, pare e mostre como está, dizendo qual critério ficou baixo.
5. Escreva pra quem vai ler, não pro detector. Não abra nem procure no código do
   `detect.py` ou do `humanize.py` (nada de Read, grep ou cat neles) pra ver como
   a nota é contada, e não mexa no `slop.json` pra ela subir. Maiúscula onde não
   leva, frase emendada ou esticada e número enfiado só pra nota subir são
   escrever pro detector.
6. Mostre pra pessoa o texto limpo e a nota. Nunca a nota sozinha.

## O humanizador (ig-humano)

Esta skill é o próprio humanizador: o texto que ela mostra já saiu das duas
ferramentas e da sua reescrita das estruturas. A resposta em volta dele (o que
mudou, a nota) vai em português do Brasil, simples, e também sem travessão.
