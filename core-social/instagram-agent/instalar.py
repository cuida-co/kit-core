#!/usr/bin/env python3
"""Instalador do INSTAGRAM AGENT: as 13 skills do Instagram, em português, mais a porta de entrada
(instagram-agent), no Claude Code e no Codex.

Rode dentro desta pasta:   uv run --no-project python instalar.py
(ou python3 instalar.py no Mac e python instalar.py no Windows, se o Python já existir).
Não usa sudo, não pede senha e não baixa nada: as skills são texto e Python puro, sem
nenhuma dependência.

O que ele faz, nesta ordem:
  1. confere o Python (3.8 ou mais novo);
  2. acha o Claude Code (pasta .claude) e o Codex (pasta .codex) deste computador;
  3. se alguém já instalou a versão original em inglês (ig-reel, ig-caption...), guarda
     ela numa pasta de reserva, pra não ficarem duas versões brigando;
  4. instala as 13 skills ig-* e a instagram-agent nos dois apps (troca uma versão antiga nossa, se tiver);
  5. cria ~/.instagram-agent com o modelo do voz.md (sem mexer num que já esteja preenchido);
  6. testa as 7 ferramentas com textos de exemplo, já da pasta instalada;
  7. mostra um resumo com "ok" ou "falta" em cada item.
Pode rodar de novo quantas vezes precisar.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
HOME = Path.home()
DADOS = HOME / ".instagram-agent"
VERSAO = "1.0 (01/11/2026)"
SKILLS = ["instagram-agent", "ig-reels", "ig-virais", "ig-legenda", "ig-carrossel", "ig-stories", "ig-perfil",
          "ig-semana", "ig-humano", "ig-comentar", "ig-responder", "ig-direct",
          "ig-reaproveitar", "ig-auditoria"]
# A versão original em inglês usa estes nomes. Se estiver instalada, as duas disputam os mesmos pedidos.
INGLES = ["ig-reel", "ig-viral", "ig-caption", "ig-carousel", "ig-story", "ig-profile", "ig-plan",
          "ig-human", "ig-comment", "ig-reply", "ig-dm", "ig-repurpose", "ig-audit"]

for _fluxo in (sys.stdout, sys.stderr):
    try:
        _fluxo.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def diga(msg: str = "") -> None:
    print(msg, flush=True)


def apps() -> list[tuple[Path, str]]:
    """(pasta de skills, nome do app) de cada app instalado: Claude Code e Codex."""
    claude = Path(os.environ["CLAUDE_CONFIG_DIR"]).expanduser() if os.environ.get("CLAUDE_CONFIG_DIR") else HOME / ".claude"
    codex = Path(os.environ["CODEX_HOME"]).expanduser() if os.environ.get("CODEX_HOME") else HOME / ".codex"
    return [(base / "skills", nome) for base, nome in ((claude, "Claude Code"), (codex, "Codex")) if base.is_dir()]


def guardar_ingles() -> tuple[bool, str]:
    """Move (não apaga) a versão em inglês, se existir, pra ~/.instagram-agent/reserva-ingles."""
    movidas = []
    for dest, nome in apps():
        for skill in INGLES:
            pasta = dest / skill
            md = pasta / "SKILL.md"
            if not md.is_file():
                continue
            cabeca = md.read_text(encoding="utf-8", errors="replace")[:400]
            if f"name: {skill}" not in cabeca:
                continue                         # outra skill com o mesmo nome: não é nossa, não mexe
            reserva = DADOS / "reserva-ingles" / nome.replace(" ", "-") / skill
            if reserva.exists():
                reserva = reserva.with_name(f"{skill}-{int(time.time())}")
            reserva.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(pasta), str(reserva))
            movidas.append(f"{skill} ({nome})")
    if not movidas:
        return True, "nenhuma versão em inglês instalada"
    return True, f"guardei {len(movidas)} skill(s) em inglês em {DADOS / 'reserva-ingles'}"


def instalar_skills() -> tuple[bool, str]:
    faltando = [s for s in SKILLS if not (AQUI / "skills" / s / "SKILL.md").is_file()]
    if faltando:
        return False, f"o pacote veio incompleto (faltam {', '.join(faltando)}): baixe o zip de novo"
    feitos = []
    for dest, nome in apps():
        try:
            dest.mkdir(parents=True, exist_ok=True)
            for skill in SKILLS:
                alvo = dest / skill
                if alvo.exists():
                    shutil.rmtree(alvo)
                shutil.copytree(AQUI / "skills" / skill, alvo,
                                ignore=shutil.ignore_patterns("__pycache__", ".DS_Store", "*.pyc"))
                (alvo / ".versao").write_text(f"INSTAGRAM AGENT {VERSAO}\n", encoding="utf-8")
        except PermissionError:
            return False, (f"sem permissão pra gravar em {dest}. No Codex do Windows, troque o modo de "
                           "permissão pra Acesso total (Full access) e rode de novo")
        feitos.append(nome)
    return True, f"{len(SKILLS)} skills no " + " e no ".join(feitos)


def preparar_dados() -> tuple[bool, str]:
    try:
        DADOS.mkdir(parents=True, exist_ok=True)
        voz = DADOS / "voz.md"
        if voz.exists():
            return True, f"{DADOS} pronta (o voz.md que já existia ficou como estava)"
        shutil.copyfile(AQUI / "modelos" / "voz.md", voz)
        return True, f"{DADOS} pronta, com o modelo do voz.md"
    except OSError as e:
        return False, f"não consegui criar {DADOS}: {e}"


EXEMPLOS = {
    "ganchos.txt": "Ninguém te conta que os seus primeiros 30 Reels são pra flopar.\n"
                   "Fala galera, hoje eu vou mostrar pra vocês como crescer no Instagram\n",
    "roteiro.txt": "Perdi R$ 18 mil por causa de uma cláusula que eu esqueci.\n"
                   "Seção 4. Pagamento na entrega, não na aprovação.\n"
                   "Essa troca de uma palavra vale R$ 18 mil pra mim.\n",
    "legenda.txt": "Eu editava cada Reels na mão e levava 3 horas. Hoje a IA faz em 10 minutos.\n\n"
                   "Comenta EDITAR que eu te mando o passo a passo.\n\n#edicaodevideo #reels\n",
    "rascunho.txt": "Vale ressaltar que, no mundo atual, a edição de vídeo desempenha um papel "
                    "fundamental na sua jornada — e não é só uma tendência, é uma virada de chave.\n",
    "metricas.tsv": "data\ttipo\ttema\tviews\tcontas alcançadas\tcompartilhamentos\tseguidores ganhos\n"
                    "22/09\tReels\tA conta do pote\t4.080\t2.900\t90\t96\n"
                    "29/09\tReels\tTrend da música\t60.400\t37.101\t11\t14\n"
                    "01/10\tReels\tErrei o ponto\t9.800\t7.200\t62\t28\n",
    "virais.tsv": "conta\tseguidores\tmediana\tviews\tgancho\n"
                  "@conta_a\t48 mil\t10,7 mil\t412 mil\tninguém te conta que os seus primeiros 30 Reels são pra flopar\n"
                  "@conta_b\t1,2 mi\t900 mil\t1,2 mi\tneste vídeo eu vou mostrar a minha rotina da manhã\n",
}


def testar() -> tuple[bool, str]:
    destinos = apps()
    if not destinos:
        return False, "as skills não ficaram instaladas"
    base = destinos[0][0]
    pasta = Path(tempfile.mkdtemp(prefix="instagram_agent_teste_"))
    for nome, texto in EXEMPLOS.items():
        (pasta / nome).write_text(texto, encoding="utf-8")
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    testes = [
        ("nota do gancho", base / "ig-reels" / "hookscore.py", [pasta / "ganchos.txt"], "RANKING DOS GANCHOS"),
        ("mapa de tempo", base / "ig-reels" / "beats.py", [pasta / "roteiro.txt", "--alvo", "30"], "MAPA DE TEMPO"),
        ("legenda", base / "ig-legenda" / "caption.py", [pasta / "legenda.txt"], "O QUE O FEED MOSTRA"),
        ("humanizador", base / "ig-humano" / "humanize.py", [pasta / "rascunho.txt"], "história"),
        ("cara de IA", base / "ig-humano" / "detect.py", [pasta / "rascunho.txt"], "NOTA HUMANA"),
        ("virais", base / "ig-virais" / "swipe.py", [pasta / "virais.tsv"], "Ninguém Te Conta"),
        ("contas da auditoria", base / "ig-auditoria" / "contas.py", [pasta / "metricas.tsv"], "A CONTA"),
    ]
    falhas = []
    for nome, script, args, esperado in testes:
        r = subprocess.run([sys.executable, str(script)] + [str(a) for a in args], capture_output=True,
                           encoding="utf-8", errors="replace", env=env, timeout=60)
        saida = (r.stdout or "") + (r.stderr or "")
        if esperado not in saida or "Traceback" in saida:
            falhas.append(f"{nome}: {saida.strip()[-200:]}")
        elif nome == "humanizador" and ("—" in r.stdout or "vale ressaltar" in r.stdout.lower()):
            falhas.append("humanizador: o travessão ou o chavão continuaram no texto")
    shutil.rmtree(pasta, ignore_errors=True)
    if falhas:
        return False, "; ".join(falhas)
    return True, "as 7 ferramentas rodaram (gancho, tempo, legenda, humanizador, cara de IA, virais, contas da auditoria)"


def main() -> int:
    diga("INSTAGRAM AGENT · instalador")
    diga("")
    if sys.version_info < (3, 8):
        diga(f"Este Python é o {sys.version.split()[0]} e precisa ser o 3.8 ou mais novo.")
        diga("Rode com o uv: uv run --no-project python instalar.py")
        return 2
    if not apps():
        diga("Não achei o Claude Code (pasta .claude) nem o Codex (pasta .codex) neste computador.")
        diga("Abra o Claude Code ou o Codex pelo menos uma vez e rode o instalador de novo.")
        return 2

    itens: list[tuple[str, bool, str]] = [("Python", True, sys.version.split()[0])]
    nomes = [nome for _, nome in apps()]
    for app in ("Claude Code", "Codex"):
        itens.append((app, True, "achei" if app in nomes else "não está neste computador (tudo bem)"))
    for nome, passo in (("Versão em inglês", guardar_ingles), ("Skills", instalar_skills),
                        ("Pasta de anotações", preparar_dados)):
        try:
            ok, nota = passo()
        except Exception as e:  # noqa: BLE001  (explicar em português em vez de despejar o erro)
            ok, nota = False, str(e)[-300:]
        itens.append((nome, ok, nota))
    if all(ok for _, ok, _ in itens):
        try:
            ok_t, nota_t = testar()
        except Exception as e:  # noqa: BLE001
            ok_t, nota_t = False, str(e)[-300:]
    else:
        ok_t, nota_t = False, "não rodei o teste porque faltou um item acima"
    itens.append(("Teste", ok_t, nota_t))

    diga("Resumo")
    for nome, ok, nota in itens:
        diga(f"  {'ok   ' if ok else 'falta'}  {nome}: {nota}")
    diga("")
    if all(ok for _, ok, _ in itens):
        diga("Tudo ok: terminou. As skills aparecem numa conversa NOVA.")
        return 0
    diga("Faltou alguma coisa. Leia a nota da linha com 'falta', resolva e rode de novo.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
