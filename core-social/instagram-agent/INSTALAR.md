# INSTALAR.md · INSTAGRAM AGENT

Quem lê este arquivo é a IA do comprador (Claude Code ou Codex), não a pessoa. Siga do começo ao fim.

## Pra você, IA

Você vai instalar o INSTAGRAM AGENT neste computador pra uma pessoa que não é técnica: 13 skills, em português (mais uma porta de entrada que escolhe a certa), que escrevem roteiro de Reels com nota no gancho, pesquisam os Reels que estão viralizando no nicho dela, escrevem e conferem legenda, montam carrossel, stories, plano da semana, comentários, respostas e direct, dão nota pro perfil e tiram a cara de IA dos textos. Ela colou uma mensagem pedindo isso e espera que você faça tudo.

- Português do Brasil simples, frases curtas. Nunca cole comando, log ou caminho comprido na conversa.
- Nunca peça pra ela digitar comando. O máximo que ela faz é clicar em "permitir" e responder uma pergunta.
- Antes de uma etapa demorada, diga mais ou menos quanto tempo leva. Esta instalação toda leva uns 3 minutos.
- Deu erro: descubra a causa e resolva sozinho. Se em 3 tentativas não resolver, pare e mostre um texto curto pra ela mandar pro suporte, com: sistema, etapa e a mensagem de erro.
- **Não use sudo e não instale nada que peça senha de administrador.** O instalador foi feito pra não precisar.
- **Nunca peça a senha do Instagram dela.** Estas skills não entram na conta de ninguém e não publicam nada: elas escrevem e pesquisam, e quem posta é ela.

## Etapa 1 · Conferir o computador (1 minuto)

Funciona em Mac e em Windows 10 ou 11 (e também em Linux). Não roda em celular, tablet nem Chromebook: se for um desses, explique com calma que precisa ser um computador.

Precisa de uns 5 MB livres. Depois de baixado, não usa internet.

## Etapa 2 · Deixar o pacote no lugar certo (1 minuto)

A pasta final tem que ser `INSTAGRAM-AGENT` dentro da pasta pessoal dela (no Mac, `~/INSTAGRAM-AGENT`; no Windows, `%USERPROFILE%\INSTAGRAM-AGENT`).
- Se ela mandou um link, baixe o zip pelo terminal com curl (no Windows, `curl.exe`), não pelo navegador.
- Se ela disse que já baixou, procure `INSTAGRAM-AGENT*.zip` em Downloads e, se não achar, na Mesa. Não achou: peça pra ela dizer onde salvou.
- Descompacte (no Mac, `ditto -x -k`; no Windows, `tar -xf`) e mova a pasta pra dentro da pasta pessoal. Se já existir uma `INSTAGRAM-AGENT` antiga, troque pela nova.
- No Mac, o sistema pode perguntar se o app pode acessar a pasta Downloads. Diga pra ela clicar em "Permitir".
- No Codex do Windows, se der acesso negado ou "sem internet", peça pra ela trocar o modo de permissão (embaixo da caixa de mensagem) pra "Acesso total" (pode aparecer como "Full access") e tente de novo.

## Etapa 3 · Achar um Python (1 minuto)

As skills são Python puro, sem nenhuma dependência. Precisa de um Python 3.8 ou mais novo. Nesta ordem:

1. Se o comando `uv` existe (quem tem o EDIT IA PRO já tem, em `~/.local/bin/uv` no Mac e `%USERPROFILE%\.local\bin\uv.exe` no Windows), use ele: `uv run --no-project python`.
2. Senão, no Mac, use `python3`, mas só se `xcode-select -p` responder um caminho (sem isso, chamar o `python3` abre uma janela pedindo pra instalar as ferramentas da Apple; não faça isso). No Windows, use `python` ou `py`, se responderem 3.8 ou mais novo (o `python` que abre a Microsoft Store não conta).
3. Se nada disso existir, instale o uv, que não pede senha:
   - Mac: `curl -LsSf https://astral.sh/uv/install.sh | sh`
   - Windows (PowerShell): `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`

   Depois, até o fim desta instalação, use o caminho completo do uv, porque o terminal atual ainda não enxerga o PATH novo.

## Etapa 4 · Rodar o instalador (menos de 1 minuto)

Dentro da pasta `INSTAGRAM-AGENT`, rode o `instalar.py` com o Python da Etapa 3. Com o uv:

```
uv run --no-project python instalar.py
```

Ele faz tudo sozinho, sem senha: instala as 13 skills (ig-reels, ig-virais, ig-legenda, ig-carrossel, ig-stories, ig-perfil, ig-semana, ig-humano, ig-comentar, ig-responder, ig-direct, ig-reaproveitar e ig-auditoria) e a porta de entrada delas (instagram-agent) no Claude Code e no Codex, cria a pasta `~/.instagram-agent` com o modelo do `voz.md` e testa as 7 ferramentas.

Leia o resumo no fim. Todas as linhas têm que estar "ok". Se alguma disser "falta", leia a nota, resolva e rode de novo.

## Etapa 5 · A voz dela (opcional, 2 minutos)

Todo roteiro e toda legenda saem na voz dela, pelo arquivo `~/.instagram-agent/voz.md`. Peça numa mensagem só, assim:

"Pra tudo sair com o seu jeito de falar, me manda: o seu @ do Instagram, o que você vende e pra quem, e cola aqui duas ou três legendas que você escreveu (ou o que você fala em um Reels seu). Se preferir fazer isso depois, é só falar que eu pulo."

Com a resposta, preencha o `voz.md` (quem ela é, como fala, palavras que usa, o pedido que ela faz no fim dos vídeos). Não invente nada que ela não disse: o que faltar, deixe em branco. Se ela pular, tudo bem: as skills perguntam na primeira vez que precisarem.

## Etapa 6 · Explicar o uso (na última mensagem desta conversa)

Em até 6 linhas:
- Pra usar, abra uma conversa NOVA (as skills só aparecem em conversa nova) e comece o pedido com "Usa o Instagram Agent:". Sem isso, a IA às vezes responde sozinha, sem as fórmulas e sem as notas.
- Roteiro: "Usa o Instagram Agent: faz um roteiro de Reels sobre ...". Ele traz três ganchos com nota, o texto falado e o que escrever na tela.
- Pesquisa: "Usa o Instagram Agent: acha os Reels que estão viralizando no meu nicho". Ela fica logada no Instagram no navegador dela; a IA só lê, no ritmo de uma pessoa.
- Também: "escreve a legenda desse Reels", "monta a minha semana no Instagram", "dá uma nota pro meu perfil" (mandando o print), "tira a cara de IA desse texto", sempre começando com "Usa o Instagram Agent:".
- Ele escreve e pesquisa; quem posta é ela. Nunca pede a senha do Instagram e nunca publica sozinho.
- Se o EDIT IA PRO estiver instalado neste computador: depois de gravar o Reels, é só pedir pro editor editar o vídeo.
