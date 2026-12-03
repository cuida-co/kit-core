#!/usr/bin/env python3
"""Render de imagem do core-images pelo Higgsfield CLI (Nano Banana 2).

Uso:
  python3 render_image.py check-cli
  python3 render_image.py render PROMPT.txt --aspect-ratio 4:5 --resolution 2k \
      --output-dir core-output/image/{run_id} [--reference ref.png ...] [--model nano_banana_2]

Funciona em Mac, Linux e Windows. Só usa a biblioteca padrão do Python.
Toda execução tem custo no Higgsfield: rode só depois do OK da pessoa.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

ASPECTS = {"auto", "1:1", "3:2", "2:3", "4:3", "3:4", "4:5", "5:4", "9:16", "16:9", "21:9"}
RESOLUTIONS = {"1k", "2k", "4k"}
UUID_RE = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", re.I)
URL_RE = re.compile(r"https?://[^\s\"'<>]+?\.(?:png|jpe?g|webp)(?:\?[^\s\"'<>]*)?", re.I)


def run(args: list[str], timeout: int) -> subprocess.CompletedProcess[str]:
    exe = shutil.which(args[0]) or args[0]
    return subprocess.run([exe, *args[1:]], text=True, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, timeout=timeout, check=False)


def check_cli() -> int:
    if not shutil.which("higgsfield"):
        print(json.dumps({"ok": False, "message": "Higgsfield CLI não encontrado. Instale com: npm install -g @higgsfield/cli"}, ensure_ascii=False))
        return 2
    status = run(["higgsfield", "account", "status"], timeout=60)
    if status.returncode != 0:
        print(json.dumps({"ok": False, "message": "Higgsfield CLI existe, mas precisa de login: higgsfield auth login"}, ensure_ascii=False))
        return 3
    print(json.dumps({"ok": True, "message": "Higgsfield conectado."}, ensure_ascii=False))
    return 0


def upload(path: Path) -> str:
    res = run(["higgsfield", "upload", "create", str(path)], timeout=300)
    m = UUID_RE.search(res.stdout)
    if not m:
        raise RuntimeError(f"upload de {path.name} não devolveu UUID: {res.stdout[:400]}")
    return m.group(0)


def render(a: argparse.Namespace) -> int:
    if a.aspect_ratio not in ASPECTS:
        print(f"ERRO: aspect ratio '{a.aspect_ratio}' inválido. Aceitos: {sorted(ASPECTS)}", file=sys.stderr)
        return 1
    if a.resolution not in RESOLUTIONS:
        print(f"ERRO: resolução '{a.resolution}' inválida. Aceitas: {sorted(RESOLUTIONS)}", file=sys.stderr)
        return 1
    prompt_p = Path(a.prompt_file).expanduser().resolve()
    if not prompt_p.is_file():
        print(f"ERRO: prompt não encontrado: {prompt_p}", file=sys.stderr)
        return 1
    rc = check_cli()
    if rc:
        return rc

    out_dir = Path(a.output_dir).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    prompt = prompt_p.read_text(encoding="utf-8").strip()

    refs = []
    for ref in a.reference or []:
        p = Path(ref).expanduser().resolve()
        if not p.is_file():
            print(f"ERRO: referência não encontrada: {p}", file=sys.stderr)
            return 1
        refs.append(upload(p))

    args = ["higgsfield", "generate", "create", a.model, "--prompt", prompt,
            "--aspect_ratio", a.aspect_ratio, "--resolution", a.resolution, "--json"]
    for r in refs:
        args += ["--image", r]
    create = run(args, timeout=300)
    job = UUID_RE.search(create.stdout)
    if not job:
        print(f"ERRO: o Higgsfield não devolveu job_id: {create.stdout[:800]}", file=sys.stderr)
        return 1
    wait = run(["higgsfield", "generate", "wait", job.group(0), "--timeout", "30m", "--json"], timeout=2100)
    log = create.stdout + "\n" + wait.stdout
    (out_dir / "higgsfield.log").write_text(log, encoding="utf-8")
    url = URL_RE.search(log)
    if not url:
        print(f"ERRO: o Higgsfield não devolveu URL de imagem. Log em {out_dir / 'higgsfield.log'}", file=sys.stderr)
        return 1

    ext = Path(url.group(0).split("?")[0]).suffix or ".png"
    existing = sorted(out_dir.glob(f"imagem-*{ext}"))
    out_path = out_dir / f"imagem-{len(existing) + 1:02d}{ext}"
    try:
        with urllib.request.urlopen(url.group(0), timeout=120) as resp:
            out_path.write_bytes(resp.read())
    except (urllib.error.HTTPError, urllib.error.URLError) as exc:
        print(f"ERRO ao baixar a imagem: {exc}. URL: {url.group(0)}", file=sys.stderr)
        return 1

    meta = {"modelo": a.model, "aspect_ratio": a.aspect_ratio, "resolucao": a.resolution,
            "prompt_file": str(prompt_p), "referencias": refs, "job_id": job.group(0),
            "url": url.group(0), "arquivo": str(out_path),
            "gerado_em": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
    (out_dir / "render.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"ok": True, "arquivo": str(out_path)}, ensure_ascii=False))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(prog="render_image.py", description="Render do core-images pelo Higgsfield CLI.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check-cli", help="confere se o Higgsfield CLI está instalado e logado")
    r = sub.add_parser("render", help="renderiza um prompt salvo")
    r.add_argument("prompt_file")
    r.add_argument("--aspect-ratio", default="4:5")
    r.add_argument("--resolution", default="2k")
    r.add_argument("--output-dir", required=True)
    r.add_argument("--reference", action="append")
    r.add_argument("--model", default="nano_banana_2")
    a = ap.parse_args()
    return check_cli() if a.cmd == "check-cli" else render(a)


if __name__ == "__main__":
    sys.exit(main())
