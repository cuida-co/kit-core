#!/usr/bin/env node
// Renderiza o plano em MP4.
// Uso: node scripts/render.mjs --plan plan.json --out video.mp4 [--public pasta-das-midias] [--frame N]
//   --frame N renderiza só um still (PNG) do quadro N, pra conferir antes do vídeo inteiro.
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "..");
const arg = (k, d) => {
  const i = process.argv.indexOf(`--${k}`);
  return i > -1 ? process.argv[i + 1] : d;
};
const planArg = arg("plan");
if (!planArg) {
  console.error("Uso: node scripts/render.mjs --plan plan.json --out video.mp4 [--public pasta] [--frame N]");
  process.exit(2);
}
const planPath = path.resolve(planArg);
const plan = JSON.parse(fs.readFileSync(planPath, "utf8"));
const publicDir = path.resolve(arg("public", path.dirname(planPath)));
const frame = arg("frame");
const out = path.resolve(arg("out", planPath.replace(/\.json$/, frame ? ".png" : ".mp4")));

// confere as mídias antes de gastar render
const faltando = [plan.audio, ...plan.scenes.map((s) => s.media)]
  .filter(Boolean)
  .filter((f) => !fs.existsSync(path.join(publicDir, f)));
if (faltando.length) {
  console.error(`Faltam arquivos em ${publicDir}:\n- ${faltando.join("\n- ")}`);
  process.exit(1);
}

const propsFile = path.join(fs.mkdtempSync(path.join(os.tmpdir(), "core-motion-")), "props.json");
fs.writeFileSync(propsFile, JSON.stringify({ plan }));

const bin = path.join(root, "node_modules", ".bin", "remotion");
if (!fs.existsSync(bin)) {
  console.error("Dependências não instaladas. Rode: npm install (dentro de Human Motion/pipeline)");
  process.exit(1);
}
const args = frame
  ? ["still", "src/index.ts", "Motion", out, `--frame=${frame}`]
  : ["render", "src/index.ts", "Motion", out, "--codec=h264"];
args.push(`--props=${propsFile}`, `--public-dir=${publicDir}`);
const r = spawnSync(bin, args, { cwd: root, stdio: "inherit" });
if (r.status === 0) console.log(`\nPronto: ${out}`);
process.exit(r.status ?? 1);
