#!/usr/bin/env python3
"""
beats.py - transforma o roteiro do Reels num mapa de tempo, antes de gravar.

Calcula quanto tempo cada linha leva pra ser falada, empilha tudo em minutagem
e aponta as quatro coisas que matam um Reels na edição: gancho que passa dos
três segundos, uma batida longa o bastante pra pessoa ir embora, várias linhas
seguidas sem nada concreto e um tamanho total diferente do que você queria.

Os tempos são uma estimativa pela contagem de palavras num ritmo de palavras
por minuto. Servem pra planejar a edição, não substituem gravar. Ajuste o seu
ritmo com --ppm depois de cronometrar você lendo um roteiro em voz alta: a
maioria fica entre 160 e 220, e o padrão aqui é 180.

Uso
  python3 beats.py roteiro.txt
  python3 beats.py roteiro.txt --alvo 30
  python3 beats.py roteiro.txt --ppm 200 --alvo 45
  python3 beats.py roteiro.txt --json
"""

import argparse
import json
import re
import sys
import unicodedata

for _fluxo in (sys.stdout, sys.stderr):
    try:
        _fluxo.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

WORD_RE = re.compile(r"[\w$%'’-]+")
SENT_RE = re.compile(r"[^.!?]+[.!?]*")
CONCRETE_RE = re.compile(r"(?:R|US)?\$\s?\d|\b\d[\d.,]*\b|(?<![.!?]\s)(?<!^)\b[A-ZÀ-ÖØ-Þ][a-zß-öø-ÿ]{2,}\b",
                         re.MULTILINE)
FALADOS = {
    "dois", "duas", "tres", "quatro", "cinco", "seis", "sete", "oito", "nove",
    "dez", "onze", "doze", "quinze", "vinte", "trinta", "quarenta", "cinquenta",
    "cem", "cento", "mil", "milhao", "milhoes", "metade", "dobro", "reais",
    "conto", "contos", "faturamento", "lucro", "salario",
}
STOPWORDS = {
    "o", "a", "os", "as", "um", "uma", "uns", "umas", "e", "ou", "mas", "se",
    "de", "do", "da", "dos", "das", "em", "no", "na", "nos", "nas", "num",
    "numa", "por", "pra", "pro", "para", "com", "sem", "que", "isso", "isto",
    "esse", "essa", "este", "esta", "ele", "ela", "eles", "elas", "voce",
    "voces", "vc", "eu", "me", "meu", "minha", "nao", "sim", "so", "ja", "mais",
    "muito", "tambem", "entao", "ai", "la", "aqui", "como", "quando", "onde",
    "porque", "seu", "sua", "te", "lhe", "e", "sao", "foi", "era", "ser", "ter",
    "tem", "tinha", "ta", "esta", "estou", "to", "vai", "vou", "faz", "fiz",
    "fazer", "ao", "aos", "pelo", "pela", "tudo", "todo", "toda", "agora",
}

HOOK_WINDOW = 3.0        # segundos. Depois disso o dedão já decidiu.
MAX_BEAT = 4.0           # segundos numa ideia sem mudar nada na tela.
ABSTRACT_RUN = 3         # batidas seguidas sem nada que dê pra conferir.


def sem_acento(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto)
                   if unicodedata.category(c) != "Mn")


def normaliza(texto):
    """'R$ 18.000' é uma palavra quando falado, então aqui também é uma."""
    texto = re.sub(r"(R|US)\$\s+(?=\d)", r"\1$", texto)
    return re.sub(r"(?<=\d)\.(?=\d{3}\b)", "", texto)


def words(text):
    return WORD_RE.findall(normaliza(text))


def concretos(text):
    falados = [w for w in words(text) if sem_acento(w.lower()) in FALADOS]
    # {{seu número}} no lugar do dado que falta conta como concreto, igual no detect.py:
    # o certo é marcar o buraco, nunca inventar o número.
    marcados = re.findall(r"\{\{[^{}]+\}\}", text)
    return len(CONCRETE_RE.findall(text)) + len(falados) + len(marcados)


def pretty(token):
    """Põe o ponto de milhar de volta pra mostrar."""
    return re.sub(r"(\d)(?=(\d{3})+$)", r"\1.", token)


def tc(seconds):
    m, s = divmod(seconds, 60)
    return f"{int(m)}:{s:04.1f}"


def split_beats(raw, wps):
    """Uma linha é uma batida, a não ser que a linha seja longa demais pra ser uma."""
    beats = []
    for line in [l.strip() for l in raw.splitlines()]:
        if not line:
            continue
        if len(words(line)) / wps <= MAX_BEAT * 1.5:
            beats.append(line)
            continue
        # Parágrafo longo: quebra no fim das frases pra minutagem fazer sentido,
        # e o relatório avisa que quebrou.
        parts = [p.strip() for p in SENT_RE.findall(line) if p.strip()]
        buf = ""
        for part in parts:
            candidate = (buf + " " + part).strip()
            if buf and len(words(candidate)) / wps > MAX_BEAT:
                beats.append(buf)
                buf = part
            else:
                buf = candidate
        if buf:
            beats.append(buf)
    return beats


def analyse(raw, wpm=180, target=None):
    wps = wpm / 60.0
    beats = split_beats(raw, wps)
    if not beats:
        return None

    rows, clock = [], 0.0
    for i, text in enumerate(beats):
        n = len(words(text))
        dur = n / wps
        rows.append({
            "n": i + 1,
            "inicio": round(clock, 2),
            "duracao": round(dur, 2),
            "palavras": n,
            "texto": text,
            "concreto": concretos(text),
            "rotulo": "",
            "avisos": [],
        })
        clock += dur
    total = clock

    # Marca as posições em volta das quais um Reels é montado.
    for r in rows:
        if r["n"] == 1 or r["inicio"] + r["duracao"] <= HOOK_WINDOW:
            r["rotulo"] = "GANCHO"
    # A última frase é o ciclo (repete o gancho). O pedido vem antes dela, na entrega.
    rows[-1]["rotulo"] = "CICLO" if rows[-1]["rotulo"] != "GANCHO" else "GANCHO/CICLO"
    half = total / 2
    for r in rows:
        if not r["rotulo"] and r["inicio"] <= half < r["inicio"] + r["duracao"]:
            r["rotulo"] = "MEIO"

    notes = []
    if rows[0]["duracao"] > HOOK_WINDOW:
        rows[0]["avisos"].append(f"o gancho leva {rows[0]['duracao']:.1f}s, passa dos {HOOK_WINDOW:.0f}s")
        notes.append(f"A batida 1 leva {rows[0]['duracao']:.1f}s pra ser dita. Corta pra "
                     f"{int(HOOK_WINDOW * wps)} palavras ou menos, senão o gancho chega depois "
                     "que a pessoa já decidiu.")
    if rows[0]["concreto"] == 0:
        notes.append("A batida 1 não tem número nem nome. Gancho sem nada que dê pra conferir "
                     "é o que a pessoa passa. Só dado real: faltou, {{seu número}}.")

    for r in rows:
        if r["duracao"] > MAX_BEAT:
            r["avisos"].append(f"{r['duracao']:.1f}s numa batida só")
    long_beats = [r["n"] for r in rows if r["duracao"] > MAX_BEAT]
    if long_beats:
        notes.append(f"Batida(s) {', '.join(map(str, long_beats))} passam de {MAX_BEAT:.0f}s. "
                     "Quebra a frase ou muda o que aparece na tela no meio dela. "
                     "Tela parada é onde a pessoa vai embora.")

    run, start = 0, None
    for r in rows:
        if r["concreto"] == 0:
            run += 1
            start = start if start is not None else r["n"]
            if run == ABSTRACT_RUN:
                notes.append(f"As batidas {start} a {r['n']} não têm nada concreto. "
                             "Põe um número, um nome ou um preço de verdade em uma delas, ou "
                             "mostra a coisa na tela. Sem dado real, deixa assim.")
        else:
            run, start = 0, None

    # A última linha devolve pra primeira?
    def chave(w):
        return sem_acento(w.lower())

    original = {}
    for w in words(rows[0]["texto"]):
        original.setdefault(chave(w), w)
    first = {k for k in original if k not in STOPWORDS}
    last = {chave(w) for w in words(rows[-1]["texto"]) if chave(w) not in STOPWORDS}
    loop = sorted(pretty(original[k]) for k in first & last)
    if loop:
        notes.append(f"Fecha o ciclo: a última batida repete \"{', '.join(loop[:3])}\" do gancho. "
                     "Quem assiste de novo é alcance de graça.")
    else:
        notes.append("Não fecha o ciclo. A última batida não repete nenhuma palavra do gancho, "
                     "então o vídeo termina reto. Repetir uma palavra da batida 1 é o replay "
                     "mais barato que existe.")

    if target:
        delta = total - target
        if abs(delta) <= target * 0.1:
            notes.append(f"Tamanho dentro do alvo ({total:.1f}s pra {target:g}s).")
        elif delta > 0:
            notes.append(f"{delta:.1f}s acima do alvo. Corta umas {int(delta * wps)} palavras.")
        else:
            notes.append(f"{-delta:.1f}s abaixo do alvo. Ou põe mais {int(-delta * wps)} palavras "
                         "ou grava curto mesmo. Curto quase sempre é o certo.")

    return {
        "ppm": wpm, "alvo": target,
        "total_segundos": round(total, 2),
        "total_palavras": sum(r["palavras"] for r in rows),
        "batidas": rows,
        "notas": notes,
    }


def render(a, out=sys.stdout):
    head = (f"MAPA DE TEMPO  ·  {a['total_palavras']} palavras  ·  ~{a['total_segundos']:.1f}s "
            f"a {a['ppm']:g} ppm" + (f"  ·  alvo {a['alvo']:g}s" if a["alvo"] else ""))
    print("\n" + head, file=out)
    print("=" * max(len(head), 72), file=out)
    for r in a["batidas"]:
        label = f"{r['rotulo']:<8} " if r["rotulo"] else " " * 9
        print(f"  {tc(r['inicio'])}  {r['duracao']:4.1f}s  {label}{r['texto']}", file=out)
        for f in r["avisos"]:
            print(f"  {'':>6}  {'':>5}  {'':<9}^ {f}", file=out)
    print("-" * max(len(head), 72), file=out)
    for n in a["notas"]:
        print(f"  - {n}", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Mapa de tempo do roteiro do Reels.")
    ap.add_argument("input", nargs="?", default="-", help="arquivo do roteiro, ou -")
    ap.add_argument("--ppm", "--wpm", dest="ppm", type=float, default=180,
                    help="palavras por minuto (padrão 180)")
    ap.add_argument("--alvo", "--target", dest="alvo", type=float, help="tamanho desejado, em segundos")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    a = analyse(raw, wpm=args.ppm, target=args.alvo)
    if not a:
        print("roteiro vazio", file=sys.stderr)
        sys.exit(2)
    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    sys.exit(0)


if __name__ == "__main__":
    main()
