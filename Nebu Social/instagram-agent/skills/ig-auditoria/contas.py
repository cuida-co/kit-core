#!/usr/bin/env python3
"""
contas.py - as contas da auditoria, feitas de verdade e do mesmo jeito toda vez.

Lê as métricas dos posts da própria pessoa e calcula o que a ig-auditoria pede:

  múltiplo                          views ÷ mediana de views da conta
  envio por alcance                 compartilhamentos ÷ contas alcançadas
  seguidor por alcance              seguidores ganhos ÷ contas alcançadas
  seguidor por quem chegou de fora  seguidores ganhos ÷ (alcance × % de quem não segue)
  assistido                         tempo médio assistido ÷ duração (só vídeo)

Mostra uma conta de exemplo pra pôr na resposta, os 5 de cima pelo múltiplo, os 5
de cima por envio e seguidor por alcance, os 5 de baixo, o seguidor por quem chegou
de fora em cada post (o perfil é o mesmo em todos) e os grupos: formato, tamanho,
fórmula e dia da semana.

A entrada é um arquivo separado por TAB, um post por linha, com uma linha de
cabeçalho. Servem os nomes que o Instagram usa: data, tipo, tema, views, contas
alcançadas, % do alcance de quem não segue, retenção aos 3 s, tempo médio
assistido, salvamentos, compartilhamentos, seguidores ganhos, duração, primeira
frase e fórmula (a do registro.md, se tiver). Coluna que faltar, o script pula a
conta que precisa dela e avisa. Os números podem vir do jeito que a tela mostra:
60.400, 4,1 mil, 1,2 mi, 48K, 83%, 7 s, 1:05. Onde não tem dado, "-".
Também lê ";" e tabela de markdown (com "|").

Uso
  python3 contas.py metricas.tsv
  python3 contas.py metricas.tsv --top 3
"""

import argparse
import csv
import datetime
import re
import statistics
import sys
import unicodedata

for _fluxo in (sys.stdout, sys.stderr):
    try:
        _fluxo.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

DIAS = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]
VAZIO = {"", "-", "--", "sem dado", "n/a", "na", "x", "?", "nao tem"}


def sem_acento(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto)
                   if unicodedata.category(c) != "Mn")


def campo(nome):
    """Nome da coluna do jeito que veio -> campo que o script usa (ou None)."""
    n = re.sub(r"\s+", " ", sem_acento(nome.strip().lower()))
    if not n:
        return None
    if "nao segu" in n or "de fora" in n or "non-follow" in n or "nao-segu" in n:
        return "fora"
    if "retenc" in n or re.search(r"\b3 ?s\b", n):
        return "ret3"
    if "tempo" in n:
        return "tempo"
    if "alcan" in n or n == "reach":
        return "alcance"
    if "compartilh" in n or "envio" in n or "share" in n or "enviad" in n:
        return "envios"
    if "seguidor" in n or "follow" in n or "seguiram" in n:
        return "seguidores"
    if "salv" in n or "save" in n:
        return "salvos"
    if n in ("views", "view") or "visualiza" in n or "reproduc" in n or "plays" in n:
        return "views"
    if "durac" in n or "tamanho" in n or "duration" in n:
        return "duracao"
    if "formula" in n:
        return "formula"
    if "frase" in n or "gancho" in n or "hook" in n:
        return "frase"
    if n in ("data", "date", "dia", "postado em", "publicado em", "quando"):
        return "data"
    if n in ("tipo", "formato", "format", "type"):
        return "tipo"
    if n in ("tema", "post", "assunto", "titulo", "nome", "descricao", "conteudo", "sobre"):
        return "tema"
    return None


def numero(texto):
    """'60.400' -> 60400, '4,1 mil' -> 4100, '1,2 mi' -> 1200000, '48K' -> 48000,
    '83%' -> 83, '3,09%' -> 3.09, '7 s' -> 7."""
    t = sem_acento((texto or "").strip().lower()).replace("\xa0", " ")
    if t in VAZIO:
        return None
    m = re.search(r"(\d[\d.,]*)\s*(mil|mi|milhao|milhoes|k|m|bi)?\b", t)
    if not m:
        return None
    corpo, sufixo = m.group(1).rstrip(".,"), m.group(2)
    if "," in corpo:
        valor = float(corpo.replace(".", "").replace(",", "."))
    elif "." in corpo:
        partes = corpo.split(".")
        if sufixo is None and all(len(p) == 3 for p in partes[1:]):
            valor = float(corpo.replace(".", ""))          # 60.400 é milhar
        elif len(partes) == 2:
            valor = float(corpo)                            # 4.1 mil, 12.5
        else:
            valor = float(corpo.replace(".", ""))
    else:
        valor = float(corpo)
    if sufixo:
        valor *= {"mil": 1e3, "k": 1e3, "mi": 1e6, "milhao": 1e6, "milhoes": 1e6,
                  "m": 1e6, "bi": 1e9}[sufixo]
    return valor


def segundos(texto):
    """'31 s' -> 31, '1:14' -> 74, '1 min 14 s' -> 74. Lâmina e foto não têm tempo."""
    t = sem_acento((texto or "").strip().lower())
    if t in VAZIO or "lamina" in t or "foto" in t or "imagem" in t or "slide" in t:
        return None
    m = re.match(r"^(\d+):(\d{1,2})(?::(\d{1,2}))?$", t.replace(" ", ""))
    if m:
        a, b, c = m.groups()
        return int(a) * 3600 + int(b) * 60 + int(c) if c else int(a) * 60 + int(b)
    minutos = re.search(r"(\d+(?:[.,]\d+)?)\s*min", t)
    segs = re.search(r"(\d+(?:[.,]\d+)?)\s*s(?:eg|egundos?)?\b", t)
    if minutos or segs:
        total = 0.0
        if minutos:
            total += float(minutos.group(1).replace(",", ".")) * 60
        if segs:
            total += float(segs.group(1).replace(",", "."))
        return total
    return numero(t)


def data(texto):
    t = (texto or "").strip()
    for formato in ("%d/%m/%Y", "%d/%m/%y", "%Y-%m-%d", "%d-%m-%Y", "%d.%m.%Y"):
        try:
            return datetime.datetime.strptime(t, formato).date()
        except ValueError:
            pass
    return None


def br(x, casas=0):
    s = f"{x:,.{casas}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def mult(x):
    return "sem dado" if x is None else br(x, 1 if x >= 1 else 2) + "x"


def taxa(x):
    if x is None:
        return "sem dado"
    return br(x, 1 if x >= 10 else 2 if x >= 0.1 or x == 0 else 3) + "%"


def inteiro(x):
    return "sem dado" if x is None else br(x, 0)


def curto(texto, n):
    """Corta no fim de uma palavra, com três pontos."""
    if len(texto) <= n:
        return texto
    corte = texto[: n - 3]
    if " " in corte[n // 2:]:
        corte = corte[: corte.rfind(" ")]
    return corte.rstrip(" ,:;(") + "..."


def contagem(x, nome):
    return f"{nome} sem dado" if x is None else f"{br(x, 0):>5} {nome}"


def ler(caminho):
    if caminho == "-":
        bruto = sys.stdin.read()
    else:
        with open(caminho, encoding="utf-8-sig") as f:
            bruto = f.read()
    linhas = [l for l in bruto.splitlines() if l.strip()]
    if not linhas:
        return [], []
    cab = linhas[0]
    if "\t" in cab:
        tabela = list(csv.reader(linhas, delimiter="\t"))
    elif "|" in cab:
        tabela = []
        for l in linhas:
            if re.fullmatch(r"[\s|:\-]+", l):
                continue                                    # a linha |---|---| do markdown
            celulas = [c.strip() for c in l.strip().strip("|").split("|")]
            tabela.append(celulas)
    else:
        tabela = list(csv.reader(linhas, delimiter=";" if ";" in cab else ","))
    nomes = [campo(c) for c in tabela[0]]
    posts = []
    for i, celulas in enumerate(tabela[1:], 1):
        bruta = {}
        for nome, valor in zip(nomes, celulas):
            if nome and not bruta.get(nome):
                bruta[nome] = (valor or "").strip()
        p = {"ordem": i, "bruta": bruta}
        for k in ("views", "alcance", "fora", "ret3", "salvos", "envios", "seguidores"):
            p[k] = numero(bruta.get(k, ""))
        for k in ("fora", "ret3"):                          # veio 0,44 em vez de 44%
            if p[k] is not None and p[k] < 1 and "%" not in bruta.get(k, ""):
                p[k] *= 100
        p["tempo"] = segundos(bruta.get("tempo", ""))
        p["duracao"] = segundos(bruta.get("duracao", ""))
        p["data"] = data(bruta.get("data", ""))
        p["tipo"] = bruta.get("tipo", "").strip()
        p["formula"] = bruta.get("formula", "").strip()
        if p["formula"] in VAZIO:
            p["formula"] = ""
        nome = bruta.get("tema") or bruta.get("frase") or bruta.get("data") or f"post {i}"
        p["nome"] = nome + (f" ({p['formula']})" if p["formula"] else "")
        if any(p[k] is not None for k in ("views", "alcance", "envios", "seguidores")):
            posts.append(p)
    return posts, [n for n in nomes if n]


def calcular(posts):
    vistos = sorted(p["views"] for p in posts if p["views"] is not None)
    mediana = statistics.median(vistos) if vistos else None
    for p in posts:
        v, a, f = p["views"], p["alcance"], p["fora"]
        e, s = p["envios"], p["seguidores"]
        p["mult"] = v / mediana if v is not None and mediana else None
        p["env"] = e / a * 100 if e is not None and a else None
        p["seg"] = s / a * 100 if s is not None and a else None
        p["n_fora"] = a * f / 100 if a and f is not None else None
        p["seg_fora"] = s / p["n_fora"] * 100 if s is not None and p["n_fora"] else None
        p["assistido"] = (p["tempo"] / p["duracao"] * 100
                          if p["tempo"] is not None and p["duracao"] else None)
    return vistos, mediana


def media(valores):
    valores = [v for v in valores if v is not None]
    return statistics.mean(valores) if valores else None


def mediana_de(valores):
    valores = [v for v in valores if v is not None]
    return statistics.median(valores) if valores else None


def faixa(p):
    d = p["duracao"]
    if d is None:
        return None
    return ("menos de 15s" if d < 15 else "15 a 30s" if d <= 30 else
            "30 a 60s" if d <= 60 else "mais de 60s")


def main():
    ap = argparse.ArgumentParser(description="As contas da auditoria do Instagram.")
    ap.add_argument("arquivo", help="métricas, um post por linha (TAB), ou - pra ler da entrada")
    ap.add_argument("--top", type=int, default=5, help="quantos de cima e de baixo (padrão 5)")
    args = ap.parse_args()

    try:
        posts, colunas = ler(args.arquivo)
    except FileNotFoundError:
        print(f"Não achei o arquivo {args.arquivo}.")
        return 1
    if not posts:
        print("Não achei nenhum post com número. Confira a linha de cabeçalho: ela precisa ter "
              "views, contas alcançadas, compartilhamentos ou seguidores ganhos.")
        return 1

    vistos, mediana = calcular(posts)
    n = len(posts)
    top = max(1, min(args.top, n // 2))

    # Cabeçalho
    datas = [p["data"] for p in posts if p["data"]]
    if datas:
        periodo = f"  ·  {min(datas):%d/%m} a {max(datas):%d/%m}"
    else:
        brutas = [p["bruta"].get("data") for p in posts if p["bruta"].get("data")]
        periodo = f"  ·  {brutas[0]} a {brutas[-1]}" if brutas else ""
    cab = f"AUDITORIA  ·  {n} posts{periodo}"
    if mediana:
        cab += f"  ·  mediana de {inteiro(mediana)} views"
    print(cab)
    if n < 10:
        print(f"amostra: {n} posts é pouco pra ver padrão. Diga isso na resposta.")
    elif n < 30:
        print(f"amostra: {n} posts dá indício, não regra (com 30 dá pra ver padrão).")

    faltou = []
    for k, nome in (("views", "views"), ("alcance", "contas alcançadas"),
                    ("fora", "% de quem não segue"), ("ret3", "retenção aos 3 s"),
                    ("tempo", "tempo médio assistido"), ("envios", "compartilhamentos"),
                    ("seguidores", "seguidores ganhos")):
        sem = sum(1 for p in posts if p[k] is None)
        if sem == n:
            faltou.append(f"{nome} (nenhum post)")
        elif sem:
            faltou.append(f"{nome} ({sem} de {n})")
    if faltou:
        print("sem dado: " + "; ".join(faltou) + ". Na tabela, escreva \"sem dado\", nunca traço.")

    por_mult = sorted([p for p in posts if p["mult"] is not None], key=lambda p: -p["mult"])
    com_taxa = [p for p in posts if p["env"] is not None or p["seg"] is not None]
    por_env = sorted(com_taxa, key=lambda p: -((p["env"] or 0) + (p["seg"] or 0)))

    # A conta de exemplo
    if mediana or por_env:
        print("\nA CONTA (mostre uma destas na resposta)")
    if mediana:
        k = len(vistos)
        if k % 2:
            print(f"  mediana: as {k} views em ordem, a do meio (a {k // 2 + 1}ª) é {inteiro(mediana)}")
        else:
            a, b = vistos[k // 2 - 1], vistos[k // 2]
            print(f"  mediana: as {k} views em ordem, o meio fica entre {inteiro(a)} e {inteiro(b)}: "
                  f"({inteiro(a)} + {inteiro(b)}) ÷ 2 = {inteiro(mediana)}")
    if por_mult:
        p = por_mult[0]
        print(f"  múltiplo = views ÷ mediana: {inteiro(p['views'])} ÷ {inteiro(mediana)} = "
              f"{mult(p['mult'])}  · {curto(p['nome'], 45)}")
    if por_env:
        p = por_env[0]
        if p["env"] is not None:
            print(f"  envio por alcance = envios ÷ alcance: {inteiro(p['envios'])} ÷ "
                  f"{inteiro(p['alcance'])} = {taxa(p['env'])}  · {curto(p['nome'], 45)}")
        if p["seg"] is not None:
            print(f"  seguidor por alcance = seguidores ÷ alcance: {inteiro(p['seguidores'])} ÷ "
                  f"{inteiro(p['alcance'])} = {taxa(p['seg'])}")
        if p["seg_fora"] is not None:
            print(f"  seguidor por quem chegou de fora: {inteiro(p['seguidores'])} ÷ "
                  f"({inteiro(p['alcance'])} × {br(p['fora'], 0)}%) = {inteiro(p['seguidores'])} ÷ "
                  f"{inteiro(p['n_fora'])} = {taxa(p['seg_fora'])}")

    def linha_mult(p, largura):
        partes = [f"{mult(p['mult']):>7}", curto(p["nome"], largura).ljust(largura),
                  f"{inteiro(p['views']):>7} views"]
        partes.append("de fora sem dado" if p["fora"] is None else f"{br(p['fora'], 0) + '%':>4} de fora")
        if p["ret3"] is not None:
            partes.append(f"retenção 3s {br(p['ret3'], 0)}%".ljust(17))
        else:
            partes.append("retenção sem dado")
        partes.append(contagem(p["envios"], "envios"))
        partes.append(contagem(p["seguidores"], "seguidores"))
        return "  ".join(partes)

    def linha_env(p, largura):
        partes = [f"{taxa(p['env']):>7} envio", f"{taxa(p['seg']):>7} seguidor",
                  curto(p["nome"], largura).ljust(largura),
                  f"{inteiro(p['views']):>7} views", f"{mult(p['mult']):>6}",
                  contagem(p["envios"], "envios"), contagem(p["seguidores"], "seguidores")]
        return "  ".join(partes)

    largura = min(40, max(len(p["nome"]) for p in posts))
    os_n = f"OS {top}" if top > 1 else "O"
    cima_mult = por_mult[:top]
    baixo_mult = list(reversed(por_mult[-top:])) if len(por_mult) > top else []
    cima_env = por_env[:top]
    baixo_env = por_env[-top:] if len(por_env) > top else []

    if cima_mult:
        print(f"\n{os_n} DE CIMA PELO MÚLTIPLO")
        for p in cima_mult:
            print("  " + linha_mult(p, largura))
    else:
        print("\nsem views: não dá pra calcular o múltiplo.")

    if cima_env:
        print(f"\n{os_n} DE CIMA POR ENVIO E SEGUIDOR POR ALCANCE  (pela soma dos dois)")
        for p in cima_env:
            print("  " + linha_env(p, largura))
    else:
        print("\nsem compartilhamentos, seguidores ou alcance: não dá pra ordenar por envio e "
              "seguidor. Peça esses números das estatísticas de cada post.")

    if baixo_mult:
        print(f"\n{os_n} DE BAIXO PELO MÚLTIPLO")
        for p in baixo_mult:
            print("  " + linha_mult(p, largura))

    if cima_mult and cima_env:
        ids_mult = {id(p) for p in cima_mult}
        ids_env = {id(p) for p in cima_env}
        so_mult = [p for p in cima_mult if id(p) not in ids_env]
        so_env = [p for p in cima_env if id(p) not in ids_mult]
        if so_mult or so_env:
            print("\nSÓ NUMA DAS DUAS LISTAS")
            for p in so_mult:
                print(f"  dá view e pouco envio e seguidor: {curto(p['nome'], 50)} "
                      f"({mult(p['mult'])}, {taxa(p['env'])} envio, {taxa(p['seg'])} seguidor)")
            for p in so_env:
                print(f"  dá envio e seguidor com menos view: {curto(p['nome'], 50)} "
                      f"({mult(p['mult'])}, {taxa(p['env'])} envio, {taxa(p['seg'])} seguidor)")

    com_fora = sorted([p for p in posts if p["seg_fora"] is not None], key=lambda p: -p["seg_fora"])
    if com_fora:
        print("\nSEGUIDOR POR QUEM CHEGOU DE FORA  (o perfil é o mesmo em todos os posts)")
        print(f"  mediana da conta: {taxa(mediana_de([p['seg_fora'] for p in com_fora]))}")
        for p in com_fora:
            conta = f"{inteiro(p['seguidores'])} de {inteiro(p['n_fora'])}"
            print(f"  {taxa(p['seg_fora']):>7}  {conta:<16}  {curto(p['nome'], 50)}")
        print("  Um post muito abaixo dos outros é problema do post. Perfil é quando quase todos ficam baixos.")
    elif any(p["seguidores"] is not None for p in posts):
        print("\nsem o % de quem não segue: não dá pra separar problema de perfil de problema do post.")

    def resumo(grupo):
        partes = []
        r3 = [p["ret3"] for p in grupo if p["ret3"] is not None]
        if r3:
            partes.append(f"retenção 3s {br(statistics.mean(r3), 0)}% ({len(r3)} com dado)")
        for k, nome, fmt in (("assistido", "assistido", lambda x: br(x, 0) + "%"),
                             ("fora", "de fora", lambda x: br(x, 0) + "%"),
                             ("env", "envio", taxa), ("seg", "seguidor", taxa)):
            m = media([p[k] for p in grupo])
            if m is not None:
                partes.append(f"{nome} {fmt(m)}")
        return " · ".join(partes) if partes else "sem dado"

    comparacao = []
    if cima_mult and baixo_mult:
        comparacao += [("pelo múltiplo, cima:        ", cima_mult), ("pelo múltiplo, baixo:       ", baixo_mult)]
    if cima_env and baixo_env:
        comparacao += [("por envio e seguidor, cima: ", cima_env), ("por envio e seguidor, baixo:", baixo_env)]
    if any(resumo(g) != "sem dado" for _, g in comparacao):
        print(f"\n{top} DE CIMA x {top} DE BAIXO  (médias)")
        for rotulo, g in comparacao:
            print(f"  {rotulo}  {resumo(g)}")

    saida_grupos = []

    def grupos(titulo, chave_de, ordem=None):
        caixas, rotulo = {}, {}
        for p in posts:
            k = chave_de(p)
            if k:
                caixas.setdefault(k.lower(), []).append(p)
                rotulo.setdefault(k.lower(), k)
        if len(caixas) < 2:
            return
        saida_grupos.append(f"  {titulo}")
        if ordem:
            itens = sorted(caixas.items(), key=lambda kv: ordem.index(kv[0]) if kv[0] in ordem else 99)
        else:
            itens = sorted(caixas.items(), key=lambda kv: -len(kv[1]))
        larg = min(28, max(14, max(len(v) for v in rotulo.values())))
        for k, grupo in itens:
            k = curto(rotulo[k], larg).ljust(larg)
            partes = [f"n={len(grupo)}"]
            m = mediana_de([p["mult"] for p in grupo])
            if m is not None:
                partes.append(f"múltiplo {mult(m)}")
            for chave, nome in (("env", "envio"), ("seg", "seguidor")):
                m = mediana_de([p[chave] for p in grupo])
                if m is not None:
                    partes.append(f"{nome} {taxa(m)}")
            m = mediana_de([p["ret3"] for p in grupo])
            if m is not None:
                partes.append(f"retenção 3s {br(m, 0)}%")
            m = mediana_de([p["assistido"] for p in grupo])
            if m is not None:
                partes.append(f"assistido {br(m, 0)}%")
            saida_grupos.append(f"    {k} " + "  ".join(partes))

    grupos("formato", lambda p: p["tipo"] or None)
    grupos("tamanho", faixa, ["menos de 15s", "15 a 30s", "30 a 60s", "mais de 60s"])
    grupos("fórmula", lambda p: p["formula"] or None)
    if any(p["data"] for p in posts):
        grupos("dia (olhe por último)", lambda p: DIAS[p["data"].weekday()] if p["data"] else None, DIAS)
    elif any(p["bruta"].get("data") for p in posts):
        saida_grupos.append("  dia: a data veio sem o ano, então não dá pra saber o dia da semana.")
    if saida_grupos:
        print("\nPOR GRUPO  (mediana de cada grupo; com n pequeno é pista, não prova)")
        print("\n".join(saida_grupos))
    return 0


if __name__ == "__main__":
    sys.exit(main())
