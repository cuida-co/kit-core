---
name: ig-carrossel
description: >-
  Roteiro de carrossel de Instagram: a capa que faz arrastar, o texto de cada
  lâmina, o resumo pra print e a legenda, e as imagens paradas em 1080x1350 se a
  pessoa quiser. Use quando a pessoa pedir o texto ou o roteiro de um carrossel,
  "transforma isso em lâminas", "post de arrastar", ou tiver uma ideia em lista
  ou em passos que morreria numa imagem só. Se ela pedir carrossel animado, que
  se mexe, com som, ou se a skill carrossel-pro estiver instalada, a montagem
  das lâminas é da carrossel-pro: esta escreve o texto e entrega pra ela. Faz
  parte do Instagram Agent.
---

# ig-carrossel

Carrossel é o formato da grade que mais segura a pessoa, porque arrastar é uma
interação e rolar não é. E ele ganha uma segunda chance: o Instagram pode mostrar
o carrossel de novo, começando por uma lâmina mais pra frente, pra quem não
interagiu da primeira vez. Então a lâmina dois também tem que se sustentar
sozinha.

O formato premia uma ideia quebrada em passos. E castiga uma legenda picada em
pedaços.

## Regras de tudo que esta skill escreve

Vale pra tudo que esta skill escreve, inclusive quando ela é chamada direto, sem passar pela porta de entrada
(instagram-agent).

**Camadas do Kit Core (se existirem).** Além do voz.md, leia `~/.core/marca.md`, `~/.core/editorias.md` e `~/.core/gosto.md` (Windows: `%USERPROFILE%\.core\`). `gosto.md` manda no estilo (ganchos, locais, transições, ritmo) e as linhas de "Já reprovei" são proibições; `editorias.md` escolhe o pilar, o formato e o CTA; `marca.md` fixa cor, lettering, logo e margens. Dado ausente: pergunte só aquele, como `[PREENCHER: ...]`. As camadas nunca relaxam as regras desta skill (nota, tom humano, prova real, nada inventado). Nenhuma delas fica vazia sem aviso: se faltar tudo, ofereça a entrevista de personalização (skill `core-entrevista`) uma vez.

Nos slides, aplique a paleta, o lettering e a zona do logo do `marca.md`; a imagem sai pelo Magnific (skill `core-magnific`).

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

## Quando usar no lugar de um Reels

Use carrossel quando a ideia tem **sequência e precisa ser relida**: passos, um
método com partes, um antes e depois, uma lista que vale print. Use Reels quando
a ideia tem movimento, um rosto, ou uma entrega que precisa ser vista
acontecendo.

Se a ideia é uma afirmação só, não é nenhum dos dois. Passe pra ig-reels e diga
isso.

## Estrutura

De 6 a 10 lâminas. O limite é 20, e 20 quase sempre é um livro que ninguém
termina. Com menos de 5, ninguém começa a arrastar.

```
1         CAPA         o gancho. Seis palavras ou menos, num tamanho que dá pra
                       ler na miniatura da grade. Uma linha de promessa embaixo.
2         O QUE ESTÁ   por que isso importa, numa frase. Esta lâmina também é
          EM JOGO      uma segunda capa, então não pode ser preparação.
3 a N     UMA IDEIA POR LÂMINA. Um título de 3 a 7 palavras e no máximo 25
                       palavras embaixo. Se uma lâmina precisa de parágrafo, são
                       duas lâminas.
N+1       RESUMO       tudo numa lista. É a lâmina do print.
ÚLTIMA    CHAMADA      uma ação. Salvar, comentar uma palavra ou seguir. Uma.
```

## Regras do texto das lâminas

- **A capa é 80% do resultado.** Seis palavras. Grande. Nada no resto salva uma
  capa que ninguém arrasta.
- **Título em letra normal, não em caixa alta.** O tamanho é que faz ler na
  miniatura. Três palavras gritadas em seguida o humanizador reprova.
- **Pense no corte da grade.** A grade do perfil corta num retângulo mais alto que
  largo, e a proporção exata já mudou mais de uma vez. Monte em 1080x1350 e
  deixe o texto da capa bem no meio, longe dos 120 pixels de cada borda, que o
  corte deixa de importar.
- **Numere as lâminas** (3/8). Mais gente chega no fim quando enxerga o fim.
- **Nenhuma lâmina é parágrafo.** Se não cabe em 25 palavras, divide.
- **A lâmina do resumo é a que as pessoas tiram print e mandam.** Envio é o sinal
  mais forte que dá pra ganhar. Faça ela se sustentar sozinha, com título
  próprio, legível sem contexto.
- **O @ em toda lâmina**, pequeno, num canto de baixo. Print viaja sem você. É o
  @ do voz.md, sem perguntar de novo, escrito em cada lâmina do texto que você
  mostra: não diga que reservou o lugar dele. Sem @ no voz.md, `{{seu @}}` em
  cada lâmina e o aviso no fim.
- **Texto alternativo pelo menos na capa**, em português, dizendo o que aparece
  nela (a foto, se tiver, e o título). É lido por leitor de tela e pelo
  Instagram.

## Montar os arquivos

Primeiro mostre o texto e espere o ok. Depois:

- **Se a skill carrossel-pro estiver instalada neste computador**, entregue o
  roteiro aprovado pra ela: ela monta as lâminas animadas, com efeito sonoro, nos
  estilos dela. Não monte por cima dela.
- **Se não estiver**, monte lâminas paradas. O Instagram quer 1080x1350 (4:5), JPEG
  ou PNG, até 20 itens. Faça em HTML, uma `<section>` por lâmina com
  `width:1080px; height:1350px`, uma cor de destaque só e letra de no mínimo 32px
  (é lido num celular a um terço do tamanho real), e transforme cada lâmina em
  imagem com o que a máquina tiver (Chrome sem janela, ou outra ferramenta de HTML
  pra imagem). Se o projeto tiver uma identidade visual, use ela e não invente
  paleta.

## Saída

O texto lâmina por lâmina primeiro, que a pessoa lê em dez segundos e edita antes
de qualquer imagem. Depois a **legenda**, que no carrossel é o Trabalho B da
ig-legenda: a primeira linha é um gancho novo, porque a capa já gastou as seis
palavras dela. Escreva pelo passo a passo da ig-legenda, com o `caption.py` dela
(em `.../skills/ig-legenda/`).

Rode o humanizador nas lâminas e na legenda antes de mostrar (os comandos estão
no fim). Monte os arquivos só depois que a pessoa aprovar o texto.

```
CARROSSEL · 8 lâminas

1/8 (capa)
A cláusula de R$ 18 mil
A linha que eu coloco hoje em todo contrato.
Texto alternativo: contrato impresso com uma linha marcada de amarelo, e em cima o título A cláusula de R$ 18 mil.
@seu.perfil

2/8 (em jogo)
Eu aprovei o trabalho. Nove dias depois pediram o dinheiro de volta.
@seu.perfil

3/8
O que ela diz
Pagamento na entrega, não na aprovação.
@seu.perfil

...

7/8 (resumo)
As 4 linhas que eu ponho em todo contrato
1. Pagamento na entrega, não na aprovação.
...
@seu.perfil

8/8 (chamada)
Comenta CONTRATO que eu te mando a cláusula inteira.
@seu.perfil

Legenda: Trabalho B, gancho novo na linha 1, um pedido, 3 hashtags.
```

O que está entre parênteses é o papel da lâmina e não vai escrito nela; o número
e o @ vão. Uma linha por coisa, sem coluna alinhada com espaço: o humanizador
junta os espaços e desmancha a coluna.

Nada é enviado pro Instagram. A pessoa posta.

## O humanizador (ig-humano)

Todo texto desta skill passa pelo humanizador antes de ir pra pessoa: as lâminas
num arquivo (`laminas.txt`) e a legenda em outro (`legenda.txt`), do jeito que vão
pra pessoa. Ele fica na pasta `ig-humano`, ao lado da pasta desta skill: se esta
skill está em `.../skills/ig-carrossel`, ele está em `.../skills/ig-humano/`. Rode
com o caminho completo, nos dois arquivos:

```bash
python3 .../skills/ig-humano/humanize.py laminas.txt -o laminas_limpo.txt --relatorio
python3 .../skills/ig-humano/detect.py laminas.txt laminas_limpo.txt --telas
```

(No Windows, `python`; se não existir, `uv run --no-project python`.) Reescreva à
mão as estruturas que ele apontar e mostre o texto limpo, com a nota de cada um.
Lâmina é curta: se a nota pedir VOZ, escreva como ela fala (eu, você, pra, as
palavras do voz.md), sem passar das 25 palavras; se ainda assim não passar,
mostre como está e diga qual critério ficou baixo. Na sua própria resposta pra
pessoa, também nada de travessão.
