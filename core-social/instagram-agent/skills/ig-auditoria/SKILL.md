---
name: ig-auditoria
description: >-
  Análise do que a pessoa já postou no Instagram: múltiplo sobre a mediana,
  retenção nos 3 segundos, envios e seguidores por alcance, os 5 de cima contra
  os 5 de baixo, e o que parar e o que fazer mais. SEMPRE use quando a pessoa
  mandar as estatísticas do Instagram ou os posts antigos e perguntar "o que
  está funcionando", "por que esse flopou", "lê as minhas métricas", "analisa
  meu conteúdo", ou quiser saber do que fazer mais. Faz parte do Instagram
  Agent.
---

# ig-auditoria

A única fonte honesta do que funciona pra uma conta é a própria conta. Toda regra
de todo guia de Instagram, inclusive as deste pacote, é um palpite inicial. Os
últimos 30 posts da pessoa são a prova.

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

Peça o que a pessoa tiver:

- As estatísticas de cada post: views, contas alcançadas, interações, tempo
  assistido, salvamentos, compartilhamentos, seguidores ganhos e a parte do
  alcance que veio de quem não segue. Print serve.
- Ou o gráfico de retenção dos melhores e dos piores Reels recentes. Esse print
  vale mais que todo o resto junto.
- Ou só os posts com as views, que basta pra uma primeira passada.

Leia também `~/.instagram-agent/registro.md` se existir, porque ele anota qual
fórmula de gancho cada post usou. Ela vai na coluna `fórmula` das contas.

## O que medir de verdade

View crua é o número menos útil da tela, porque depende quase só de quantas
pessoas já seguem a conta. Calcule estes no lugar, com o `contas.py` (abaixo):

| métrica | como | o que diz |
| --- | --- | --- |
| **Múltiplo** | views / mediana de views da própria conta | se foi um acerto de verdade ou um dia normal |
| **Alcance de quem não segue** | % do alcance vindo de quem não segue | se o post viajou |
| **Retenção nos 3s** | quem ainda está aos 3s / quem começou | se o gancho funcionou. É a nota do gancho. |
| **Tempo médio assistido** | direto das estatísticas | se o meio funcionou |
| **Envios por alcance** | compartilhamentos / alcance | o sinal mais forte que dá pra ganhar. Envio é alguém pondo o próprio nome no seu post. |
| **Seguidores por alcance** | seguidores ganhos / alcance | se o perfil converteu a atenção |
| **Seguidor por quem chegou de fora** | seguidores ganhos / (alcance × % de quem não segue) | quanto o perfil convenceu quem não conhecia, post a post |

Ordene pelo múltiplo e, numa segunda lista, por envio e seguidor por alcance,
nunca por views. Um Reels com 4 mil views e 90 envios ganhou do de 60 mil views e
11 envios, e é na segunda lista que ele aparece.

## As contas

Nada de conta de cabeça. Passe as métricas pra um arquivo separado por TAB, um
post por linha, com o cabeçalho do jeito que o Instagram chama (data, tipo, tema,
views, contas alcançadas, % do alcance de quem não segue, retenção aos 3 s, tempo
médio assistido, compartilhamentos, seguidores ganhos, duração, fórmula). Número
do jeito que a tela mostra serve (60.400, 4,1 mil, 83%, 7 s). Se veio print ou
texto colado, copie os números dela pro arquivo e ponha `-` onde não tem, sem
completar nada. A ferramenta fica nesta pasta: rode com o caminho completo.

```bash
python3 .../skills/ig-auditoria/contas.py metricas.tsv
```

(No Windows, `python`; se não existir, `uv run --no-project python`.) Ela dá as
três listas, o seguidor por quem chegou de fora em cada post, os grupos (formato,
tamanho, fórmula, dia) e uma conta de exemplo. Os números da resposta saem dela, e
a conta de exemplo vai na resposta, com a divisão escrita.

## Depois ache o padrão

Com as duas listas de cima e os cinco de baixo lado a lado, procure o que separa
os grupos, e esteja disposto a concluir algo que a pessoa não vai gostar:

- **Retenção nos 3 segundos.** Se o grupo de cima e o de baixo são diferentes
  aqui, é o gancho e mais nada, e todo o resto é distração.
- **Fórmula do gancho.** Quais números do `ig-reels/hooks.json` estão nos cinco de
  cima?
- **Formato.** Reels, carrossel, imagem.
- **Tamanho.** Agrupe em menos de 15s, de 15 a 30s, de 30 a 60s, mais de 60s.
- **Tema.**
- **Se a pessoa respondeu os comentários na primeira hora.**
- **Dia e horário.** Olhe isso **por último**, e só se o resto não mostrar nada.
  Quase nunca é a causa, e é onde as pessoas querem que seja.

**Causa só com dado.** Não diga que foi o áudio, a trend, o horário ou o algoritmo
que fez o número se a planilha não mede isso. Diga o que os números mostram e que
o resto não dá pra saber.

O arquivo das fórmulas é o `hooks.json` da skill ig-reels, que fica ao lado da pasta desta skill: se esta skill está em `.../skills/ig-auditoria`, ele está em `.../skills/ig-reels/hooks.json`. Leia direto por esse caminho, sem procurar no computador.

Diga a descoberta como afirmação, com a prova junto, e diga o quanto ela é
confiável. Com 30 posts dá pra ver um padrão. Com 6 não dá, e dizer isso é melhor
que inventar um.

## A diferença que economiza meses

**Um Reels que dá view e não dá seguidor não é um Reels que falhou.** Um Reels que
não dá view é problema de gancho. Separe os dois antes de recomendar qualquer
coisa. E antes de chamar de problema de perfil, compare com os outros posts da
mesma conta, porque o perfil é o mesmo em todos: olhe o seguidor por quem chegou
de fora de cada um. Se os outros convertem e só esse não (6,2% num post, 0,11% no
outro), o problema é o post, não a bio. Só quando quase todos os posts com muito
alcance de fora convertem pouco, pare de reescrever gancho e vá pra ig-perfil.

## Saída

```
AUDITORIA  ·  31 posts  ·  12/06 a 05/09  ·  mediana de 4.100 views
A CONTA    múltiplo = views ÷ mediana: 74.600 ÷ 4.100 = 18,2x
           envio por alcance = envios ÷ alcance: 121 ÷ 3.880 = 3,12%

OS 5 DE CIMA PELO MÚLTIPLO
  18,2x  o orçamento perdido (#1 Confissão do Prejuízo)  74.600 views  62% de fora  retenção 3s 71%  128 envios   41 seguidores
   6,4x  a multa do contrato (#3 Ninguém Te Conta)       26.300 views  48% de fora  retenção 3s 64%   71 envios   88 seguidores
  ...

OS 5 DE CIMA POR ENVIO E SEGUIDOR POR ALCANCE
  3,12% envio  2,96% seguidor  o print do cliente (#6 O Comprovante)  5.200 views  1,3x  121 envios  115 seguidores
  ...

OS 5 DE BAIXO PELO MÚLTIPLO
  0,29x  as 7 ferramentas, carrossel (#11 Lista com Favorito)  1.200 views  9% de fora  retenção sem dado  2 envios  0 seguidores
  ...

O QUE OS DADOS DIZEM
1. A retenção nos 3 segundos é a história inteira. Os cinco de cima pelo múltiplo
   têm 66% de média, os de baixo 33%. Tudo o mais com que você se preocupa vem
   depois dos dois primeiros segundos.
2. Os posts em que quem se deu mal foi você: média de 8,1x contra 0,9x de todo o
   resto. n=5. O sinal mais forte aqui, e com folga.
3. O orçamento perdido deu 18,2x e só 41 seguidores, mas não é a bio: o mesmo
   perfil fez seguir 6,2% de quem chegou de fora no print do cliente, contra 0,11%
   nesse. O post trouxe gente que não quis ficar.
4. O dia da semana não mostra nada. As médias de terça e sexta estão dentro do
   ruído. Pare de mexer nisso.

PARE: listas de ferramentas.
FAÇA MAIS: os posts com um custo que você pagou e um número junto.
```

O `#N` é o número da fórmula no `hooks.json`, do registro.md ou da sua leitura da
primeira frase (aí diga que é leitura), nunca a linha do arquivo. Sem fórmula, fica
só o tema. Onde não tem dado, escreva "sem dado", nunca traço.

Depois passe as conclusões pra ig-semana, pra semana seguinte ser montada com a
prova da própria pessoa em vez do padrão, e pra ig-virais, pro arquivo de virais
ser filtrado pelas fórmulas que funcionam pra esta conta especificamente.

## O humanizador (ig-humano)

A resposta passa pelo humanizador antes de ir pra pessoa: grave ela inteira num
arquivo, do jeito que ela vai ler. Ele fica na pasta `ig-humano`, ao lado da
pasta desta skill: se esta skill está em `.../skills/ig-auditoria`, ele está em
`.../skills/ig-humano/`. Rode com o caminho completo:

```bash
python3 .../skills/ig-humano/humanize.py auditoria.txt -o limpo.txt --relatorio
python3 .../skills/ig-humano/detect.py auditoria.txt limpo.txt
```

(No Windows, `python`; se não existir, `uv run --no-project python`.) Reescreva à
mão as estruturas que ele apontar e leve pro seu texto as trocas do relatório: o
limpo.txt junta os espaços das colunas, então as tabelas vão com o alinhamento do
`contas.py`. Os títulos em maiúscula do bloco (AUDITORIA, OS 5 DE CIMA, PARE, FAÇA
MAIS) são o formato: o aviso de caixa alta neles não conta. Se a nota pedir VOZ,
escreva O QUE OS DADOS DIZEM falando com ela (você, pra, as palavras do voz.md),
com os números do `contas.py` e nenhum a mais. Na sua própria resposta pra pessoa,
em português do Brasil simples, também nada de travessão.
