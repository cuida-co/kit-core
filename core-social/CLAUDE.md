# core-social

O core-social é o sistema de Instagram do kit. O motor padrão é o **Instagram Agent** (`instagram-agent/`): 13 skills `ig-` e uma porta de entrada que escolhe a certa. O **desdobramento** (pasta com texto + imagens vira peças para Feed, Stories e LinkedIn) é uma das funções dele.

## Como rotear

1. Leia `~/.instagram-agent/voz.md` se existir. Ali estão o nicho, o @, o que a pessoa vende e as legendas dela.
2. O pedido traz uma pasta com `.txt` e imagens, ou pede para "desdobrar", "adaptar pra cada rede" → siga `.claude/skills/desdobrar/SKILL.md` (detalhes em `.claude/skills/desdobrar/guia.md`).
3. Qualquer outro pedido de Instagram → siga `instagram-agent/skills/instagram-agent/SKILL.md`, que escolhe entre:

| Pedido | Skill |
|---|---|
| roteiro de Reels, gancho, narração | `ig-reels` |
| o que está viralizando no nicho, analisar perfil | `ig-virais` |
| legenda, hashtag | `ig-legenda` |
| carrossel de Instagram | `ig-carrossel` |
| stories, enquete, caixinha | `ig-stories` |
| bio, nome, destaques, link, nota do perfil | `ig-perfil` |
| o que postar na semana | `ig-semana` |
| tirar a cara de IA de um texto | `ig-humano` |
| comentar em post de outra pessoa | `ig-comentar` |
| responder comentários | `ig-responder` |
| direct, proposta de parceria | `ig-direct` |
| vídeo longo, live, aula ou podcast em vários posts | `ig-reaproveitar` |
| métricas, o que funcionou, por que flopou | `ig-auditoria` |

4. Abra o `SKILL.md` da skill em `instagram-agent/skills/<skill>/` e siga do começo ao fim, rodando os scripts dela com `python3` (Windows: `python`) e caminho completo. Não dê nota no olho.

## Regras

- Todo texto que vai ser postado passa pelo `ig-humano` (`humanize.py` e depois `detect.py`) antes da entrega. Vale também para as copies do desdobramento.
- No desdobramento, a legenda do Feed segue `ig-legenda` (com `caption.py`) e o roteiro dos Stories segue `ig-stories`.
- Nunca inventar número, cliente ou resultado. Faltou dado: `{{número}}` e um aviso.
- O core-social escreve, pesquisa e gera peças. Nunca publica, comenta ou manda direct, e nunca pede senha do Instagram.
- Saída do desdobramento: `{pasta-de-entrada}/desdobramento/`. As anotações do Instagram Agent (voz, virais, plano, histórico) ficam em `~/.instagram-agent/`.
- Instalação das skills `ig-` como skills globais: `python3 instagram-agent/instalar.py` (passo a passo em `instagram-agent/INSTALAR.md`). Sem instalar, leia os `SKILL.md` direto da pasta.

## Caminhos

- `SOCIAL_HOME`: esta pasta. Em uso global, resolva pelo caminho absoluto, nunca pelo diretório atual.
- Script do desdobramento: `SOCIAL_HOME/scripts/desdobrar.py`.
