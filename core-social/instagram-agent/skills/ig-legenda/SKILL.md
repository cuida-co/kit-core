---
name: ig-legenda
description: >-
  Legenda do post do Instagram conferida pelo caption.py: mostra o que o feed
  mostra antes do "... mais" e confere hashtags (o teto é 5), pedido, links e
  termos de busca. SEMPRE use quando a pessoa pedir legenda, "escreve a legenda
  desse Reels", "o que eu coloco na descrição", hashtag, ou tiver um Reels ou
  carrossel pronto e precisar do texto do post, mesmo que pareça simples. Não é
  a legenda queimada no vídeo: é o texto do post. Faz parte do Instagram Agent.
---

# ig-legenda

Uma ferramenta fica nesta pasta e ela roda:

```bash
python3 caption.py legenda.txt
python3 caption.py legenda.txt --trabalho A --palavras "edição de vídeo,vídeo com IA"
```

Como rodar: os arquivos ficam na pasta desta skill. No Mac, `python3`; no
Windows, `python`. Se o comando não existir, use `uv run --no-project python` no
lugar.

Ela mostra a legenda do jeito que o feed mostra: os primeiros 125 caracteres
numa caixa, e o resto atrás do toque. Leia essa caixa antes de ler qualquer outra
coisa que você escreveu.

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

## Primeiro, decida qual é o trabalho desta legenda

É a decisão que estraga legenda quando é pulada.

**Trabalho A: o vídeo já prendeu.** O Reels traz o próprio gancho nos dois
primeiros segundos, falado e na tela. A legenda não é um segundo gancho, e
competir com o vídeo é o jeito de perder os dois. O trabalho dela é o pedido, o
contexto que faz o pedido ter sentido e as palavras que as pessoas buscam. Por
isso, no A a linha 1 já é o pedido: recontar o vídeo nela é escrever o B sem
perceber.

**Trabalho B: a legenda é o conteúdo.** Uma foto, uma imagem só, uma capa de
carrossel que abre um suspense. Aqui a primeira linha é o gancho e funciona igual
ao gancho do Reels: concreta, curta, e cortada num suspense, não no meio de uma
explicação.

Pergunte qual dos dois você está escrevendo. Se a pessoa tem um Reels com gancho
forte, escreva o A e diga por quê.

## O formato

```
Linha 1     125 caracteres visíveis.
            Trabalho A: o pedido, direto, do jeito que ela pede no vídeo
            ("Comenta EDITAR que eu te mando o link."). Não reconta o vídeo.
            Trabalho B: o gancho.
            Nunca cumprimento, nunca hashtag, nunca emoji no primeiro caractere.
Corpo       parágrafos curtos, com uma linha em branco entre eles. De dois a
            seis. É aqui que moram os termos de busca.
O pedido    um só. No A ele é a linha 1; no B fica no fim. Comentar uma
            palavra, salvar ou chamar no direct. Um.
Hashtags    até cinco, numa linha só no fim, ou nenhuma.
```

O limite é 2.200 caracteres e quase nada precisa disso. Uma legenda que ganha o
toque e entrega 600 caracteres vale mais que uma que entrega 1.800.

## Hashtag, com honestidade

Hashtag não é mais alavanca de alcance, e a própria plataforma disse isso com uma
mudança no produto. **O Instagram limitou a cinco hashtags por post em 18 de
dezembro de 2025**, antes eram trinta, dizendo que usar menos hashtags e mais
específicas funciona melhor. O Adam Mosseri já tinha dito em fevereiro de 2025
que hashtag não aumenta alcance: é etiqueta, não distribuição.

Então: até cinco, específicas, como etiqueta do assunto do post e do que ela
vende (o voz.md diz o quê). Se a pessoa tem um bloco de vinte guardado nas notas
do celular, esse bloco agora é peso morto e a conferência vai reprovar.

`#viral`, `#fyp`, `#explore`, `#reels`, `#foryou` não descrevem nada. Corta.

## Termo de busca vale mais que hashtag agora

A busca do Instagram lê o texto da legenda. Então a frase pela qual a pessoa quer
ser achada entra na legenda do jeito que alguém digitaria, numa frase que se lê
normal. "Edição de vídeo" como palavras na terceira linha, não "#edicaodevideo"
num bloco no fim.

**Os termos são dela, nunca seus.** O `caption.py` só confere se o termo está no
texto, não se é o que as pessoas digitam pra achar ela: termo inventado passa na
conferência e não traz ninguém. Use os que estão no voz.md. Se não tiver, pergunte
antes de escrever, numa pergunta só: "Quais palavras alguém digitaria na busca do
Instagram pra te achar? Me diz duas ou três." Quando ela responder, anote no
voz.md, numa linha "Termos de busca:", pra não perguntar de novo. Depois passe os
termos dela pra conferência:

```bash
python3 caption.py rascunho.txt --trabalho A --palavras "edição de vídeo,vídeo com IA"
```

Se um termo não cabe numa frase que ela diria, não invente uma frase só pra ele:
deixe o AVISO e diga no resumo qual ficou de fora.

## Regras

- **Sem link na legenda.** Legenda não é clicável. Um endereço no meio do texto é
  texto morto que diz "eu não uso esta rede". Bio ou direct.
- **Um pedido.** Dois pedidos é o mesmo que nenhum. O `caption.py` conta.
- **O pedido de palavra precisa de uma palavra que dê pra digitar.** Uma palavra
  (ou duas curtas), em maiúscula, sem emoji, e falada em voz alta no vídeo
  também. `Comenta EDITAR` funciona. `Comenta "quero o guia completo"` não. E o
  que a palavra manda tem que existir: tire do voz.md (em "O pedido") ou do que
  ela contou; senão, `{{o que você manda}}`.
- **Não mude a frase dela pra passar na conferência.** A chamada e os termos são
  dela. Se o `caption.py` der AVISO numa frase que está certa (uma chamada que ele
  não reconhece, um termo que não coube natural), diga isso no resumo e deixe a
  frase como ela fala.
- **Se tiver link, escreva o primeiro comentário separado.** Diga isso no resumo.
- **Emoji é pontuação, não enfeite.** A conferência aponta mais de 4 a cada 100
  caracteres.
- **Texto alternativo vale 20 segundos.** Em carrossel e foto, escreva. Ele é
  lido por leitor de tela e pelo Instagram.

## O passo a passo

1. Decida o Trabalho A ou o B e diga qual. Veja se os termos de busca dela estão
   no voz.md; se não estão, pergunte agora e escreva só com a resposta.
2. Escreva o rascunho. No Trabalho A, a linha 1 é o pedido.
3. Passe pela ig-humano (`humanize.py` e `detect.py`), no máximo duas rodadas.
   Legenda é curta, então chavão aparece mais aqui do que em qualquer outro lugar
   do pacote. A nota vai pro resumo do jeito que saiu, mesmo REVISAR.
4. Rode o `caption.py` com `--trabalho A` (ou `B`) e os termos de busca dela.
   Conserte toda FALHA. Decida em voz alta cada AVISO, em vez de ignorar calado.
5. Entregue o bloco pronto pra copiar, e depois o resumo:

```
LEGENDA PRONTA
trabalho:    A, o Reels já traz o gancho; a linha 1 é o pedido
visível:     118 de 125 caracteres usados antes do corte
pedido:      um, comentar EDITAR
hashtags:    3
busca:       "edição de vídeo" na linha 3, "vídeo com IA" na linha 5
humanizador: nota humana 78 PASSOU
conferência: PRONTA
```

Nada é postado. A pessoa cola.

## O humanizador (ig-humano)

Todo texto desta skill passa pelo humanizador antes de ir pra pessoa. Ele fica na
pasta `ig-humano`, ao lado da pasta desta skill: se esta skill está em
`.../skills/ig-legenda`, ele está em `.../skills/ig-humano/`. Rode com o caminho
completo:

```bash
python3 .../skills/ig-humano/humanize.py texto.txt -o limpo.txt --relatorio
python3 .../skills/ig-humano/detect.py texto.txt limpo.txt
```

(No Windows, `python`; se não existir, `uv run --no-project python`.) Reescreva à
mão as estruturas que ele apontar e mostre o texto limpo. Na sua própria resposta
pra pessoa, também nada de travessão.
