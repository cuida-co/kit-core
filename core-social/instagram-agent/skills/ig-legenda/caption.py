#!/usr/bin/env python3
"""
caption.py - confere a legenda do Instagram e mostra exatamente o que o feed
mostra antes do "... mais".

O Instagram mostra uns 125 caracteres da legenda no feed e esconde o resto
atrás de um toque. Quase toda legenda que falha, falha ali: o gancho está na
terceira frase, a primeira linha é um cumprimento ou tudo abre com hashtag.
Este script mostra essa janela numa caixa, pra você ler como um desconhecido
rolando o feed, e depois confere as coisas que valem a pena conferir.

O corte de 125 caracteres é aproximado. O número real muda com o celular, o
tamanho da letra e onde caem as quebras de linha, e é por isso que você quer
folga, não uma legenda calculada pra terminar no 125. Teste um corte mais
apertado com --corte.

Com --trabalho A (o Reels já traz o gancho), a linha 1 tem que ser o pedido, e a
conferência reprova se não for. Com --trabalho B (a legenda é o conteúdo), confere
se a parte visível tem algo concreto, como gancho.

Uso
  python3 caption.py legenda.txt
  python3 caption.py legenda.txt --trabalho A --palavras "edição de vídeo,vídeo com IA"
  python3 caption.py legenda.txt --json
"""

import argparse
import json
import re
import sys
import textwrap
import unicodedata

for _fluxo in (sys.stdout, sys.stderr):
    try:
        _fluxo.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

LIMIT = 2200             # o limite de caracteres da legenda no Instagram.
TRUNCATE = 125           # mais ou menos onde o feed corta pro "... mais".
HASHTAG_LIMIT = 5        # o teto por post ou Reels desde 18/12/2025 (antes eram 30),
                         # anunciado pela conta @Creators: usar menos hashtags
                         # (até 5) e mais específicas melhora o desempenho.

HASHTAG_RE = re.compile(r"(?:^|\s)(#\w+)")
MENTION_RE = re.compile(r"(?:^|\s)(@[\w.]+)")
LINK_RE = re.compile(r"https?://\S+|\bwww\.\S+"
                     r"|\b[a-z0-9-]+\.(?:com\.br|com|br|co|io|net|org|ai|app|me|la)\b(?:/\S*)?",
                     re.IGNORECASE)
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿←-⇿️]")
CONCRETE_RE = re.compile(r"(?:R|US)?\$\s?\d|\b\d[\d.,]*\b|(?<![.!?]\s)(?<!^)\b[A-ZÀ-ÖØ-Þ][a-zß-öø-ÿ]{2,}\b",
                         re.MULTILINE)

ASKS = [
    (re.compile(r"(?i)\bcoment[ae](?:m)?\s+(?:a palavra\s+|aqui\s+)?[\"“']?(?-i:[A-ZÀ-Þ0-9]{2,})\b"),
     "comentar uma palavra"),
    (re.compile(r"(?i)\b(?:me chama|me manda|manda|chama|fala comigo)\b[^.!?\n]{0,15}\b(?:no )?(?:direct|dm|inbox|privado)\b"
                r"|\bme (?:manda|mande) (?:uma )?mensagem\b"), "chamar no direct"),
    # O pedido de quem vende por encomenda: "Encomenda pelo direct até quinta", "separa o seu".
    (re.compile(r"(?i)\b(?:encomend[ae]|pe(?:de|[çc]a)|fa(?:z|[çc]a) (?:o )?(?:seu )?pedido)\b[^.!?\n]{0,25}"
                r"\b(?:pelo|no|na) (?:direct|dm|inbox|privado)\b"
                r"|\b(?:separ[ae]|garant[ae]|reserv[ae])\s+(?:j[áa]\s+)?(?:o|a)\s+(?:seu|sua|teu|tua)\b"),
     "encomendar"),
    (re.compile(r"(?i)\bsalv[ae]\b[^.!?\n]{0,12}\b(?:post|v[íi]deo|reels|isso|esse|este|carrossel)\b"),
     "salvar"),
    (re.compile(r"(?i)\b(?:compartilh[ae]|manda|mande|envi[ae])\b[^.!?\n]{0,10}\b(?:pra|para)\s+(?:algu[ée]m|um amigo|uma amiga|quem|aquele|aquela)\b"),
     "mandar pra alguém"),
    (re.compile(r"(?i)(?<!#)\b(?:segue|siga|me segue|me siga)\b"), "seguir"),
    (re.compile(r"(?i)\bcoment[ae]m?\s+(?:aqui\s+)?(?:embaixo|abaixo)\b"), "comentar"),
    (re.compile(r"(?i)\blink na (?:minha )?bio\b"), "link na bio"),
    (re.compile(r"(?i)\b(?:arrasta|arraste|desliza|deslize)\b[^.!?\n]{0,12}\b(?:pro lado|para o lado|pra cima|pra esquerda|pro pr[óo]ximo)\b"),
     "arrastar pro lado"),
    (re.compile(r"(?i)\bme (?:conta|diz|fala)\b|\bo que voc[êe] (?:acha|faria)\b|\bqual (?:voc[êe]|vc)\b"),
     "responder uma pergunta"),
]

FILLER_TAGS = {"#viral", "#viralizar", "#viralizou", "#fyp", "#foryou", "#foryoupage",
               "#paravoce", "#paravocê", "#explore", "#explorar", "#explorepage",
               "#trending", "#tendencia", "#tendência", "#instagood", "#love", "#amor",
               "#follow", "#segue", "#sigam", "#like4like", "#curtir", "#reels",
               "#reelsinstagram", "#reelsbrasil", "#viralreels", "#instadaily", "#brasil"}


def sem_acento(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto)
                   if unicodedata.category(c) != "Mn")


def visible_window(text, cut):
    """O que o feed mostra. O Instagram corta no meio da palavra, então aqui também."""
    flat = text.strip()
    return flat if len(flat) <= cut else flat[:cut]


def render_box(window, truncated, out=sys.stdout, width=52):
    print("\n  O QUE O FEED MOSTRA", file=out)
    print("  +" + "-" * (width + 2) + "+", file=out)
    lines = []
    for raw in window.split("\n"):
        lines.extend(textwrap.wrap(raw, width) or [""])
    for line in lines[:8]:
        print(f"  | {line:<{width}} |", file=out)
    tail = "... mais" if truncated else "(a legenda inteira cabe)"
    print("  +" + "-" * (width + 2 - len(tail) - 2) + f" {tail} " + "+", file=out)


def analyse(text, cut=TRUNCATE, keywords=None, trabalho=None):
    trabalho = (trabalho or "").strip().upper() or None
    text = text.rstrip()
    stripped = text.strip()
    chars = len(stripped)
    lines = [l for l in stripped.split("\n")]
    first_line = lines[0].strip() if lines else ""
    tags = HASHTAG_RE.findall(stripped)
    mentions = MENTION_RE.findall(stripped)
    links = LINK_RE.findall(stripped)
    emoji = EMOJI_RE.findall(stripped)
    window = visible_window(stripped, cut)
    truncated = chars > cut
    asks = [name for pattern, name in ASKS if pattern.search(stripped)]
    filler = [t for t in tags if t.lower() in FILLER_TAGS]
    keywords = [k.strip() for k in (keywords or []) if k.strip()]

    checks = []

    def add(name, status, detail):
        checks.append({"item": name, "status": status, "detalhe": detail})

    add("TAMANHO", "FALHA" if chars > LIMIT else "OK",
        f"{chars} / {LIMIT} caracteres" + (f", {chars - LIMIT} acima do limite"
                                           if chars > LIMIT else ""))

    if not first_line:
        add("PRIMEIRA LINHA", "FALHA", "a legenda abre com uma linha em branco")
    elif first_line.startswith("#") or first_line.startswith("@"):
        add("PRIMEIRA LINHA", "FALHA",
            "abre com hashtag ou menção, justo na posição que vale uma frase")
    elif len(first_line) > cut:
        add("PRIMEIRA LINHA", "AVISO",
            f"{len(first_line)} caracteres, então é cortada no {cut} no meio da ideia. "
            "Tudo bem se o corte for um suspense, ruim se cair no meio de uma explicação")
    else:
        add("PRIMEIRA LINHA", "OK", f"{len(first_line)} caracteres, aparece inteira")

    if trabalho == "A":
        # O vídeo já prendeu: a linha 1 não é um segundo gancho, é o pedido.
        pedido_l1 = [name for pattern, name in ASKS if pattern.search(first_line)]
        if pedido_l1:
            add("PEDIDO NA LINHA 1", "OK", f"Trabalho A: a linha 1 é o pedido ({pedido_l1[0]})")
        else:
            add("PEDIDO NA LINHA 1", "FALHA", "Trabalho A: a linha 1 tem que ser o pedido e não tem "
                                              "nenhum. Recontar o vídeo aqui é escrever o B")
    else:
        add("GANCHO CONCRETO", "OK" if CONCRETE_RE.search(window) else "AVISO",
            f"{len(CONCRETE_RE.findall(window))} número(s) ou nome(s) na parte visível"
            + ("" if CONCRETE_RE.search(window) else ", nada que dê pra conferir antes do toque"))

    if len(tags) > HASHTAG_LIMIT:
        add("HASHTAGS", "FALHA", f"{len(tags)} hashtags, acima do teto de {HASHTAG_LIMIT} do Instagram. "
                                 "As que passam da quinta não contam e o bloco parece antigo"
            + (f". Corta primeiro as genéricas: {', '.join(filler)}" if filler else ""))
    elif len(tags) == HASHTAG_LIMIT and filler:
        add("HASHTAGS", "AVISO", f"{len(tags)} hashtags, no teto, e {len(filler)} delas genéricas. "
                                 "Gasta as cinco em assuntos")
    elif filler:
        add("HASHTAGS", "AVISO", f"{len(tags)} hashtags, {len(filler)} delas genéricas "
                                 f"({', '.join(filler[:3])}). Essas não descrevem nada")
    else:
        add("HASHTAGS", "OK", f"{len(tags)} hashtag(s)" + (f": {' '.join(tags)}" if tags else ""))

    if not tags:
        add("LUGAR DAS TAGS", "OK", "nenhuma hashtag pra posicionar")
    elif any(re.search(r"(?:^|\s)" + re.escape(t) + r"\b", window) for t in tags):
        add("LUGAR DAS TAGS", "AVISO", "tem hashtag dentro da parte visível, "
                                       "gastando espaço do feed com etiqueta")
    else:
        add("LUGAR DAS TAGS", "OK", "as hashtags estão depois do corte")

    add("LINKS", "AVISO" if links else "OK",
        f"{len(links)} link(s) na legenda, e legenda não é clicável. "
        f"Leva pra bio ou pro direct" if links else "nenhum link morto no texto")

    if len(asks) == 1:
        add("UMA CHAMADA", "OK", f"uma chamada: {asks[0]}")
    elif not asks:
        add("UMA CHAMADA", "AVISO", "nenhuma chamada. Decide pra que serve este post")
    else:
        add("UMA CHAMADA", "AVISO", f"{len(asks)} chamadas ({', '.join(asks)}). "
                                    "Duas chamadas é o mesmo que nenhuma")

    density = len(emoji) * 100 / max(chars, 1)
    add("EMOJI", "AVISO" if density > 4 else "OK",
        f"{len(emoji)} emoji, {density:.1f} a cada 100 caracteres"
        + (", parece enfeite" if density > 4 else ""))

    if keywords:
        low = sem_acento(stripped.lower())
        janela = sem_acento(window.lower())
        found = [k for k in keywords if sem_acento(k.lower()) in low]
        missing = [k for k in keywords if sem_acento(k.lower()) not in low]
        in_window = [k for k in found if sem_acento(k.lower()) in janela]
        status = "OK" if not missing else ("AVISO" if found else "FALHA")
        add("TERMOS DE BUSCA", status,
            f"{len(found)}/{len(keywords)} presentes"
            + (f", {len(in_window)} na parte visível" if found else "")
            + (f". Faltam: {', '.join(missing)}" if missing else ""))

    fails = sum(1 for c in checks if c["status"] == "FALHA")
    warns = sum(1 for c in checks if c["status"] == "AVISO")
    verdict = "CORRIGIR" if fails else ("REVISAR" if warns else "PRONTA")

    return {
        "trabalho": trabalho,
        "caracteres": chars, "limite": LIMIT, "corte": cut,
        "visivel": window, "cortada": truncated,
        "caracteres_primeira_linha": len(first_line),
        "hashtags": tags, "mencoes": mentions, "links": links,
        "emoji": len(emoji), "chamadas": asks,
        "itens": checks, "veredito": verdict,
    }


def render(a, out=sys.stdout):
    head = (f"LEGENDA  ·  {a['caracteres']} / {a['limite']} caracteres  ·  "
            f"{len(a['hashtags'])} hashtags  ·  {len(a['chamadas'])} chamada(s)")
    print("\n" + head, file=out)
    print("=" * max(len(head), 62), file=out)
    render_box(a["visivel"], a["cortada"], out=out)
    print("", file=out)
    for c in a["itens"]:
        print(f"  {c['status']:<5} {c['item']:<17} {c['detalhe']}", file=out)
    print("-" * max(len(head), 62), file=out)
    print(f"  VEREDITO  {a['veredito']}\n", file=out)


def main():
    ap = argparse.ArgumentParser(description="Confere a legenda do Instagram.")
    ap.add_argument("input", nargs="?", default="-", help="arquivo da legenda, ou -")
    ap.add_argument("--corte", "--truncate", dest="corte", type=int, default=TRUNCATE,
                    help=f"caracteres mostrados antes do '... mais' (padrão {TRUNCATE})")
    ap.add_argument("--palavras", "--keywords", dest="palavras", default="",
                    help="termos de busca separados por vírgula")
    ap.add_argument("--trabalho", choices=["A", "B", "a", "b"],
                    help="A: o vídeo já prendeu e a linha 1 é o pedido. B: a legenda é o conteúdo "
                         "e a linha 1 é o gancho")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    a = analyse(raw, cut=args.corte, keywords=args.palavras.split(","), trabalho=args.trabalho)
    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    sys.exit(0 if a["veredito"] == "PRONTA" else 1)


if __name__ == "__main__":
    main()
