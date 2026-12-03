#!/usr/bin/env python3
"""
humanize.py - tira a marca de máquina de um rascunho.

Três passadas, nesta ordem:

  1. INVISÍVEIS   apaga ou troca por espaço os caracteres que um teclado de
                  gente nunca produz: juntores de largura zero, hífen
                  invisível, BOM, caracteres de etiqueta, espaços sem quebra.
                  Eles sobrevivem ao copiar e colar e são a marca mais
                  mecânica de qualquer texto gerado.
  2. TIPOGRAFIA   travessão vira vírgula, meia-risca vira hífen, aspas curvas
                  viram retas, reticências de um caractere viram três pontos.
  3. CHAVÕES      troca o léxico do slop.json por palavras simples, mantendo
                  maiúscula, gênero e número, sem mexer em link.

As estruturas (trinca, "não é só X, é Y", muro de hashtag) são APONTADAS, nunca
reescritas sozinhas: mudar o formato de uma frase pede julgamento, então isso é
trabalho da IA, não de uma regex.

Uso
  python3 humanize.py rascunho.txt
  python3 humanize.py rascunho.txt --relatorio
  python3 humanize.py rascunho.txt --json
  python3 humanize.py rascunho.txt -o limpo.txt
"""

import argparse
import json
import os
import re
import sys
import unicodedata

for _fluxo in (sys.stdout, sys.stderr):
    try:
        _fluxo.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
LEX = os.path.join(HERE, "slop.json")

URL_RE = re.compile(r"https?://\S+|www\.\S+|\S+@\S+\.\S+")
SENT_RE = re.compile(r"[^.!?\n]+[.!?]*")
MAIUSCULA = "A-ZÀ-ÖØ-Þ"
MINUSCULA = "a-zß-öø-ÿ"


def load_lexicon(path=LEX):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def _cp(spec):
    """'U+200B' -> 0x200b;  'U+E0000-U+E007F' -> (início, fim)."""
    if "-" in spec:
        a, b = spec.split("-")
        return (int(a[2:], 16), int(b[2:], 16))
    return int(spec[2:], 16)


def padrao_termo(find):
    """Frase do léxico vira regex: qualquer espaço casa com qualquer espaço."""
    corpo = re.escape(find).replace("\\ ", " ").replace(" ", r"\s+")
    return re.compile(r"\b" + corpo + r"\b", re.IGNORECASE)


def protect_urls(text):
    """Troca os links por marcadores, pra nenhuma passada reescrever dentro deles."""
    found = []

    def stash(m):
        found.append(m.group(0))
        return f"\x00URL{len(found) - 1}\x00"

    return URL_RE.sub(stash, text), found


def restore_urls(text, found):
    for i, url in enumerate(found):
        text = text.replace(f"\x00URL{i}\x00", url)
    return text


def pass_invisible(text, lex):
    """Apaga ou troca por espaço os caracteres invisíveis. Devolve (texto, achados)."""
    hits = []
    for entry in lex["invisible"]:
        cp = _cp(entry["cp"])
        if isinstance(cp, tuple):
            pattern = "[" + re.escape(chr(cp[0])) + "-" + re.escape(chr(cp[1])) + "]"
        else:
            pattern = re.escape(chr(cp))
        n = len(re.findall(pattern, text))
        if n:
            hits.append({"name": entry["cp"] + " " + entry["name"], "count": n,
                         "action": "apagar" if entry["action"] == "delete" else "espaço"})
            text = re.sub(pattern, "" if entry["action"] == "delete" else " ", text)
    # Qualquer outro caractere de formatação (Cf) é invisível por definição.
    stray = [c for c in text if unicodedata.category(c) == "Cf"]
    if stray:
        hits.append({"name": "outros caracteres invisíveis de formatação", "count": len(stray),
                     "action": "apagar"})
        text = "".join(c for c in text if unicodedata.category(c) != "Cf")
    return text, hits


def pass_typographic(text, lex):
    hits = []
    for entry in lex["typographic"]:
        ch = entry["from"]
        n = text.count(ch)
        if not n:
            continue
        hits.append({"name": f"{ch} {entry['name']}", "count": n, "to": entry["to"].strip() or "(espaço)"})
        if ch in "—–":
            # Antes de valor em dinheiro o traço é conta: "R$ 10 – R$ 20" vira "R$ 10 a R$ 20" e "– R$76,80" vira
            # "menos R$76,80" (MENOS numa linha toda em maiúscula). Virar vírgula apagava o sinal de menos.
            dinheiro = r"(?:R\$|US\$|\$)\s?\d"
            text, k1 = re.subn(r"((?:R\$|US\$|\$)\s?\d[\d.,]*)[ \t]*" + ch + r"[ \t]*(?=" + dinheiro + ")", r"\1 a ", text)

            ditos = {"menos": 0, "pausa": 0}

            def _menos(m):
                ini = text.rfind("\n", 0, m.start()) + 1
                fim = text.find("\n", m.end())
                linha = text[ini:fim if fim >= 0 else len(text)]
                antes = text[ini:m.start()].rstrip()
                colado = not m.group(0).endswith((" ", "\t"))
                if ch == "–" and (not antes or antes[-1].isdigit() or colado):
                    ditos["menos"] += 1
                    letras = [c for c in linha if c.isalpha()]
                    palavra = "MENOS " if letras and all(c.isupper() for c in letras) else "menos "
                    return (" " if antes else "") + palavra
                ditos["pausa"] += 1          # "com custo — R$ 6,40": é pausa antes do valor, não conta
                return ": " if antes and antes[-1].isalpha() else ", "
            text = re.sub(r"[ \t]*" + ch + r"[ \t]*(?=" + dinheiro + ")", _menos, text)
            if k1 or ditos["menos"] or ditos["pausa"]:
                hits[-1]["to"] = hits[-1]["to"] + (f" (antes de valor: {k1} faixa com 'a', {ditos['menos']} 'menos',"
                                                   f" {ditos['pausa']} pausa com dois-pontos)")
        if ch == "—":
            # Travessão no começo da linha (fala, lista) vira hífen de lista.
            text = re.sub(r"(?m)^([ \t]*)—[ \t]*", r"\1- ", text)
            # "palavra — palavra" e "palavra—palavra" viram vírgula + espaço.
            text = re.sub(r"[ \t]*—[ \t]*", ", ", text)
        elif ch == "–":
            text = re.sub(r"(?m)^([ \t]*)–[ \t]*", r"\1- ", text)
            text = re.sub(r"[ \t]*–[ \t]*(?=\d)", "-", text)      # 5–10  -> 5-10
            text = re.sub(r"[ \t]+–[ \t]+", ", ", text)            # usada como travessão
            text = text.replace("–", "-")
        else:
            text = text.replace(ch, entry["to"])
    # Vírgula enfiada antes de outra pontuação fica errado.
    text = re.sub(r",\s*([,.;:!?])", r"\1", text)
    text = re.sub(r",\s*\n", "\n", text)
    return text, hits


def _match_case(src, repl):
    if not repl:
        return repl
    if src.isupper() and len(src) > 1:
        return repl.upper()
    if src[0].isupper():
        return repl[0].upper() + repl[1:]
    return repl


def pass_lexical(text, lex):
    """Troca as palavras e frases do léxico. A mais longa primeiro, pra frase ganhar."""
    hits = []
    entries = sorted(lex["phrases"] + lex["words"],
                     key=lambda e: len(e["find"]), reverse=True)
    for entry in entries:
        pattern = padrao_termo(entry["find"])
        found = pattern.findall(text)
        if not found:
            continue
        hits.append({"find": entry["find"], "replace": entry["replace"] or "(apagado)",
                     "count": len(found), "family": entry["family"]})
        def _troca(m, entry=entry):
            if entry["replace"]:
                return _match_case(m.group(0), entry["replace"])
            antes = text[:m.start()].rstrip(" \t")
            # apagou a abertura da frase: a palavra seguinte vai precisar de maiúscula (marca \x01)
            return "\x01" if (not antes or antes[-1] in ".!?\n\x01") else ""
        text = pattern.sub(_troca, text)
    # Onde a abertura da frase saiu, a primeira letra que sobrou vira maiúscula (só ali, não no texto todo)
    text = re.sub(r"\x01[\s\x01,;:]*([" + MINUSCULA + "])", lambda m: m.group(1).upper(), text)
    text = text.replace("\x01", "")
    # Limpa depois das apagadas. Apagar uma oração inteira deixa pontuação
    # órfã ("sistema. ." ou uma linha que agora abre com vírgula), e isso fica
    # pior do que o chavão.
    # Espaço dobrado que a apagada deixou vira um só. Linha com duas ou mais colunas alinhadas (tabela, grade
    # da semana) e o recuo do começo da linha ficam como estão.
    text = "\n".join(l if len(re.findall(r"\S[ \t]{2,}(?=\S)", l)) >= 2 else re.sub(r"(?<=\S)[ \t]{2,}(?=\S)", " ", l)
                     for l in text.split("\n"))
    text = re.sub(r"(?m)^[ \t]*(?:[,.;:!?]+[ \t]*)+", "", text)
    text = re.sub(r"(?m)^[ \t](?=\S)", "", text)       # um espaço deixado pela apagada.
                                                      # Recuo maior é de propósito.
    text = re.sub(r"\s+([,.;:!?])", r"\1", text)
    text = re.sub(r",\s*([,.;:!?])", r"\1", text)      # travessão virou vírgula e
                                                      # depois a oração saiu
    text = text.replace("...", "\x00ELL\x00")          # protege reticências de verdade
    text = re.sub(r"\.\s*\.+", ".", text)
    text = re.sub(r"([!?])\s*\.", r"\1", text)
    text = text.replace("\x00ELL\x00", "...")
    # Sobrou só a conjunção da frase ("Segue pra mais e marca alguém!" -> "E!").
    text = re.sub(r"(?im)(^|[.!?][ \t]+)(?:e|ou|mas)[ \t]*[.!?]+[ \t]*", r"\1", text)
    text = re.sub(r"(?m)[ \t]+$", "", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    # Travessão que virou vírgula seguido de um conectivo deixa uma emenda ("é
    # importante, também, é prova"). Vira ponto final.
    text = re.sub(r",\s*(também|então|ainda|basicamente|no fim)\s*,\s*",
                  lambda m: ". " + m.group(1)[0].upper() + m.group(1)[1:] + ", ", text)
    return text, hits


def scan_structures(text, lex):
    flags = []
    for s in lex["structures"]:
        try:
            pattern = re.compile(s["regex"], re.MULTILINE)
        except re.error:
            continue
        found = pattern.findall(text)
        if found:
            flags.append({"name": s["name"], "count": len(found), "fix": s["fix"]})
    # Frases todas do mesmo tamanho também são estrutura.
    lens = [len(s.split()) for s in SENT_RE.findall(text) if len(s.split()) > 2]
    if len(lens) >= 4:
        mean = sum(lens) / len(lens)
        var = sum((n - mean) ** 2 for n in lens) / len(lens)
        cv = (var ** 0.5) / mean if mean else 0
        if cv < 0.35:
            flags.append({
                "name": f"Frases do mesmo tamanho (variação {cv:.2f})",
                "count": len(lens),
                "fix": "Quebra uma frase no meio. Deixa outra ficar longa. Máquina escreve tudo igual.",
            })
    return flags


def restore_capitals(original, text):
    """Apagar uma abertura deixa a palavra seguinte em minúscula.

    Só conserta pra quem começa as frases com maiúscula: uma voz toda em
    minúscula de propósito é estilo, não defeito, e gritar por cima dela seria
    exatamente o tipo de coisa que este script existe pra evitar.
    """
    starts = re.findall(r"(?:^|[.!?]\s+|\n)\s*([^\W\d_])", original)
    if not starts or sum(1 for c in starts if c.isupper()) * 2 < len(starts):
        return text
    # Começo de linha: só onde a linha do original começava com maiúscula. Linha quebrada no meio da frase
    # ("quem\nfechou", "eu\npulei") continua minúscula.
    lo, lt = original.split("\n"), text.split("\n")
    if len(lo) != len(lt):
        lo, lt = lo[:1], lt[:1] + ["\n".join(lt[1:])] if len(lt) > 1 else lt[:1]
    for i in range(min(len(lo), len(lt))):
        ma = re.match(r"[^\w]*?([^\W\d_])", lo[i])
        mb = re.match(r"([^\w]*?)([" + MINUSCULA + "])", lt[i])
        if ma and mb and ma.group(1).isupper():
            lt[i] = lt[i][:mb.end(1)] + mb.group(2).upper() + lt[i][mb.end(2):]
    return "\n".join(lt)


def humanize(text, lex):
    raw_for_case = text
    text, urls = protect_urls(text)
    text, inv = pass_invisible(text, lex)
    text, typo = pass_typographic(text, lex)
    text, lexi = pass_lexical(text, lex)
    text = restore_capitals(raw_for_case, text)
    text = restore_urls(text, urls)
    return text.strip() + "\n", {
        "invisible": inv,
        "typographic": typo,
        "lexical": lexi,
        "structures": scan_structures(text, lex),
    }


def render_report(report, out=sys.stderr):
    def head(title):
        print(f"\n{title}\n" + "-" * len(title), file=out)

    total = sum(h["count"] for h in report["invisible"]) \
        + sum(h["count"] for h in report["typographic"]) \
        + sum(h["count"] for h in report["lexical"])

    head("RELATÓRIO DO HUMANIZADOR")
    print(f"{total} marca(s) de máquina tiradas, "
          f"{len(report['structures'])} estrutura(s) apontadas pra reescrever", file=out)

    if report["invisible"]:
        head("1. CARACTERES INVISÍVEIS")
        for h in report["invisible"]:
            print(f"  {h['count']:>3}x  {h['name']}  -> {h['action']}", file=out)
    if report["typographic"]:
        head("2. TIPOGRAFIA")
        for h in report["typographic"]:
            print(f"  {h['count']:>3}x  {h['name']}  -> {h['to']}", file=out)
    if report["lexical"]:
        head("3. CHAVÕES")
        for h in report["lexical"]:
            print(f"  {h['count']:>3}x  {h['find']}  -> {h['replace']}   [{h['family']}]", file=out)
    if report["structures"]:
        head("4. ESTRUTURAS  (não conserto sozinho: reescreva estas)")
        for h in report["structures"]:
            print(f"  {h['count']:>3}x  {h['name']}\n        {h['fix']}", file=out)
    if not any(report.values()):
        head("LIMPO")
        print("  Nada pra tirar.", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Tira a marca de máquina de um rascunho.")
    ap.add_argument("input", nargs="?", default="-", help="arquivo, ou -")
    ap.add_argument("-o", "--out", help="grava o texto limpo aqui em vez de mostrar")
    ap.add_argument("--relatorio", "--report", dest="relatorio", action="store_true",
                    help="mostra o que mudou (na saída de erro)")
    ap.add_argument("--json", action="store_true", help="devolve {texto, relatorio} em JSON")
    ap.add_argument("--lexico", "--lexicon", dest="lexico", default=LEX, help="caminho do slop.json")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    lex = load_lexicon(args.lexico)
    clean, report = humanize(raw, lex)

    if args.json:
        print(json.dumps({"texto": clean, "relatorio": report}, indent=2, ensure_ascii=False))
        return
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(clean)
        print(f"gravei {args.out}", file=sys.stderr)
    else:
        sys.stdout.write(clean)
    if args.relatorio:
        render_report(report)


if __name__ == "__main__":
    main()
