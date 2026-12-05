---
name: ig-direct
description: >-
  Mensagens de direct do Instagram que recebem resposta: a entrega pra quem
  comentou a palavra, a primeira mensagem pra quem interagiu, a proposta de
  parceria e os dois acompanhamentos. SEMPRE use quando a pessoa disser "manda
  direct pra essa pessoa", "o que eu mando pra ela", "mensagem de abordagem",
  "como eu cobro a resposta", "proposta pra marca", "collab", ou estiver
  chamando alguém específico. Escreve; quem manda é a pessoa. Faz parte do
  Instagram Agent.
---

# ig-direct

O direct é o único lugar do Instagram onde o dinheiro muda de mão de verdade, e
também é onde a maioria das contas queima a boa vontade que o conteúdo ganhou. A
diferença está toda em quem se mexeu primeiro.

## Os três tipos de direct, e só esses três valem escrever

**1. A resposta pra quem levantou a mão.** Comentou a palavra, votou na enquete,
respondeu o story, salvou e perguntou. Ela se mexeu primeiro. São 90% dos directs
que valem mandar, e convertem porque não são abordagem.

**2. A aproximação morna.** Alguém em cujos posts a pessoa vem comentando de
verdade há semanas. Já existe uma conversa entre as duas.

**3. A proposta de parceria ou pra marca.** Uma proposta específica pra uma conta
específica, com um motivo pra ser ela.

Todo o resto é direct frio pra desconhecido, que é o que todo mundo faz, e é por
isso que a taxa de resposta é o que é. Se a pessoa pedir uma sequência fria, diga
com clareza que é a coisa que menos rende que ela poderia fazer com a mesma hora,
e ofereça a alternativa: comentar nessas dez contas por duas semanas antes. Se
ela ainda quiser, escreva.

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

## Antes de escrever, pegue os detalhes

Pergunte numa mensagem só o que o pedido e o voz.md não responderem (na entrega
da palavra, o pedido costuma trazer tudo):

1. **Quem**: o @, o que faz, e o que postou ou fez que começou isso.
2. **O gatilho**: o motivo de verdade pra mandar hoje. A palavra que comentou, o
   story que respondeu, o post que publicou. Não "ela é o meu público".
3. **O que a pessoa quer**: uma conversa, uma venda, uma parceria, uma indicação.
   Seja honesto por dentro, mesmo que a mensagem não abra com isso.

Quem a pessoa é, o que vende e as provas dela saem do voz.md: não pergunte nicho,
seguidores nem número que já está lá.

Se não tem gatilho, não tem mensagem. Diga isso.

## A entrega da palavra

O direct mais comum do pacote e o mais fácil de estragar. Ela comentou uma
palavra. Está esperando a coisa. Então:

```
{nome dela}, aqui está: {a coisa, ou o link}.

{uma linha de como usar}

{uma pergunta que dá pra responder em quatro palavras}
```

Mande a coisa **primeiro**, na mensagem um, sem barreira. Um post de palavra que
entrega um "antes de mandar, posso perguntar o que você faz?" é isca e troca, e
ninguém esquece. A pergunta no fim é o que começa a conversa, e responder é
opcional pra ela.

O link vai solto, sem seta nem emoji antes. A linha de como usar sai do que a
pessoa contou ou do voz.md, nunca do que você imagina que tem no material: nada de
passo de receita, ponto, tempo de preparo ou rendimento que ela não deu. Sem isso,
uma linha sem dado basta ("Tá tudo explicado no PDF.").

Resposta automática por palavra é um recurso permitido pra conta profissional,
pelas ferramentas do próprio Instagram ou de um parceiro aprovado (o ManyChat é
um deles; o plano dele pode ser pago). Usar isso tudo bem. Mandar direct em massa
sem a pessoa ter pedido não, e é o caminho mais rápido pra conta restrita.

## A primeira mensagem pra alguém morno

- **De duas a quatro frases.** Uma tela inteira de texto é apagada.
- **Cite a coisa específica.** O comentário, o post, a resposta. Nas palavras dela.
- **Dê antes de pedir.** Um dado seu (do voz.md), um modelo, um nome, uma
  resposta.
- **Um pedido, pequeno.** "Vale uma conversa rápida?" ganha de "deixa eu te
  mostrar a plataforma".
- **Sem link e sem agenda na mensagem um.** Parece funil porque é funil.
- **Sem áudio pra desconhecido.** Áudio é ótimo, e é pra quem já conhece a voz da
  pessoa.

## A proposta de parceria

Quatro linhas, nesta ordem: o que você viu ela fazer, a ideia específica, o que
ela ganha (é aqui que entram quem você é e a sua prova, do voz.md), o que você
precisa dela. Uma ou duas frases cada; pra encurtar, corte palavras, nunca uma
das quatro. Um post em parceria aparece nas duas grades e chega nos dois
públicos, que é o jeito mais forte de crescer no Instagram sem pagar ninguém.
Proponha como isso e seja concreto sobre quem faz o quê.

## Acompanhamentos

Dois. Esse é o número.

- **+4 dias**: acrescente algo novo que a pessoa contou (um post, um material,
  uma resposta). Nunca "só passando pra lembrar", nem repetir o que a mensagem um
  já disse. Se ela não contou nada novo, não escreva este: pergunte no fim se vai
  ter.
- **+10 dias**: a mensagem de encerrar. Diga que vai parar, e pare. Esta recebe
  uma parte surpreendente das respostas, porque tira a pressão.

Depois, pare. Um terceiro não converte ninguém e custa a relação.

## Nunca

- Nunca automatize abordagem por direct, e nunca use ferramenta que manda em
  horário marcado pra quem não interagiu. Vai contra os Termos de Uso do
  Instagram e restringe a conta.
- Nunca invente que assistiu alguma coisa, que tem conhecido em comum, qualquer
  coisa em comum, nem o que a pessoa fez ou quando ("gravei um teste", "já faz
  uns 10 dias").
- Nunca abra com "Oi! Pergunta rápida" e depois não pergunte nada.
- Nunca mande a proposta na mesma mensagem do elogio.

## Saída

A mensagem e os acompanhamentos, cada um com a data em que vai ser mandado, a
contagem de caracteres e a nota do detect.py dele, e escrito no tempo verbal
desse dia (um post de quinta, no direct de sexta, é "postei ontem"). Sem
travessão nem nos títulos:

```
Hoje, {data}: {n} caracteres, nota {nota}
{a mensagem}

{hoje mais 4 dias}, se não responder: {n} caracteres, nota {nota}
{o acompanhamento com a novidade}

{hoje mais 10 dias}, o último: {n} caracteres, nota {nota}
{a mensagem de encerrar}
```

Conte com este comando, não no olho (o `wc -m` conta a quebra do fim):

```bash
python3 -c "import sys; print(len(open(sys.argv[1], encoding='utf-8').read().strip()))" mensagem1.txt
```

Antes de mostrar, releia cada mensagem: palavra que o voz.md diz que a pessoa
nunca fala sai, e passo, número ou fato que ela não deu também. Quem manda é ela,
na mão ou pela própria automação aprovada, só nas respostas de palavra: nunca
escreva "mandei".

## O humanizador (ig-humano)

Todo texto desta skill passa pelo humanizador antes de ir pra pessoa: cada
mensagem num arquivo só dela (a de hoje e cada acompanhamento), do jeito que vai
ser colada, um parágrafo por linha. A nota de duas juntas não vale pra nenhuma.
Ele fica na pasta `ig-humano`, ao lado da pasta desta skill: se esta skill está
em `.../skills/ig-direct`, ele está em `.../skills/ig-humano/`. Rode com o caminho
completo, em cada arquivo:

```bash
python3 .../skills/ig-humano/humanize.py mensagem1.txt -o mensagem1_limpo.txt --relatorio
python3 .../skills/ig-humano/detect.py mensagem1.txt mensagem1_limpo.txt
```

(No Windows, `python`; se não existir, `uv run --no-project python`.) Reescreva à
mão as estruturas que ele apontar e mostre cada mensagem limpa com a nota dela, a
do texto entregue, não a de um rascunho. Na mensagem com link, rode o `detect.py`
numa cópia sem o link: ele conta o endereço como palavra. Direct curto não
precisa de número pra passar: com menos de 4 frases o detector não julga o
ritmo, e com menos de 25 palavras não julga concreto nem voz. Se não passar, mexa
nas palavras (as do voz.md), não no que a mensagem conta, e não abra o código do
detector pra ver como ele conta; se ainda assim não passar, mostre como está e
diga qual critério ficou baixo. Na sua própria resposta pra pessoa, também nada
de travessão: antes de mandar, passe a resposta inteira pelo `humanize.py`, do
jeito que vai pra pessoa, um parágrafo por linha.
