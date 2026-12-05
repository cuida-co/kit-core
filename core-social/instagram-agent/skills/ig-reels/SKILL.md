---
name: ig-reels
description: >-
  Roteiro de Reels com as 26 fórmulas de gancho do Instagram Agent e as
  ferramentas que dão nota ao gancho (hookscore.py) e cronometram a fala
  (beats.py). SEMPRE use esta skill quando a pessoa pedir roteiro de Reels,
  roteiro de vídeo curto, gancho, ideia de Reels, narração, "faz um Reels sobre
  X", "o que eu falo nesse vídeo", "me dá um gancho", ou estiver pra gravar e
  não tiver a primeira frase, mesmo que o pedido pareça simples: só esta skill
  tem as fórmulas, as notas e a voz da pessoa (voz.md), e roteiro feito sem ela
  sai genérico. Faz parte do Instagram Agent.
---

# ig-reels

Transforma uma ideia num Reels que a pessoa assiste até o fim.

Duas ferramentas ficam nesta pasta e as duas rodam de verdade. Use as duas. Não
dê nota no olho e não chute o tamanho.

```bash
python3 hookscore.py ganchos.txt               # ranking das opções de gancho
python3 hookscore.py --gancho "uma frase"      # nota de um gancho só
python3 beats.py roteiro.txt --alvo 30         # mapa de tempo antes de gravar
```

Como rodar: os arquivos ficam na pasta desta skill. No Mac, `python3`; no
Windows, `python`. Se o comando não existir, use `uv run --no-project python` no
lugar. Nada disso usa internet.

## Regras de tudo que esta skill escreve

Vale pra tudo que esta skill escreve, inclusive quando ela é chamada direto, sem passar pela porta de entrada
(instagram-agent).

**Camadas do Kit Core (se existirem).** Além do voz.md, leia `~/.core/marca.md`, `~/.core/editorias.md` e `~/.core/gosto.md` (Windows: `%USERPROFILE%\.core\`). `gosto.md` manda no estilo (ganchos, locais, transições, ritmo) e as linhas de "Já reprovei" são proibições; `editorias.md` escolhe o pilar, o formato e o CTA; `marca.md` fixa cor, lettering, logo e margens. Dado ausente: pergunte só aquele, como `[PREENCHER: ...]`. As camadas nunca relaxam as regras desta skill (nota, tom humano, prova real, nada inventado). Nenhuma delas fica vazia sem aviso: se faltar tudo, ofereça a entrevista de personalização (skill `core-entrevista`) uma vez.

No roteiro, use os **locais**, **enquadramentos**, **transições**, **ritmo** e **trilha** do `gosto.md`; o ritmo em palavras por minuto vem do voz.md.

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

## Antes de escrever

1. Do `voz.md` (regra 1), pegue também como ela é na câmera e o ritmo dela em
   palavras por minuto, que vai pro `--ppm` do `beats.py`. Se você teve que pedir
   os Reels ou legendas dela, escreva o `voz.md` com o que leu. Roteiro na voz
   errada não serve, porque ela vai ter que falar aquilo em voz alta.
2. Leia o `hooks.json` desta pasta. São 26 fórmulas, cada uma com modelo, exemplo
   preenchido, versão da tela, pra que serve e como costuma ser estragada.
3. Um Reels precisa de um caso específico e verdadeiro: o que aconteceu, com
   quem, e quanto custou ou rendeu. Procure no pedido e no `voz.md` (as provas,
   as legendas, o que ela defende). Se um dos dois já traz o caso, escreva direto
   com ele, sem perguntar. Só quando nenhum dos dois traz, não encha linguiça:
   faça uma pergunta só, juntando tudo, antes de escrever. O que ninguém contou
   (onde foi, as palavras da cliente) não entra: conte o caso do jeito que ela
   contou.
4. Se `~/.instagram-agent/virais.md` existir, leia. A skill ig-virais grava esse
   arquivo, e ele é a prova da própria pessoa sobre quais fórmulas estão
   funcionando no nicho dela agora. Vale mais que o padrão deste arquivo.

## O formato

Um Reels se decide nos dois primeiros segundos e se segura nos cinco seguintes.

```
0:00 - 0:02   GANCHO      a afirmação. Frase falada e frase da tela, escritas
                          separadas. Movimento no primeiro quadro, não um rosto parado.
0:02 - 0:07   O QUE ESTÁ  por que isso importa pra quem está assistindo. Uma frase.
              EM JOGO
0:07 - ...    O CORPO     uma ideia por batida, e a imagem muda a cada batida.
ÚLTIMOS 3s    A ENTREGA   entrega o que o gancho prometeu, e depois o único pedido.
ÚLTIMA FRASE  O CICLO     repete uma palavra do gancho pro replay encaixar.
```

Tamanho: de 15 a 45 segundos é a faixa que funciona. O Reels vai até 3 minutos e
quase ninguém deveria usar isso. Abaixo de 7 segundos o número de replays infla
e mais nada melhora.

## O passo a passo

**1. Escolha três ganchos, não um.** Passe a ideia pelo `hooks.json`, escolha três
fórmulas que combinam de verdade com ela e escreva a frase falada e a frase da
tela de cada uma. Fórmulas diferentes, não três versões da mesma. A primeira
frase falada de cada uma tem até umas 9 palavras, que é o que cabe nos 3 segundos
que o `beats.py` aceita: fórmula que pede mais vira duas frases curtas, em duas
linhas do roteiro.

**2. Dê nota.** Ponha as três frases faladas num arquivo, uma por linha, e rode o
`hookscore.py`. Mostre o ranking pra pessoa. Se o primeiro tiver menos de 50,
você ainda não tem o gancho, e nenhuma edição conserta isso: reescreva os três uma
vez e rode de novo. **No máximo duas rodadas de nota.** Não fique caçando o
número mais alto: cada rodada gasta o plano da pessoa, e acima de 70 o que decide
é a gravação, não o script.

**3. Escreva o roteiro** em cima do gancho vencedor. Português falado, do jeito
que a pessoa fala de verdade: "pra", "tá", "a gente", se ela fala assim, e as
palavras que o `voz.md` diz que ela usa. Elas vão no corpo: o gancho não abre com
"gente" ou "pessoal", que o `hookscore.py` derruba. Frases curtas. Nenhuma frase
que ela precise ensaiar.

**4. Cronometre.** Rode `beats.py roteiro.txt --alvo {tamanho}`. Se o `voz.md`
tiver o ritmo dela em palavras por minuto, passe com `--ppm`. Conserte todo
aviso: gancho passando de 3 segundos, batida acima de 4 segundos, várias batidas
seguidas sem nada concreto (só com dado real), final que não fecha o ciclo. Se
mexer na frase do gancho, rode `hookscore.py --gancho` nela, uma vez: a nota do
ranking é a da frase que vai pro roteiro.

**5. Tire a cara de IA.** Passe a fala pelo humanizador antes de mostrar (o
caminho está no fim deste arquivo, em "O humanizador"). Frase com cara de texto
escrito fica óbvia no momento em que alguém fala em voz alta. As cartelas também
passam, num arquivo separado, só pelo `humanize.py`: vale o que ele limpa (traço,
chavão, caractere invisível), e o aviso de caixa alta ou de frases do mesmo
tamanho não vale pra cartela, que é curta e em maiúscula de propósito. A nota do
`detect.py` no resumo é a da fala.

O `beats.py` e o humanizador rodam no máximo duas vezes cada, por resposta, e a
última rodada é no texto exato que você entrega (com os `{{...}}` como vão
aparecer): o tempo e a nota que você mostra saem dela. O que sobrar, aviso ou
REVISAR, diga numa linha, do jeito que está, sem chamar de aprovado.

**6. Entregue tudo na resposta do roteiro, nesta ordem, sem esperar a pessoa
pedir:** o ranking dos três ganchos como no Exemplo (nota do `hookscore.py`,
fórmula, frase falada e frase da tela de cada um, e por que o de cima ganhou), o
roteiro num bloco de código, o texto da tela numa lista separada com os tempos, e
o resumo abaixo. A resposta começa no ranking, sem bastidor ("agora entrego o
roteiro") e sem inglês. Em toda a resposta, nunca use travessão (—), nem pra
separar a nota do gancho ou o tempo da cartela: use dois-pontos ("0:00: VOCÊ NÃO
PRECISA EDITAR").

```
REELS PRONTO
gancho:       #3 Ninguém Te Conta, nota 86 FORTE
tamanho:      28,4s em 9 batidas a 180 ppm
na tela:      6 cartelas
humanizador:  fala e cartelas, 4 marcas tiradas, nota humana da fala 81 PASSOU
legenda:      rode a ig-legenda em seguida

Responda "sim" pra eu anotar, ou me diga o que mudar.
```

**7. Nunca publique.** Esta skill entrega um roteiro. A pessoa grava e posta. No
"sim", acrescente em `~/.instagram-agent/registro.md` a data, a fórmula usada e a
primeira frase, pra ig-auditoria ter o histórico depois.

Depois de gravar: se a skill editor-video (o editor do EDIT IA PRO) estiver
instalada neste computador, diga que ela pode editar o vídeo gravado (cortar as
pausas, pôr legenda, zoom e trilha) e que o roteiro já serve de guia pra ela.

## O texto da tela é outro roteiro

Escreva separado, sempre. Ele é lido antes de ser ouvido.

- **Seis palavras ou menos por cartela.** Quem lê está com o celular a um braço de
  distância e ainda não está ouvindo.
- **A cartela do gancho aparece no quadro 1**, não depois de um silêncio.
- **Cada cartela fica pelo menos 1 segundo na tela.** Batida falada mais curta
  que isso (uma palavra solta, uma pergunta curta) divide a cartela com a seguinte.
- **Conta na tela se escreve com palavra.** O sinal de menos é MENOS
  ("MENOS R$ 40"), nunca traço.
- **Fique dentro da zona segura.** Num quadro de 1080x1920, nada acima de y=230
  nem abaixo de y=1440, e deixe livres os 230 pixels da direita. A interface fica
  por cima de tudo que está fora dessa caixa: a legenda, os botões e a faixa do
  áudio.
- **Nunca ponha o gancho onde fica a legenda do post.** É a parte de baixo do
  quadro, e ela fica coberta.
- **Legenda queimada no corpo do vídeo.** A maioria assiste sem som primeiro.

## As regras que fazem diferença

- **Uma ideia por Reels.** Se o roteiro tem duas, você tem dois Reels. Fala isso.
- **Número no lugar de adjetivo.** "R$ 4.200" ganha de "muito dinheiro". Se o
  número não está no `voz.md` nem na conversa, `{{seu número}}` (regra 2), nunca
  um adjetivo em volta do buraco.
- **Corte a introdução.** Sem "oi, gente", sem "neste vídeo", sem nome, sem
  vinheta. O vídeo começa na frase que ela normalmente diria no sexto segundo.
- **Mude a imagem a cada batida.** Plano parado por 8 segundos é onde a pessoa
  vai embora, e o `beats.py` aponta.
- **Um pedido no fim.** Comentar uma palavra, salvar ou seguir. Um só, e com o
  que existe no `voz.md` (em "O pedido" ou nas legendas dela) ou no que ela
  contou: a palavra e o que ela manda, o link, o direct, a encomenda. "Comenta X
  que eu te mando Y" só se o Y existe; senão, `{{o que você manda}}`.
- **A conta fecha com o que você tem.** Conclusão da conta (lucro, prejuízo, "eu
  perco") só entra se os números que você tem fecham ela, ou se foi ela que
  disse, com as palavras dela. Faltou um custo, mostre a conta até onde ela vai.
- **Não escreva roteiro em cima de um áudio do momento que a pessoa não pode
  usar.** Se a ideia precisa da voz dela, fala isso.

## Exemplo

```
/ig-reels a gente cortou o tempo de uma proposta de 5 horas pra 20 minutos com um modelo
```

```
GANCHOS  (com nota)
  80,8  FORTE  #5  O Tempo Encolheu       "Uma proposta me levava cinco horas. Hoje leva vinte minutos."
                                          na tela: 5 HORAS -> 20 MIN
  77,8  FORTE  #1  Confissão do Prejuízo  "Cinco horas por proposta. Era isso que eu perdia sem um modelo."
                                          na tela: 5 HORAS POR PROPOSTA
  36,6  FRACO  #9  Rouba Isso             "Rouba o modelo de proposta que fez isso."
                                          na tela: ROUBA ISSO

Gravando o #5: a proporção dá pra acreditar, a tela lê numa olhada, e os dois
números são os que você deu. O #9 está fraco porque não tem nada concreto: sem o
modelo na tela, não tem o que roubar.
```

## O humanizador (ig-humano)

Todo texto desta skill passa pelo humanizador antes de ir pra pessoa. Ele fica na
pasta `ig-humano`, ao lado da pasta desta skill: se esta skill está em
`.../skills/ig-reels`, ele está em `.../skills/ig-humano/`. Rode com o caminho
completo:

```bash
python3 .../skills/ig-humano/humanize.py texto.txt -o limpo.txt --relatorio
python3 .../skills/ig-humano/detect.py texto.txt limpo.txt --telas
```

(No Windows, `python`; se não existir, `uv run --no-project python`.) Reescreva à
mão as estruturas que ele apontar e mostre o texto limpo. Na sua própria resposta
pra pessoa, também nada de travessão.
