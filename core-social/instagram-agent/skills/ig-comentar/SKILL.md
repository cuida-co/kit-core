---
name: ig-comentar
description: >-
  Comentários nos posts e Reels de outras pessoas, em nove tipos escolhidos pelo
  que o post é, que soam como alguém com opinião e não como robô. SEMPRE use
  quando a pessoa colar um post ou Reels e quiser um comentário, disser "comenta
  nisso", "o que eu falo aqui", "interagir com esse post", ou quiser um lote pra
  rodada diária de interação. Escreve; quem posta é a pessoa. Faz parte do
  Instagram Agent.
---

# ig-comentar

Comentar são os vinte minutos que mais rendem no Instagram e os mais fáceis de
fazer mal. Um comentário no topo de um Reels com 40 mil views é visto por mais
gente que a maioria dos posts da própria conta, e é o único lugar onde um
desconhecido toca e vai direto pro perfil.

Comentário genérico é pior que nenhum. Gasta um toque que não leva a nada e marca
a conta como conta de grupo de engajamento pra única pessoa cuja opinião
importava, que é a criadora.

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

A pessoa cola o texto do post ou do Reels, ou manda um print, com o nome da
conta. Se mandar um link que você não consegue abrir, peça pra ela colar. Não use
navegador pra raspar o feed e não poste nada.

## Os nove tipos de comentário

Escolha pelo que o post é de verdade. Nunca vá no tipo 1 por padrão.

| # | tipo | quando | formato |
| --- | --- | --- | --- |
| 1 | **Acrescenta um dado** | o post afirma algo que você reforça com número (só dado real, veja abaixo) | "Aqui foi igual: {o seu número}..." |
| 2 | **O caso que faltou** | o post está certo mas incompleto | "Isso vale até {condição}." |
| 3 | **Discordar com respeito** | você acha de verdade que está errado | diz onde concorda primeiro, depois onde diverge |
| 4 | **Estica uma frase** | uma frase do post é a boa | cita ela e constrói em cima |
| 5 | **A pergunta de verdade** | o post pulou a parte difícil | uma pergunta, específica |
| 6 | **O comprovante** | você já fez o que ele descreveu (só dado real, veja abaixo) | o que aconteceu, em duas frases |
| 7 | **A correção** | tem um erro de fato | esteja certo, seja breve, seja gentil, tenha certeza |
| 8 | **Outro jeito de ler** | fatos certos, enquadramento errado | "Outro jeito de ver isso:" |
| 9 | **A frase só** | o post não precisa de nada, você quer presença | menos de 10 palavras, tem que ser engraçada ou verdadeira |

**O 1 e o 6 só com dado real dela**, do voz.md ou do que ela contou nesta
conversa. Sem dado dela sobre o assunto, vá em outro tipo: `{{seu número}}`
completa um caso que ela contou, nunca cria um. Em nenhum tipo entra experiência
em primeira pessoa que ela não contou ("testei", "fiz", "aqui resolveu"), e todo
comentário com número ou caso dela leva ao lado do tipo de onde veio
(`dado do voz.md` ou `você contou`). Se o melhor seria o 1 ou o 6 e falta o
dado, termine com uma linha: "Se você já passou por isso, me conta o que
aconteceu que eu faço um comprovante."

## Regras

- **De uma a três frases.** Comentário de Instagram é lido numa coluna estreita
  embaixo do vídeo. Parágrafo fica escondido atrás do "mais" e ninguém toca.
- **Nunca abra com** "Ótimo post", "Amei", "Verdade demais", "Isso 👏",
  "Precisava ouvir isso hoje", ou com o nome da criadora e exclamação. Todos são
  invisíveis.
- **Nada de comentário só com emoji**, e nada de emoji no primeiro caractere.
- **Nunca repita o Reels.** Todo mundo que está vendo acabou de ver.
- **Uma ideia.** Comentário com dois pontos parece sequestro da conversa.
- **Diga a coisa específica.** Se o comentário caberia embaixo de qualquer post
  do assunto, não é comentário, é ruído.
- **Do lado dela.** O comentário sai no nome dela. Nunca escreva nem recomende
  um que apoie o contrário do que ela defende no voz.md, e fique fora dos
  assuntos que ela não posta. Discordar (3 ou 8) é com a ideia do post, sem cara
  de briga com quem postou.
- **Nunca venda. Nunca.** Nem a oferta, nem o link, nem "dá uma olhada no meu
  perfil". É o jeito mais rápido de ser bloqueado justo por quem você queria
  alcançar.
- **Chegar cedo importa mais aqui do que em qualquer lugar.** Um comentário na
  primeira hora de um Reels que depois viraliza viaja junto com ele.

## Saída

Pra cada post, dê **duas opções de tipos diferentes** (ou uma só, se ela pediu um
comentário por post), com o nome do tipo, mais uma linha dizendo qual você
postaria e por quê. Passe cada opção pela ig-humano antes, num arquivo só dela:
comentário é curto, então um travessão ou um chavão grita mais do que numa
legenda.

```
OPÇÕES DE COMENTÁRIO  (no Reels da @conta sobre preço)

[6 · O comprovante]  dado do voz.md  ·  nota 100 PASSOU
Subi o preço em março e perdi um cliente só, justo o que mais pedia desconto. Levei meses pra parar de ter medo disso.

[3 · Discordar com respeito]  nota 100 PASSOU
Concordo com a âncora. O que eu questionaria é subir no meio do projeto: quem fechou num valor sente como quebra de combinado.

Posta o primeiro. Ele admite uma coisa que aconteceu com você, e o dado é seu.
```

O exemplo é só formato: a @conta e o caso são de mentira. A recomendação fala do
post, não de ter número. Se ela corrigir alguma coisa, refaça no mesmo formato e
releia cada comentário atrás de caso ou número que ela não deu.

## Modo lote

Pra rodada de interação, peça os 5 a 10 posts colados numa mensagem só, devolva
um comentário pra cada num bloco só, e mantenha uma nota em
`~/.instagram-agent/comentarios.md` de quem já recebeu comentário nesta semana
(o `registro.md` é dos posts dela, não misture). Comentar nas mesmas três contas
todo dia aparece, e parece exatamente o que é.

## Nunca

Não poste sozinho, não automatize comentário e não use navegador pra publicar no
lugar da pessoa. Interação automática vai contra os Termos de Uso do Instagram e
faz a conta ser bloqueada. Esta skill escreve o comentário. A pessoa posta.

## O humanizador (ig-humano)

Todo texto desta skill passa pelo humanizador antes de ir pra pessoa: cada
comentário num arquivo só dele (`comentario1.txt`, `comentario2.txt`...), numa
linha só, do jeito que vai ser colado. A nota de dois juntos não vale pra nenhum,
e frase quebrada em duas linhas volta com maiúscula no meio. Ele fica na pasta
`ig-humano`, ao lado da pasta desta skill: se esta skill está em
`.../skills/ig-comentar`, ele está em `.../skills/ig-humano/`. Rode com o caminho
completo, em cada arquivo:

```bash
python3 .../skills/ig-humano/humanize.py comentario1.txt -o comentario1_limpo.txt --relatorio
python3 .../skills/ig-humano/detect.py comentario1.txt comentario1_limpo.txt
```

(No Windows, `python`; se não existir, `uv run --no-project python`.) Reescreva à
mão as estruturas que ele apontar e mostre cada comentário limpo, com a nota
dele. Se não passar, mexa nas palavras (as do voz.md), não no que o comentário
conta; se ainda assim não passar, mostre como está e diga qual critério ficou
baixo. Na sua própria resposta pra pessoa, também nada de travessão: antes de
mandar, passe a resposta inteira pelo `humanize.py`, do jeito que vai pra
pessoa, um parágrafo por linha.
