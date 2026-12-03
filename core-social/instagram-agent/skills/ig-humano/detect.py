#!/usr/bin/env python3
"""
detect.py - um painel de cinco critérios que dá nota pra quanto um rascunho
parece escrito por máquina.

O que é: cinco regras simples, no estilo dos sinais que os detectores públicos
de IA medem: variação do tamanho das frases, coisa concreta, chavão, marca
tipográfica e voz. Toda nota é calculada no seu computador, só com o texto.
Nada sai daqui.

O que NÃO é: GPTZero, Originality, Copyleaks, Winston ou Turnitin. Não chama
esses serviços e não promete o veredito deles. Pega as coisas em que todos eles
reparam, e por isso consertar costuma mexer nos números deles também. Mas a
única afirmação honesta é a desta linha.

Cada critério dá uma nota HUMANA de 0 a 100. Quanto maior, melhor.

Uso
  python3 detect.py rascunho.txt
  python3 detect.py rascunho.txt --json
  python3 detect.py antes.txt depois.txt      # compara dois rascunhos
  python3 detect.py roteiro.txt --telas       # roteiro, cartelas, lâminas, telas de story: sem RITMO
"""

import argparse
import json
import os
import re
import statistics
import sys
import unicodedata

for _fluxo in (sys.stdout, sys.stderr):
    try:
        _fluxo.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
LEX = os.path.join(HERE, "slop.json")

SENT_RE = re.compile(r"[^.!?\n]+[.!?]*")
WORD_RE = re.compile(r"[^\W\d_]+(?:['’-][^\W\d_]+)*")
# Marcas do português falado: quem escreve como fala usa; texto de máquina quase nunca.
COLOQUIAL = re.compile(r"\b(?:pra|pro|pras|pros|t[áa]|t[ôo]|tava|tamo|n[ée]|c[êe]|vc|vcs|da[íi]"
                       r"|a gente|bora|caramba|putz|gente|olha|na real|a[íi]|nossa|hein)\b", re.IGNORECASE)
PRONOUNS = re.compile(r"\b(?:eu|me|mim|meu|minha|meus|minhas|comigo|n[óo]s|nosso|nossa|nossos|nossas"
                      r"|a gente|voc[êe]|voc[êe]s|vc|vcs|te|teu|tua|seu|sua|seus|suas|contigo)\b",
                      re.IGNORECASE)
NUMBERS = re.compile(r"(?:R|US)?\$\s?\d[\d.,]*|\b\d[\d.,]*%?")
# {{seu número}} marcado no lugar de um dado que falta conta como coisa concreta: o certo é marcar, nunca inventar
MARCADO = re.compile(r"\{\{[^{}\n]+\}\}")
# número por extenso também é concreto ("quatro horas", "doze potes"); "um/uma" fica de fora, que é artigo
EXTENSO = re.compile(r"\b(?:dois|duas|tr[êe]s|quatro|cinco|seis|sete|oito|nove|dez|onze|doze|treze|quinze|vinte|trinta"
                     r"|quarenta|cinquenta|sessenta|setenta|oitenta|noventa|cem|cento|duzentos|trezentos|quinhentos"
                     r"|mil|d[úu]zia)\b", re.IGNORECASE)
LINK = re.compile(r"https?://\S+|www\.\S+|\b[\w.-]+\.(?:com|br|net|org|app|link|me)(?:/\S*)?|@[\w.]+")
PROPER = re.compile(r"(?<![.!?]\s)(?<!^)\b[A-ZÀ-ÖØ-Þ][a-zß-öø-ÿ]{2,}\b", re.MULTILINE)


def clamp(n):
    return max(0.0, min(100.0, n))


def scale(value, human, machine):
    """Leva o valor pra 0-100, com `human` -> 100 e `machine` -> 0."""
    if human == machine:
        return 50.0
    return clamp((value - machine) / (human - machine) * 100)


def sentences(text):
    return [s.strip() for s in SENT_RE.findall(text) if len(s.split()) > 2]


def words(text):
    return WORD_RE.findall(LINK.sub(" ", text))     # link e @ não contam como palavra


def padrao_termo(find):
    corpo = re.escape(find).replace("\\ ", " ").replace(" ", r"\s+")
    return re.compile(r"\b" + corpo + r"\b", re.IGNORECASE)


def check_burstiness(text):
    """Gente varia muito o tamanho da frase. Modelo escreve tudo igual."""
    lens = [len(s.split()) for s in sentences(text)]
    if len(lens) < 6:
        # com 4 ou 5 frases a variação é sorte: a legenda curta de gente de verdade dava CARA DE IA
        return 50.0, "curto demais pra julgar (menos de 6 frases, não conta na nota)", False
    mean = statistics.mean(lens)
    cv = statistics.pstdev(lens) / mean if mean else 0
    score = scale(cv, human=0.70, machine=0.22)
    return score, f"variação {cv:.2f} em {len(lens)} frases (o bom é 0,55 ou mais)", True


def check_specificity(text):
    """Número, nome, coisa concreta. Chavão é abstrato."""
    w = words(text)
    if len(w) < 25 or len(sentences(text)) < 4:
        return 50.0, "curto demais pra julgar (menos de 4 frases ou 25 palavras, não conta na nota)", False
    per100 = 100 / len(w)
    marcados = len(MARCADO.findall(text))
    limpo = LINK.sub(" ", MARCADO.sub(" ", text))
    hits = len(NUMBERS.findall(limpo)) + len(EXTENSO.findall(limpo)) + len(set(PROPER.findall(limpo))) + marcados
    density = hits * per100
    score = scale(density, human=6.0, machine=0.5)
    extra = f", contando {marcados} {{{{...}}}} marcado(s)" if marcados else ""
    return score, f"{hits} coisa(s) concreta(s){extra}, {density:.1f} a cada 100 palavras (o bom é 4 ou mais)", True


def check_slop(text, lex):
    """Densidade de chavão, pelo léxico."""
    w = words(text)
    if not w:
        return 50.0, "vazio", False
    hits, found = 0, []
    for entry in lex["words"] + lex["phrases"]:
        n = len(padrao_termo(entry["find"]).findall(text))
        if n:
            hits += n
            found.append(entry["find"])
    density = hits * 100 / len(w)
    score = scale(density, human=0.0, machine=4.0)
    detail = f"{hits} chavão(ões), {density:.1f} a cada 100 palavras"
    if found:
        detail += " (" + ", ".join(sorted(found)[:4]) + (", ..." if len(found) > 4 else "") + ")"
    return score, detail, True


def check_fingerprint(text):
    """Caracteres que o teclado do celular não produz."""
    invisible = sum(1 for c in text if unicodedata.category(c) == "Cf")
    em = text.count("—") + text.count("–")      # a meia-risca usada como travessão também é marca de máquina
    curly = sum(text.count(c) for c in "‘’“”")
    ellip = text.count("…")
    nbsp = sum(text.count(c) for c in "   ")
    total = invisible * 4 + em * 2 + curly + ellip + nbsp
    per1k = total * 1000 / max(len(text), 1)
    score = scale(per1k, human=0.0, machine=12.0)
    detail = (f"{invisible} invisível(is), {em} travessão(ões) ou meia-risca(s), {curly} aspa(s) curva(s), "
              f"{ellip} reticências de um caractere, {nbsp} espaço(s) duro(s)")
    return score, detail, True


def check_voice(text, lex):
    """Jeito de falar, pessoa, e os formatos que o modelo usa por padrão."""
    w = words(text)
    if len(w) < 25:
        return 50.0, "curto demais pra julgar (menos de 25 palavras, não conta na nota)", False
    per100 = 100 / len(w)
    coloquial = len(COLOQUIAL.findall(text)) * per100
    person = len(PRONOUNS.findall(text)) * per100
    tells = 0
    names = []
    for s in lex["structures"]:
        try:
            n = len(re.compile(s["regex"], re.MULTILINE).findall(text))
        except re.error:
            continue
        if n:
            tells += n
            names.append(s["id"])
    bullets = [len(b.split()) for b in re.findall(r"(?m)^\s*[-*•]\s+(.+)$", text)]
    uniform = (len(bullets) >= 3 and statistics.pstdev(bullets) < 1.6)
    score = (scale(coloquial, human=3.0, machine=0.0) * 0.35
             + scale(person, human=8.0, machine=1.0) * 0.35
             + clamp(100 - tells * 22) * 0.30)
    if uniform:
        score -= 12
        names.append("lista-uniforme")
    detail = (f"{coloquial:.1f} marca(s) de fala (pra, tá, né, a gente), {person:.1f} pronome(s) pessoais "
              f"a cada 100 palavras, {tells} estrutura(s)")
    if names:
        detail += " [" + ", ".join(names[:4]) + "]"
    return clamp(score), detail, True


CHECKS = ["RITMO", "CONCRETO", "CHAVÕES", "DIGITAL", "VOZ"]


def run(text, lex, telas=False):
    results = {}
    results["RITMO"] = check_burstiness(text)
    if telas and results["RITMO"][2]:
        # roteiro, cartela, lâmina, tela de story, lista de ganchos: uma ideia por linha, do mesmo tamanho de
        # propósito. Quem mede o tempo disso é o beats.py, não o RITMO.
        results["RITMO"] = (results["RITMO"][0], results["RITMO"][1] + " (telas: não conta na nota)", False)
    results["CONCRETO"] = check_specificity(text)
    results["CHAVÕES"] = check_slop(text, lex)
    results["DIGITAL"] = check_fingerprint(text)
    results["VOZ"] = check_voice(text, lex)
    # Texto curto (direct, comentário) não tem RITMO, CONCRETO nem VOZ pra julgar: esses ficam fora da conta, senão
    # nenhum texto de duas ou três frases passaria e a IA ia enfiar número inventado pra subir a nota.
    scores = [results[c][0] for c in CHECKS if results[c][2]] or [results[c][0] for c in CHECKS]
    # O critério mais fraco puxa o veredito: um detector só precisa de um sinal.
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4
    verdict = "PASSOU" if overall >= 70 and min(scores) >= 55 else (
        "REVISAR" if overall >= 50 else "CARA DE IA")
    return results, overall, verdict


def bar(score, width=24):
    filled = round(score / 100 * width)
    return "#" * filled + "." * (width - filled)


def render(results, overall, verdict, label=None, out=sys.stdout):
    title = "PAINEL DE CARA DE IA" + (f"  -  {label}" if label else "")
    print("\n" + title, file=out)
    print("=" * max(len(title), 62), file=out)
    for name in CHECKS:
        score, detail, conta = results[name]
        print(f"  {name:<13} {bar(score) if conta else '(não conta)'.ljust(24)} {score:5.1f}", file=out)
        print(f"  {'':<13} {detail}", file=out)
    print("-" * 62, file=out)
    print(f"  {'NOTA HUMANA':<13} {bar(overall)} {overall:5.1f}   {verdict}", file=out)
    fora = [c for c in CHECKS if not results[c][2]]
    if fora:
        print(f"  (não contam: {', '.join(fora)}. A nota diz só se tem marca de máquina, não se soa como a pessoa"
              " nem se é verdade.)", file=out)
    if verdict != "PASSOU":
        julgados = [c for c in CHECKS if results[c][2]] or CHECKS
        weakest = min(julgados, key=lambda c: results[c][0])
        print(f"\n  Sinal mais fraco: {weakest}. Conserta esse primeiro.", file=out)
        if weakest == "CONCRETO":
            print("  Só com dado real da pessoa (o voz.md, o que ela contou). Faltou o dado: {{seu número}}."
                  "\n  Número inventado pra subir a nota é pior que a nota baixa.", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Nota de quanto um rascunho parece escrito por máquina.")
    ap.add_argument("input", nargs="?", default="-", help="arquivo, ou -")
    ap.add_argument("compare", nargs="?", help="segundo arquivo, pra mostrar o antes e depois")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--telas", action="store_true",
                    help="roteiro, cartelas, lâminas ou telas de story (uma ideia por linha): o RITMO não conta")
    ap.add_argument("--lexico", "--lexicon", dest="lexico", default=LEX)
    args = ap.parse_args()

    lex = json.load(open(args.lexico, encoding="utf-8"))
    read = lambda p: sys.stdin.read() if p == "-" else open(p, encoding="utf-8").read()

    targets = [(args.input, read(args.input))]
    if args.compare:
        targets.append((args.compare, read(args.compare)))

    payload = []
    for name, text in targets:
        results, overall, verdict = run(text, lex, args.telas)
        payload.append({
            "arquivo": name,
            "criterios": {k: {"nota": round(v[0], 1), "detalhe": v[1], "conta": v[2]} for k, v in results.items()},
            "nota_humana": round(overall, 1),
            "veredito": verdict,
        })

    if args.json:
        print(json.dumps(payload if args.compare else payload[0], indent=2, ensure_ascii=False))
        return

    for (name, text), p in zip(targets, payload):
        results, overall, verdict = run(text, lex, args.telas)
        render(results, overall, verdict, label=os.path.basename(name) if args.compare else None)
    if args.compare:
        a, b = payload
        delta = b["nota_humana"] - a["nota_humana"]
        print(f"  {a['nota_humana']:.1f} {a['veredito']}  ->  "
              f"{b['nota_humana']:.1f} {b['veredito']}   ({delta:+.1f})\n")

    sys.exit(0 if payload[-1]["veredito"] == "PASSOU" else 1)


if __name__ == "__main__":
    main()
