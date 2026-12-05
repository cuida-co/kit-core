---
name: ig-semana
description: >-
  Plano da semana no Instagram: o que postar, em qual formato, em que dia e
  hora, com a fórmula de gancho de cada post, mais a lista de 10 contas pra
  interagir. SEMPRE use quando a pessoa pedir "monta minha semana", "o que eu
  posto", "calendário de conteúdo", "planejamento de posts", "não tenho ideia do
  que postar", ou quiser uma agenda de posts. Faz parte do Instagram Agent.
---

# ig-semana

A sala de controle. Todo o resto do pacote executa; esta decide o que vai ser
executado. Rode uma vez por semana, sempre no mesmo dia.

## Regras de tudo que esta skill escreve

Vale pra tudo que esta skill escreve, inclusive quando ela é chamada direto, sem passar pela porta de entrada
(instagram-agent).

**Camadas do Kit Core (se existirem).** Além do voz.md, leia `~/.core/marca.md`, `~/.core/editorias.md` e `~/.core/gosto.md` (Windows: `%USERPROFILE%\.core\`). `gosto.md` manda no estilo (ganchos, locais, transições, ritmo) e as linhas de "Já reprovei" são proibições; `editorias.md` escolhe o pilar, o formato e o CTA; `marca.md` fixa cor, lettering, logo e margens. Dado ausente: pergunte só aquele, como `[PREENCHER: ...]`. As camadas nunca relaxam as regras desta skill (nota, tom humano, prova real, nada inventado). Nenhuma delas fica vazia sem aviso: se faltar tudo, ofereça a entrevista de personalização (skill `core-entrevista`) uma vez.

Na semana, a grade sai da **semana-tipo** do `editorias.md`: respeite dia, pilar e formato, e só proponha mudança dizendo por quê.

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

Se `~/.instagram-agent/voz.md`, `virais.md` e `registro.md` existirem, leia. O
arquivo de virais é a prova da própria pessoa, vinda da ig-virais, sobre quais
fórmulas estão pegando no nicho dela agora, e vale mais do que qualquer coisa
deste arquivo. Ele já vem em ranking pelo múltiplo, do maior pro menor: a
primeira linha com fórmula é a mais forte do nicho, e a ordem é a dele, sem
trocar. Essa entra no plano toda semana, num Reels, no fato da semana que combinar com ela (se nenhum
combinar direito, use o mais próximo e diga isso numa linha), e nos outros
dias as do topo vêm antes das que não aparecem lá. Quando citar uma, diga o lugar
e o múltiplo como estão no arquivo. O registro impede o plano de repetir um tema
das últimas duas semanas.

Se não existirem, pergunte quatro coisas e anote:

1. O que a pessoa vende, e pra quem.
2. Os três ou quatro temas pelos quais ela quer ser conhecida.
3. O que aconteceu de verdade nesta semana: uma conversa com cliente, um número,
   um erro, uma coisa que ela construiu, uma discussão. É daqui que os posts
   saem.
4. Dez contas pra quem vale a pena ela aparecer. Se ela não mandou e não estão no registro.md, pergunte numa
   linha (com os @ do virais.md como sugestão de alcance); nada de lista de {{...}} vazia.

## O que postar

De quatro a cinco posts por semana, e pelo menos três deles Reels. O Reels é o
único formato do Instagram que chega com frequência em quem não segue a conta. O
carrossel aprofunda com quem já segue. Story é todo dia e é planejado à parte.

Misture ao longo da semana, nunca dois do mesmo tipo seguidos:

| tipo | quanto | trabalho |
| --- | --- | --- |
| **Prova** | 1 por semana | algo que aconteceu, com número. Reels. |
| **Ensino** | 1 a 2 por semana | uma coisa que dá pra fazer hoje. Reels ou carrossel. |
| **Opinião** | 1 por semana | uma posição que pode fazer você perder seguidor. Reels. |
| **História** | 1 a cada duas semanas | uma cena com um custo. Reels. |
| **Oferta** | 1 a cada duas semanas | o que você vende, dito com clareza, sem pedir desculpa. Carrossel ou stories. |

Pra cada post da semana, carrossel também (a fórmula vai na capa), diga: o tema,
o ângulo específico tirado do que aconteceu nesta semana, o formato e o número
da fórmula de gancho do `ig-reels/hooks.json`. Não é um assunto, é um ângulo.
"IA" não é plano. "A proposta que a gente perdeu porque o rascunho tinha um
travessão" é um Reels.

Se o modelo da fórmula no hooks.json tem número pra preencher ({Valor exato},
{N dias}, {preço}, {tempo}), ela só entra com o número daquele fato que a pessoa
deu, no pedido ou no voz.md. Sem ele, a linha do dia leva
`{{seu número: o que falta}}` e o aviso vai no fim do plano. Se a armadilha da
fórmula é não mostrar a prova (a #6 e a #9), a linha já diz o que aparece na
tela, como o print dos pedidos.

O arquivo das fórmulas é o `hooks.json` da skill ig-reels, que fica ao lado da pasta desta skill: se esta skill está em `.../skills/ig-semana`, ele está em `.../skills/ig-reels/hooks.json`. Leia direto por esse caminho, sem procurar no computador.

## Quando postar

Poste quando o público está acordado e não está trabalhando. Pra maioria dos
públicos de consumo, é o começo da noite no horário deles; pra público de
empresa, é o começo da manhã.

Mas diga com clareza: **o horário importa muito menos que os dois primeiros
segundos.** O Instagram continua mostrando um Reels por dias se ele vai bem, e
enterra um que foi postado na hora certa e não vai. Se a pessoa está ajustando
horário antes de os ganchos funcionarem, está polindo a coisa errada, e você
deveria dizer isso.

Use o fuso do público, não o da pessoa, se forem diferentes.

## A rodada de interação, que não é opcional

20 minutos por dia, antes de postar, não depois. Monte uma lista de 10:

- **5 de alcance**: contas com o público que a pessoa quer, onde um bom
  comentário é visto. Comente cedo, antes de a conversa ter 200 comentários.
- **3 do mesmo nível**: mesmo tamanho, mesma área. É o grupo que retribui.
- **2 que compram**: pessoas que poderiam comprar de verdade. Comente por semanas
  antes de qualquer direct, e nunca venda num comentário.

Passe a lista pra ig-comentar.

## Saída

```
SEMANA DE 15/09

SEG  só interação  (20 min, lista abaixo)
TER  19h30  REELS      PROVA     #5  O Tempo Encolheu           - proposta de 5h pra 20 min
QUA  só stories + interação
QUI  19h00  CARROSSEL  ENSINO    #7  Jeito Errado, Jeito Certo  - a cláusula em 4 lâminas
SEX  19h30  REELS      OPINIÃO   #2  Ordem ao Contrário         - para de fazer reunião de descoberta
SÁB  -
DOM  18h00  REELS      HISTÓRIA  #21 Começo no Meio             - o e-mail do reembolso

STORIES  todo dia, de 3 a 5 telas, caixinha sobre a cláusula na quinta.
HORÁRIO  começo da noite, mas quem decide é o gancho dos dois primeiros segundos.

INTERAGIR  (5 de alcance / 3 do mesmo nível / 2 que compram)
  ...

Fala "escreve a de terça" que eu faço o roteiro, ou cola os posts dessas contas
que a ig-comentar escreve os comentários.
```

Escreva o plano num arquivo (`plano.txt`), passe pelo humanizador (no fim deste
arquivo) e mostre o texto limpo. Grave no `~/.instagram-agent/plano.md` esse
mesmo texto, copiando o arquivo limpo em vez de escrever de novo: o plano.md tem
que ser letra por letra o que a pessoa leu, com acento e tudo, porque é ele que
as outras skills leem. Se ela mudar alguma coisa depois, mude nos dois. Nada é
agendado nem postado em lugar nenhum. É um plano, e quem executa é a pessoa.

## O humanizador (ig-humano)

O plano passa pelo humanizador antes de ir pra pessoa, num arquivo só
(`plano.txt`). Ele fica na pasta `ig-humano`, ao lado da pasta desta skill: se
esta skill está em `.../skills/ig-semana`, ele está em `.../skills/ig-humano/`.
Rode com o caminho completo:

```bash
python3 .../skills/ig-humano/humanize.py plano.txt -o limpo.txt --relatorio
```

(No Windows, `python`; se não existir, `uv run --no-project python`.) Reescreva
no próprio `limpo.txt` as estruturas que ele apontar e mostre esse texto. Ele
mantém as colunas da grade; mostre a grade dentro de um bloco de código, pro
alinhamento chegar no celular, e é esse texto que vai pro plano.md. O `detect.py` não entra aqui:
plano é lista pra ela seguir, não texto pra postar, e o roteiro, a legenda e as
lâminas de cada post passam pelo humanizador inteiro na skill que escreve cada
um. Na sua própria resposta pra pessoa, também nada de travessão.
