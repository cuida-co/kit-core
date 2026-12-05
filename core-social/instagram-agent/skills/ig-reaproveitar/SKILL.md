---
name: ig-reaproveitar
description: >-
  Transforma um conteúdo longo (vídeo do YouTube, podcast, live, aula, e-mail,
  artigo, gravação de reunião) numa semana de Reels e carrosséis que se
  sustentam sozinhos, cada um com uma fórmula de gancho. Se o vídeo é da própria
  pessoa, cada Reels é um corte da gravação dela, com o tempo de cada trecho.
  SEMPRE use quando a pessoa disser "reaproveita isso", "transforma isso em
  Reels", "tenho um vídeo, podcast ou transcrição", "corta isso em vários", ou
  colar algo longo e quiser levar pro Instagram. Faz parte do Instagram Agent.
---

# ig-reaproveitar

Um bom conteúdo longo tem de quatro a seis posts dentro. A maioria das pessoas
tira um e joga o resto fora.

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

Uma transcrição, um artigo, um e-mail, um roteiro, um resumo de reunião, uma
live. Se a pessoa mandar um link e esta conversa tiver uma ferramenta de
transcrição, use; senão, peça pra ela colar. Leia tudo antes de tirar qualquer
coisa.

Se a fonte for um vídeo da própria pessoa (live, aula, podcast gravado), os Reels
saem da gravação dela, em cortes (veja "Quando ela pedir um post"). Não precisa do
arquivo: ela corta no editor dela, com os tempos que você der.

## Extraia, não resuma

Resumo de vídeo não é Reels. Ninguém quer o resumo. Passe pelo conteúdo e tire as
coisas que se sustentam sozinhas:

| o que tirar | o que é |
| --- | --- |
| **Afirmações** | toda frase que começaria uma discussão |
| **Números** | todo valor, custo, duração, porcentagem |
| **Histórias** | todo momento com uma pessoa, uma cena e um custo |
| **Mecanismos** | todo "o jeito que isso funciona de verdade é..." |
| **Erros** | toda confissão de algo que deu errado |
| **Frases** | toda frase que já dá pra citar do jeito que está |

Liste o que achou antes de escrever qualquer coisa: cada item com o tempo do
trecho na fonte e as frases do jeito que ela falou, com a contagem de cada tipo.
A contagem é a da lista. Se o conteúdo render menos de quatro itens, ele é magro,
e quatro posts espremidos dele também vão ser. Diga isso.

## Depois escolha o formato de cada um

Nem tudo é Reels.

- **Afirmação, erro, história** viram Reels. Precisam de voz e de rosto.
- **Mecanismo, lista numerada** viram carrossel. Precisam ser relidos.
- **Uma frase pra citar** vira uma tela de story, não um post.

## Depois monte a semana

Cada item vira um post, e cada post se sustenta inteiro sozinho. Quem assiste não
viu a fonte e nunca vai ver. Nunca escreva "como eu falei no meu último vídeo". O
post é a coisa.

Dê uma fórmula de gancho do `ig-reels/hooks.json` pra cada um e varie. Cinco posts
da mesma fonte com o mesmo formato de gancho parecem fábrica de conteúdo, porque
é.

O arquivo das fórmulas é o `hooks.json` da skill ig-reels, que fica ao lado da pasta desta skill: se esta skill está em `.../skills/ig-reaproveitar`, ele está em `.../skills/ig-reels/hooks.json`. Leia direto por esse caminho, sem procurar no computador.

Dê nota ao gancho de cada Reels com o `hookscore.py` da mesma pasta: as frases num
arquivo, uma por linha, e `python3 .../skills/ig-reels/hookscore.py ganchos.txt`,
no máximo duas rodadas. No Reels de corte, o gancho é a primeira frase que se
ouve, do jeito que ela falou, e a fórmula é a que essa frase já tem. A nota vai no
plano. Abaixo de 50 não é gancho: abra o corte em outra frase dela ou diga isso no
plano.

Ordene a semana pra afirmação mais forte (a de maior nota) ir primeiro, a história
cair no meio da semana e o mecanismo ir por último, quando quem gostou dos
primeiros está esperando por ele.

## Saída

```
FONTE: "Por que a gente acabou com a reunião de descoberta" (podcast em vídeo, 42 min, 8.900 palavras)

ACHEI  {N} afirmações, {N} números, {N} histórias, {N} mecanismos, {N} erros, {N} frases pra citar
  afirmações  "Para de fazer reunião de descoberta." (03:05) · "Proposta boa não precisa de ligação." (22:40) · ...
  números     18 mil do cliente perdido (14:41) · 6 horas por semana (16:40) · 4 perguntas (22:05) · ...
  ...

SEMANA
TER  REELS      #1  Confissão do Prejuízo  77 FORTE  "A reunião de descoberta me custou um cliente de 18 mil."
                                                     trecho de 14:20 a 14:51
QUI  REELS      #21 Começo no Meio         51 OK     "E nove dias depois ele pediu os 6 mil de volta."
                                                     trecho de 31:10 a 31:44
SEX  REELS      #5  O Tempo Encolheu       53 OK     "Eu passava seis horas por semana em reunião de descoberta. Hoje são zero."
                                                     trecho de 16:40 a 17:12
DOM  CARROSSEL  legenda Trabalho B                   O formulário de 4 perguntas que substituiu a reunião (22:05 a 27:30)
QUA  STORY      uma tela, frase pra citar            "Reunião de descoberta não é conversa, é prova." (12:03)

humanizador: plano inteiro, 2 marcas tiradas, nota 79,9 PASSOU
Fala "escreve a de terça" que eu te passo os cortes.
```

## Quando ela pedir um post

Um de cada vez. Não despeje quatro de uma vez: vão soar todos iguais e a pessoa
não grava nenhum.

**Reels de vídeo dela é corte da gravação, não roteiro novo.** O trecho em que ela
falou a coisa, com a reação real, ganha de regravar sempre. No "escreve a de
terça", entregue os cortes: de que tempo a que tempo, a frase de cada um do jeito
que está na transcrição, a ordem da montagem, as cartelas e o pedido do fim.
Roteiro pra regravar só se ela pedir, e aí é pela ig-reels, como o Reels de fonte
sem gravação dela (artigo, e-mail). Carrossel é pela ig-carrossel.

- O corte começa na frase do gancho: a primeira palavra que se ouve já é dela, sem
  "então", "antes" ou "deixa eu contar" na frente. E termina no fim de uma frase,
  não na respiração.
- Toda fala vem da transcrição, palavra por palavra. Frase que ela não disse não
  entra como se fosse dela, e a montagem não muda o sentido do que ela disse. O
  que você escrever vai na cartela.
- Reação (riso, pausa, mostrar o produto) só se a transcrição mostrar. Confira na
  fonte o tempo de cada trecho.
- Se a transcrição só marca o começo de cada bloco, estime o tempo da frase: começo
  do bloco + (palavras antes dela ÷ palavras do bloco) × duração do bloco (até o
  começo do seguinte), com as palavras contadas no python3. Diga que é estimativa,
  pra ela ajustar ouvindo.
- A montagem fica entre 15 e 45 segundos. Passou, tire um trecho.
- O pedido do fim é um que ela já faz, do jeito que está no voz.md ou na fonte.
  "Comenta X que eu te mando Y" só se o Y existe.
- Nenhuma ferramenta do pacote abre vídeo: não prometa conferir o corte. Se a skill
  editor-video (o editor do EDIT IA PRO) estiver instalada, ela corta e edita cada
  Reels: peça o arquivo e passe os tempos.

```
TER  REELS  #1 Confissão do Prejuízo  (corte do seu vídeo, nada pra regravar)

CORTE 1  14:41 a 14:45  "A reunião de descoberta me custou um cliente de 18 mil."
CORTE 2  14:20 a 14:41  "Ele queria o orçamento na hora. Eu marquei reunião pra semana
                         seguinte. Quando chegou o dia, ele já tinha fechado com outro."
CORTE 3  14:45 a 14:51  "Foi aí que eu cortei a reunião."
montagem 1, 2, 3: uns 31 s. Tempo estimado pela transcrição: ajuste uns segundos ouvindo.

na tela      CORTE 1: UM CLIENTE DE R$ 18 MIL
             CORTE 3: CORTEI A REUNIÃO
             fim: O FORMULÁRIO TÁ NO LINK DA BIO (você fala isso em 40:12)
gancho       77,2 FORTE no hookscore
humanizador  resposta e cartelas, 1 marca tirada, nota 80,1 PASSOU
```

## O humanizador (ig-humano)

O plano, os cortes e todo texto que você escrever pro post passam pelo humanizador
antes de ir pra pessoa: grave a resposta inteira num arquivo, do jeito que ela vai
ler. Ele fica na pasta `ig-humano`, ao lado da pasta desta skill: se esta skill
está em `.../skills/ig-reaproveitar`, ele está em `.../skills/ig-humano/`. Rode com
o caminho completo:

```bash
python3 .../skills/ig-humano/humanize.py resposta.txt -o limpo.txt --relatorio
python3 .../skills/ig-humano/detect.py resposta.txt limpo.txt
```

(No Windows, `python`; se não existir, `uv run --no-project python`.) Reescreva à
mão as estruturas que ele apontar e leve pro seu texto as trocas do relatório: o
limpo.txt junta os espaços das colunas, então o bloco vai com o seu alinhamento.
Não mudam: a frase dela tirada da transcrição (se o humanize.py mexer, volte como
está na fonte: ela já falou aquilo) e a maiúscula dos títulos (SEMANA, TER, REELS,
CORTE) e das cartelas, que é o formato: o aviso de caixa alta ali não conta. Não
abra o código do detect.py e não junte nem estique frase pra nota subir: no
roteiro, uma batida por linha vale mais que a nota, e frase emendada vira tela
parada no beats.py. Se não passar, mostre como está e diga qual critério ficou
baixo. Na sua própria resposta pra pessoa, também nada de travessão, e fale com
ela de você ("a sua live"), nunca dela em terceira pessoa.
