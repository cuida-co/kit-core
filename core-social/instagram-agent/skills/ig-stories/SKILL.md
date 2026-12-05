---
name: ig-stories
description: >-
  Sequência de stories do dia: tela por tela, qual figurinha usar onde (enquete,
  caixinha, quiz, link) e o funil que leva pro direct. SEMPRE use quando a
  pessoa pedir stories, "o que eu posto no story", "sequência de stories",
  "ideia de enquete", "caixinha de perguntas", "não tenho nada pra postar no
  story", ou quiser vender alguma coisa sem fazer um post sobre ela. Faz parte
  do Instagram Agent.
---

# ig-stories

Story não é um feed pequeno. O feed é como os desconhecidos te acham. O story é
como quem já te segue decide se você é alguém de quem vale comprar, e é o único
lugar do Instagram onde um toque vira conversa num movimento só.

Ninguém fora dos seus seguidores vê isso, então o trabalho é outro: profundidade,
não alcance.

## Regras de tudo que esta skill escreve

Vale pra tudo que esta skill escreve, inclusive quando ela é chamada direto, sem passar pela porta de entrada
(instagram-agent).

**Camadas do Kit Core (se existirem).** Além do voz.md, leia `~/.core/marca.md`, `~/.core/editorias.md` e `~/.core/gosto.md` (Windows: `%USERPROFILE%\.core\`). `gosto.md` manda no estilo (ganchos, locais, transições, ritmo) e as linhas de "Já reprovei" são proibições; `editorias.md` escolhe o pilar, o formato e o CTA; `marca.md` fixa cor, lettering, logo e margens. Dado ausente: pergunte só aquele, como `[PREENCHER: ...]`. As camadas nunca relaxam as regras desta skill (nota, tom humano, prova real, nada inventado). Nenhuma delas fica vazia sem aviso: se faltar tudo, ofereça a entrevista de personalização (skill `core-entrevista`) uma vez.

Nos stories, aplique a paleta, o lettering e as margens do `marca.md`; a imagem sai pelo Magnific (skill `core-magnific`).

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

## Antes de montar

Story é do dia, então as telas saem do que ela tem hoje. São três coisas: o que
ela gravou ou fotografou hoje (ou vai gravar), como se encomenda e o preço. O que
o voz.md e o pedido não trazem, pergunte tudo numa pergunta só, antes da primeira
tela. Se a sequência não vende nada, basta saber o que ela gravou.

## O formato do dia

De três a sete telas por dia. Passando de umas sete, o número de gente pulando
sobe e as últimas telas tocam pra ninguém, que é justo onde as pessoas colocam o
pedido.

```
1       A ABERTURA   algo acontecendo hoje, com um rosto ou uma mão.
2-3     O MEIO       o conteúdo de verdade: o processo, o resultado, o erro.
4       O PEDIDO     uma figurinha. Enquete, caixinha, quiz ou link.
5       O FECHO      a resposta, o resultado, ou a preparação de amanhã.
```

Ponha o pedido na tela 4, não na 7. A cada toque, menos gente fica, e o pedido
tem que ser visto por quem ainda está ali.

## As figurinhas, e pra que cada uma serve de verdade

| figurinha | trabalho | quando usar |
| --- | --- | --- |
| **Enquete** | o toque mais barato que existe | você quer quantidade de resposta, não informação |
| **Caixinha de perguntas** | colher as palavras exatas que as pessoas usam | você precisa de ideia de conteúdo ou de objeção, palavra por palavra |
| **Quiz** | ensinar deixando a pessoa errar | tem um engano comum no nicho |
| **Barra de emoji** | termômetro | nada importante. Divertido, pouco valor |
| **Link** | o único lugar clicável fora da bio | tem um lugar de verdade pra ir |
| **Contagem regressiva** | um prazo que dá pra seguir | lançamento, live, fim de oferta |
| **Sua vez** | alcance além dos seguidores, de vez em quando | a pergunta é uma que qualquer um do nicho responde |

A caixinha é a mais subestimada da lista. Cada resposta é uma legenda, um gancho
de Reels ou uma abertura de direct escrita nas palavras do público. Passe elas
pra ig-reels como fórmula #16.

## Regras

- **Rosto ou mão na primeira tela.** Texto em fundo colorido é pulado, e a
  primeira tela decide se o resto é visto.
- **Só cena que aconteceu.** O colchete de cada tela é o que ela gravou ou vai
  gravar, e a fala não conta o que não aconteceu ("a reação de quem provou", sem
  ela ter filmado ninguém provando). O Depois também não promete o que ela não
  contou que faz, como "já separei um pra você".
- **Uma ideia por tela.** Ninguém lê parágrafo em story.
- **Texto no meio.** Em 1080x1920, nada acima de y=250 nem abaixo de y=1600. A
  linha do perfil fica em cima e a barra de resposta fica embaixo.
- **Fale com uma pessoa.** "Você", no singular. Story é o mais perto de um direct
  sem ser um.
- **Do jeito dela.** As telas usam as palavras do voz.md, e a venda segue o jeito
  que ela já vende: por onde se encomenda, até quando, quando entrega.
- **Não repostar o próprio post no story sem comentar.** É a tela mais ignorada da
  plataforma. Se for apontar pra um post, conte o que aconteceu nos comentários e
  por que vale voltar lá.
- **Venda no story, não no post.** Três telas de contexto, uma de oferta e uma de
  prova. Essa sequência vende mais que um post sobre a mesma coisa e não custa
  alcance.

## O funil do direct, feito com honestidade

A sequência que funciona: um story que fala de um problema, uma caixinha ou uma
enquete que deixa a pessoa dizer "sou eu", e depois uma resposta pra cada pessoa
que respondeu. A conversa começa porque ela falou primeiro.

Resposta automática por palavra-chave no direct é um recurso real, permitido pra
conta profissional, pelas ferramentas do próprio Instagram e de parceiros
aprovados (o ManyChat é um deles; o plano dele pode ser pago). Mandar direct em
massa pra quem não interagiu não é permitido, e é o que bloqueia conta. A regra é
simples: **ela age primeiro, depois você responde.**

## Saída

As telas em ordem. Em cada uma: o que aparece (entre colchetes), o que vai
escrito e o que é falado (só o que a tela tiver) e a figurinha, ou "nenhuma". Uma
linha por coisa, sem coluna alinhada com espaço: o humanizador junta os espaços e
desmancha a coluna. No fim, o que fazer com as respostas.

```
STORIES · terça · 5 telas

1. [selfie, andando na rua]
Falado: Terceiro pedido de reembolso do ano, e pelo mesmo motivo das outras duas vezes.
Figurinha: nenhuma

2. [gravação da tela, a cláusula marcada]
Escrito: A linha que faltava.
Figurinha: nenhuma

3. [falando pra câmera]
Falado: Aprovação é um sentimento. Entrega é uma data.
Figurinha: nenhuma

4. [a cláusula de fundo]
Escrito: Você já se ferrou com aprovação atrasada?
Figurinha: enquete, Já / Ainda não

5. [print da tela 2]
Escrito: Me responde aqui que eu te mando a cláusula.
Figurinha: nenhuma

Depois: todo mundo que votou Já recebe uma resposta sua no direct, uma por uma, perguntando o que aconteceu com ela, e é dali que sai a conversa. Esse é o funil inteiro.
```

Confira o dia da semana pela data antes de pôr no cabeçalho.

Nada é postado. A pessoa posta.

## O humanizador (ig-humano)

Todo texto desta skill passa pelo humanizador antes de ir pra pessoa: as telas e
o Depois num arquivo só (`stories.txt`), do jeito que vão pra pessoa. Ele fica na
pasta `ig-humano`, ao lado da pasta desta skill: se esta skill está em
`.../skills/ig-stories`, ele está em `.../skills/ig-humano/`. Rode com o caminho
completo:

```bash
python3 .../skills/ig-humano/humanize.py stories.txt -o limpo.txt --relatorio
python3 .../skills/ig-humano/detect.py stories.txt limpo.txt --telas
```

(No Windows, `python`; se não existir, `uv run --no-project python`.) Reescreva à
mão as estruturas que ele apontar e mostre o texto limpo, com a nota. Tela de
story é curta de propósito: pra subir a nota, use as palavras dela e o dado real,
nunca junte duas telas numa; se não subir, mostre como está e diga qual critério
ficou baixo. Na sua própria resposta pra pessoa, também nada de travessão.
