#!/usr/bin/env python3
"""
hookscore.py - nota do gancho (a primeira frase do Reels) nas cinco coisas que
os ganchos fortes têm em comum, e ranking de vários ganchos entre si.

O que é: cinco regras simples, calculadas no seu computador só a partir do
texto. Elas medem o que os ganchos que seguram a atenção costumam ter: um
tamanho que dá pra falar em menos de três segundos, uma coisa concreta, algo em
jogo, o que interessa logo no começo e alguém pra quem a frase fala.

O que NÃO é: previsão de views. A versão original, em inglês (Jake
Schincariol), foi testada em 74 ganchos reais: separa bem um gancho de verdade
de um feito pra ser ruim (AUC 0,83), mas quase não separa os acertos de um
criador dos erros do mesmo criador (AUC 0,56, onde 0,50 é cara ou coroa). Esta
adaptação usa as mesmas regras com as palavras do português e ainda não foi
medida num corpus brasileiro.

Use pro que ela mede bem: pega cumprimento, enrolação, gancho sem nada concreto
e gancho que leva cinco segundos pra ser dito. Ela não diz qual de dois ganchos
bons vai viralizar: isso depende do seu rosto, da edição, do áudio e de pra quem
o Instagram mostra. Confie mais no gráfico de retenção do que neste script.

Cada critério vai de 0 a 100. Quanto maior, melhor.

Uso
  python3 hookscore.py ganchos.txt            # um gancho por linha, em ranking
  python3 hookscore.py --gancho "Perdi R$ 18 mil por causa de uma cláusula."
  python3 hookscore.py ganchos.txt --json
"""

import argparse
import json
import re
import statistics
import sys
import unicodedata

for _fluxo in (sys.stdout, sys.stderr):
    try:
        _fluxo.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

WORD_RE = re.compile(r"[\w$%'’-]+")
NUMBER_RE = re.compile(
    r"(?:R|US)?\$\s?\d[\d.,]*(?:\s?(?:mil|mi|k)\b)?"                         # dinheiro
    r"|\b\d[\d.,]*\s?"                                                       # um número,
    r"(?:%|mil\b|mi\b|k\b|x\b|h\b|hrs?\b|horas?\b|min\b|minutos?\b|seg\b"    # com ou sem
    r"|segundos?\b|dias?\b|semanas?\b|m[eê]s\b|meses\b|anos?\b|reais\b)?",   # unidade
    re.IGNORECASE)
# Maiúscula no começo de frase não é nome, nem depois de fechar aspas ("Tá caro." Beleza.).
PROPER_RE = re.compile(r"(?<![.!?]\s)(?<![.!?][\"'”’»)]\s)(?<!^)\b[A-ZÀ-ÖØ-Þ][a-zß-öø-ÿ]{2,}\b")
HASHTAG_RE = re.compile(r"(?:^|\s)#\w+")
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿]")


def sem_acento(texto):
    """'Não' e 'nao' contam igual: muita gente digita sem acento."""
    return "".join(c for c in unicodedata.normalize("NFD", texto)
                   if unicodedata.category(c) != "Mn")


# Gancho falado diz o número em voz alta. "Dezoito mil reais" é tão concreto
# quanto "R$ 18.000". "Um", "uma" e "primeiro" ficam de fora de propósito: quase
# sempre são enchimento, não quantidade.
SPOKEN_NUMBERS = {
    "zero", "dois", "duas", "tres", "quatro", "cinco", "seis", "sete", "oito",
    "nove", "dez", "onze", "doze", "treze", "quatorze", "catorze", "quinze",
    "dezesseis", "dezessete", "dezoito", "dezenove", "vinte", "trinta",
    "quarenta", "cinquenta", "sessenta", "setenta", "oitenta", "noventa", "cem",
    "cento", "duzentos", "trezentos", "quinhentos", "mil", "milhao", "milhoes",
    "bilhao", "bilhoes", "duzia", "metade", "dobro", "triplo",
}
MONEY_WORDS = {
    "reais", "conto", "contos", "pila", "dolar", "dolares", "grana", "centavos",
    "milionario", "milionaria", "faturamento", "faturei", "faturou", "lucro",
    "lucrei", "lucrou", "salario", "aluguel", "vendas", "vendi", "vendeu", "pix",
    "boleto", "porcento",
}

# Palavras que colocam algo em jogo. Um gancho sem nenhuma é uma afirmação; com
# uma, vira um motivo pra continuar assistindo.
STAKES = {
    "pare", "parei", "parou", "nunca", "jamais", "errado", "errada", "errados",
    "erradas", "erro", "erros", "errei", "perdi", "perder", "perdendo", "perdeu",
    "perda", "prejuizo", "custou", "custa", "custo", "caro", "quebrei", "quebrou",
    "quebrado", "quebrada", "faliu", "falhei", "falhou", "fracasso", "fracassei",
    "flopou", "flopar", "flop", "ninguem", "nao", "nem", "nada", "desisti",
    "desistir", "larguei", "demitido", "demitida", "demiti", "apaguei", "apague",
    "deletei", "matou", "mata", "substituiu", "substitui", "cortei", "cortou",
    "venceu", "gratis", "paguei", "pago", "paga", "cobrei", "cobrou", "cobram",
    "contratei", "economizei", "primeira", "primeiro", "proibido", "proibida",
    "ilegal", "pior", "piores", "odeio", "odiei", "desperdicei", "desperdicio",
    "golpe", "mentira", "menti", "mentiram", "verdade", "segredo", "escondido",
    "escondida", "roubei", "roubou", "roubaram", "antes", "ate", "mas", "porem",
    "exceto", "problema", "risco", "perigo", "cuidado", "alerta", "arrependo",
    "arrependi", "deveria", "devia", "ainda", "ja", "so", "somente", "apenas",
    "sem", "contra", "versus", "vs", "ultima", "ultimo", "medo", "vergonha",
    "bloqueado", "bloqueada", "banido", "banida", "levava", "demorava",
    "gastava", "pagava",
}
# Os mesmos, quando a tensão vem em duas palavras.
STAKES_PARES = {
    "para de", "parem de", "de graca", "jogando fora", "jogar fora", "em vez",
    "ao inves", "na verdade", "a verdade", "deu errado", "deu ruim", "por cento",
}

# Aberturas que gastam o primeiro segundo sem dizer nada.
WEAK_OPENERS = [
    "entao", "ok", "okay", "oi", "ola", "fala galera", "fala pessoal", "fala ai",
    "galera", "gente", "pessoal", "e ai", "eai", "bom dia", "boa tarde",
    "boa noite", "bem vindo", "bem vinda", "bem vindos", "bem-vindo", "bem-vinda",
    "bem-vindos", "hoje", "basicamente", "sinceramente", "honestamente",
    "escuta", "tipo", "hum", "eh", "bom", "vamos", "bora", "deixa eu",
    "eu queria", "eu quero", "eu vou", "um dos", "uma das", "voce ja",
    "voce sabia", "voce sabe", "voce quer", "voces ja", "voces sabiam", "neste",
    "nesse", "no video", "a coisa", "muita gente", "muitas pessoas", "existe",
    "existem", "isso e", "isto e", "como um", "como uma", "quando se trata",
    "se voce ja", "sabe",
]

# Imperativos que merecem a primeira posição.
IMPERATIVES = {
    "pare", "rouba", "roube", "copia", "copie", "apaga", "apague", "tenta",
    "tente", "olha", "veja", "assiste", "assista", "le", "leia", "salva",
    "salve", "usa", "use", "monta", "monte", "faz", "faca", "escreve", "escreva",
    "manda", "mande", "envia", "envie", "pega", "pegue", "comeca", "comece",
    "larga", "largue", "nunca", "sempre", "nao", "coloca", "coloque", "bota",
    "roda", "rode", "confere", "confira", "testa", "teste", "esquece",
    "esqueca", "troca", "troque", "corta", "corte", "abre", "abra", "grava",
    "grave", "posta", "poste", "repara", "repare",
}

VOCE = {"voce", "voces", "vc", "vcs", "ce", "seu", "sua", "seus", "suas", "te",
        "tu", "teu", "tua", "contigo"}
EU = {"eu", "meu", "minha", "meus", "minhas", "me", "mim", "comigo", "nos",
      "nosso", "nossa", "nossos", "nossas"}

DEALBREAKERS = [
    (re.compile(r"(?i)^\s*(?:para|pare|parem) de (?:rolar|passar|arrastar)\b"
                r"|^\s*(?:espera,?\s+)?n[ãa]o (?:passa|rola|arrasta)\b|^\s*para tudo\b"),
     "Abre com \"para de rolar\". Pedir atenção mostra que você ainda não ganhou ela."),
    (re.compile(r"(?i)\b(?:neste|nesse|no) (?:v[íi]deo|reels|post)\b"
                r"|\bno (?:v[íi]deo|reels) de hoje\b"
                r"|\b(?:hoje )?(?:eu )?vou (?:te |lhe )?(?:mostrar|ensinar)\b"),
     "Enrolação de vídeo. Apaga e abre direto no resultado."),
    (re.compile(r"(?i)^\s*(?:oi|ol[áa]|fala,? (?:galera|pessoal|gente|a[íi])|e a[íi]|eai"
                r"|bom dia|boa tarde|boa noite|bem[- ]vind[oa]s?)\b"),
     "Cumprimento. Ninguém abriu o feed pra ser cumprimentado."),
    (HASHTAG_RE,
     "Hashtag no gancho. Hashtag fica no fim da legenda, se ficar."),
    (EMOJI_RE,
     "Emoji no gancho. Texto de gancho na tela tem espaço pra palavra ou pra emoji, não pros dois."),
]


def clamp(n):
    return max(0.0, min(100.0, n))


def normaliza(texto):
    """'R$ 18.000' é uma palavra quando falado, então aqui também é uma."""
    texto = re.sub(r"(R|US)\$\s+(?=\d)", r"\1$", texto)
    return re.sub(r"(?<=\d)\.(?=\d{3}\b)", "", texto)


def words(text):
    return WORD_RE.findall(normaliza(text))


def baixo(tokens):
    return [sem_acento(t.lower()).strip("'’") for t in tokens]


def pares(low):
    return {f"{a} {b}" for a, b in zip(low, low[1:])}


def check_length(text):
    """O gancho tem que chegar antes do dedão mexer. Uns dois, três segundos."""
    w = words(text)
    n = len(w)
    secs = n / 3.0                       # ~180 palavras por minuto, falado
    chars = len(text.strip())
    if 5 <= n <= 13:
        score = 100.0
    elif n < 5:
        score = clamp(100 - (5 - n) * 20)
    else:
        score = clamp(100 - (n - 13) * 11)
    if chars > 70:                       # duas linhas de texto grande na tela
        score -= 12
    return clamp(score), (f"{n} palavras, {chars} caracteres, ~{secs:.1f}s falado "
                          "(o ideal é de 5 a 13 palavras)")


def check_specificity(text):
    """Uma coisa concreta vale mais que três abstratas."""
    nums = [n.strip() for n in NUMBER_RE.findall(normaliza(text)) if n.strip()]
    propers = set(PROPER_RE.findall(text))
    low = baixo(words(text))
    spoken = [w for w in low if w in SPOKEN_NUMBERS or w in MONEY_WORDS]
    spoken += [p for p in pares(low) if p == "por cento"]
    hits = len(nums) + len(propers) + len(spoken)
    score = 15.0 if hits == 0 else clamp(45 + hits * 30)
    found = ", ".join(nums[:2] + sorted(propers)[:2] + spoken[:2])
    return score, (f"{hits} coisa(s) concreta(s)" + (f": {found}" if found else
                   ", nenhum número, nenhum nome, nada que dê pra conferir"))


def check_stakes(text):
    """Tensão, custo, negação. Algo que quem assiste pode perder."""
    low = baixo(words(text))
    markers = sorted({x for x in low if x in STAKES} | (pares(low) & STAKES_PARES))
    if re.search(r"(?:R|US)?\$\s?\d", text):
        markers.append("um preço")
    n = len(markers)
    score = {0: 20.0, 1: 70.0}.get(n, 100.0)
    detail = f"{n} sinal(is) de tensão" + (f": {', '.join(markers[:4])}" if markers else
                                            ", nada está em jogo nesta frase")
    return clamp(score), detail


def check_frontload(text):
    """A palavra interessante não pode estar na posição nove."""
    w = words(text)
    if not w:
        return 0.0, "vazio"
    low = baixo(w)
    abertura = " ".join(low[:3]) + " "
    penalty = 0
    hit_opener = None
    for weak in WEAK_OPENERS:
        if abertura.startswith(weak + " "):
            penalty, hit_opener = 30, weak
            break
    payload = None
    for i, token in enumerate(low):
        par = f"{token} {low[i + 1]}" if i + 1 < len(low) else ""
        if (token in STAKES or token in SPOKEN_NUMBERS or token in MONEY_WORDS
                or par in STAKES_PARES or NUMBER_RE.match(w[i])
                or (i and PROPER_RE.match(w[i]))):
            payload = i
            break
    if payload is None:
        base = 30.0
        where = "nenhuma palavra forte na frase inteira"
    elif payload <= 3:
        base = 100.0
        where = f"palavra forte na posição {payload + 1}"
    elif payload <= 6:
        base = 70.0
        where = f"palavra forte na posição {payload + 1}, dá pra trazer pra frente"
    else:
        base = 40.0
        where = f"palavra forte na posição {payload + 1}, tarde demais"
    detail = where + (f"; abertura fraca \"{hit_opener}\"" if hit_opener else "")
    return clamp(base - penalty), detail


def check_address(text):
    """Mirado em uma pessoa, ou solto no ar."""
    low = baixo(words(text))
    if any(x in VOCE for x in low):
        return 100.0, "fala com quem assiste"
    if low and (low[0] in IMPERATIVES or low[:2] == ["para", "de"]):
        return 90.0, f"abre com uma ordem (\"{low[0]}\")"
    if any(x in EU for x in low) or "a gente" in pares(low):
        return 70.0, "primeira pessoa, sem falar com quem assiste"
    return 35.0, "terceira pessoa, ninguém na sala"


CHECKS = ["TAMANHO", "CONCRETO", "TENSAO", "COMECO", "PRA QUEM"]
NOMES = {"TAMANHO": "TAMANHO", "CONCRETO": "CONCRETO", "TENSAO": "TENSÃO",
         "COMECO": "COMEÇO", "PRA QUEM": "PRA QUEM"}


def run(text):
    # {{seu número: ...}} é o lugar de um dado real que falta: conta como um número, não como as palavras de dentro
    text = re.sub(r"\{\{[^{}\n]+\}\}", "0", text)
    results = {
        "TAMANHO": check_length(text),
        "CONCRETO": check_specificity(text),
        "TENSAO": check_stakes(text),
        "COMECO": check_frontload(text),
        "PRA QUEM": check_address(text),
    }
    flags = [msg for pattern, msg in DEALBREAKERS if pattern.search(text)]
    scores = [results[c][0] for c in CHECKS]
    # O critério mais fraco segura a nota, a mesma lógica do detect.py: um
    # defeito já basta pro dedão continuar rolando.
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4 - len(flags) * 15
    overall = clamp(overall)
    verdict = "FORTE" if overall >= 70 and min(scores) >= 55 and not flags else (
        "OK" if overall >= 50 else "FRACO")
    return results, overall, verdict, flags


def bar(score, width=24):
    filled = round(score / 100 * width)
    return "#" * filled + "." * (width - filled)


def render_one(text, results, overall, verdict, flags, out=sys.stdout):
    print("\nNOTA DO GANCHO", file=out)
    print("=" * 62, file=out)
    print(f"  \"{text.strip()}\"\n", file=out)
    for name in CHECKS:
        score, detail = results[name]
        print(f"  {NOMES[name]:<13} {bar(score)} {score:5.1f}", file=out)
        print(f"  {'':<13} {detail}", file=out)
    print("-" * 62, file=out)
    print(f"  {'NOTA':<13} {bar(overall)} {overall:5.1f}   {verdict}", file=out)
    for f in flags:
        print(f"\n  DERRUBA  {f}", file=out)
    if verdict != "FORTE":
        weakest = min(CHECKS, key=lambda c: results[c][0])
        print(f"\n  Ponto mais fraco: {NOMES[weakest]}. Arruma esse e roda de novo.", file=out)
    print("", file=out)


def render_table(rows, out=sys.stdout):
    print("\nRANKING DOS GANCHOS\n" + "=" * 78, file=out)
    for i, r in enumerate(rows, 1):
        mark = "->" if i == 1 else "  "
        hook = r["gancho"] if len(r["gancho"]) <= 62 else r["gancho"][:59] + "..."
        print(f"{mark} {r['nota']:5.1f} {r['veredito']:<7} {hook}", file=out)
        fraco = r["mais_fraco"]
        print(f"        mais fraco: {NOMES[fraco]} ({r['criterios'][fraco]['nota']:.0f})", file=out)
        for f in r["derruba"]:
            print(f"        derruba: {f}", file=out)
    print("\nGrava o primeiro. Se o primeiro tiver menos de 50, nenhum desses é o gancho.\n",
          file=out)


def main():
    ap = argparse.ArgumentParser(description="Nota do gancho do Reels em cinco critérios.")
    ap.add_argument("input", nargs="?", default="-", help="arquivo com um gancho por linha, ou -")
    ap.add_argument("--gancho", "--hook", dest="gancho", help="dá nota a um gancho só")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if args.gancho:
        lines = [args.gancho]
    else:
        raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
        lines = [l.strip() for l in raw.splitlines() if l.strip()]
    if not lines:
        print("nada pra dar nota", file=sys.stderr)
        sys.exit(2)

    payload = []
    for line in lines:
        results, overall, verdict, flags = run(line)
        payload.append({
            "gancho": line,
            "criterios": {k: {"nota": round(v[0], 1), "detalhe": v[1]} for k, v in results.items()},
            "mais_fraco": min(CHECKS, key=lambda c: results[c][0]),
            "derruba": flags,
            "nota": round(overall, 1),
            "veredito": verdict,
        })

    if args.json:
        print(json.dumps(payload if len(payload) > 1 else payload[0], indent=2, ensure_ascii=False))
        return

    if len(payload) == 1:
        results, overall, verdict, flags = run(lines[0])
        render_one(lines[0], results, overall, verdict, flags)
    else:
        render_table(sorted(payload, key=lambda r: -r["nota"]))

    sys.exit(0 if max(p["nota"] for p in payload) >= 70 else 1)


if __name__ == "__main__":
    main()
