# Kit Core

**Versão: core-v1.1**

Sistemas Core da Cuida Co. para usar com o Claude Code (e o Codex): imagem, filme de produto, DNA de marca, carrossel de notícia, Instagram, time de agentes e motion.

## Instalar

1. Instale o Claude Code (Mac, Linux ou Windows) pela documentação oficial.
2. Conecte o Magnific ao Claude Code (conector `claude.ai Mag`, login uma vez). Sem isso, os sistemas entregam só prompt e plano, sem imagem nem vídeo.
3. Abra a pasta `kit-core`. Há dois caminhos:
   - **Aplicativo do Claude:** clique no ícone `</>` no canto superior direito, marque **Este computador** no seletor de ambiente (seção Local) e, em **Escolha uma pasta**, selecione a `kit-core`.
   - **Terminal:** entre na pasta `kit-core` e rode `claude`.
4. Digite `/instalar`. Ele transforma cada produto numa skill em `~/.claude/skills/` (para usar em qualquer pasta) e termina com uma entrevista de 10 a 15 minutos sobre voz, marca, editorias e gosto. Pode pular camadas e refazer depois.
5. Teste: `/image um retrato numa janela com luz de fim de tarde`.

**Precisa ser local.** No aplicativo, o ambiente tem que ser **Este computador**; com o ícone de nuvem (Automático) nada é gravado. Se o `/instalar` não aparecer na lista ao digitar `/`, falta escolher a pasta `kit-core`. O `/instalar` e a entrevista gravam em `~/.claude/skills/` e `~/.core/` no seu computador. Em sessão na nuvem (Claude Code web) eles não rodam; ali só funcionam as skills de `.claude/skills/`, que carregam sozinhas ao abrir a pasta. Roteiro completo do `/instalar` em `.claude/skill-factory.md`.

## Comandos

| Comando | O que faz |
|---|---|
| `/image` | Prompt cinematográfico e render de imagem (Magnific). |
| `/product` | Campanha cinematográfica: roteiro, personagens, frames, vídeo; anúncio de produto a partir de foto. |
| `/dna` | Cria, audita e usa o DNA criativo de uma marca, com PDF. |
| `/carrossel` | Carrossel de notícia com rotina, Notion e render. |
| `/social` | Instagram Agent: Reels com nota no gancho, legenda, carrossel, stories, plano da semana, perfil, métricas, comentários, direct e humanizador. |
| `/desdobrar` | Pasta com texto + imagens vira peças para Feed, Stories e LinkedIn. |
| `/team` | Time de agentes criativos para campanha completa. |
| `/motion` | Decupagem de Reel animado e vídeo em código (Remotion): lettering, legendas por palavra e cortes nas batidas. Precisa de Node 18+ e ffmpeg. |
| `/instalar` | Instala os produtos como skills globais e termina com uma entrevista de 10 a 15 min (voz, marca, editorias, gosto) para as skills produzirem com a sua cara. |

## Estrutura

```text
Magnific (MCP):
  images_generate
    prompt:      <prompt do slide/imagem>
    referências: <até 3, cada uma com papel escrito>
    formato:     <aspect ratio> · resolução: <1k|2k|4k>
  creations_wait(<id da geração>) → URL de saída
  (antes do lote: simulate_cost e OK da pessoa)
```
