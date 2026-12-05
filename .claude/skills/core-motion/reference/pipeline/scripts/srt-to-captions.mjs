#!/usr/bin/env node
// SRT -> legendas por palavra (ms). Distribui o tempo de cada bloco pelo tamanho das palavras.
// Uso: node scripts/srt-to-captions.mjs --srt fala.srt [--plan plan.json] [--out captions.json]
//   Com --plan, grava as legendas dentro do plano (campo captions) e salva em --out.
import fs from "node:fs";
import path from "node:path";

const arg = (k, d) => {
  const i = process.argv.indexOf(`--${k}`);
  return i > -1 ? process.argv[i + 1] : d;
};
const srtPath = arg("srt");
if (!srtPath) {
  console.error("Uso: node scripts/srt-to-captions.mjs --srt fala.srt [--plan plan.json] [--out saida.json]");
  process.exit(2);
}

const toMs = (h, m, s, ms) => ((+h * 60 + +m) * 60 + +s) * 1000 + +ms;
const raw = fs.readFileSync(srtPath, "utf8").replace(/\r/g, "");
const re = /(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)\s*\n([\s\S]*?)(?=\n\n|\n*$)/g;

const captions = [];
let m;
let cue = 0;
while ((m = re.exec(raw))) {
  cue += 1;
  const start = toMs(m[1], m[2], m[3], m[4].padEnd(3, "0").slice(0, 3));
  const end = toMs(m[5], m[6], m[7], m[8].padEnd(3, "0").slice(0, 3));
  const words = m[9].replace(/<[^>]+>/g, "").split(/\s+/).filter(Boolean);
  if (!words.length || end <= start) continue;
  const total = words.reduce((n, w) => n + w.length + 1, 0);
  let at = start;
  for (const w of words) {
    const d = ((w.length + 1) / total) * (end - start);
    captions.push({ text: w, startMs: Math.round(at), endMs: Math.round(at + d), cue });
    at += d;
  }
}
if (!captions.length) {
  console.error("Nenhum bloco de legenda encontrado. O arquivo é um .srt válido?");
  process.exit(1);
}

const planPath = arg("plan");
let result = captions;
if (planPath) {
  const plan = JSON.parse(fs.readFileSync(planPath, "utf8"));
  plan.captions = captions;
  result = plan;
}
const out = arg("out", planPath ? planPath.replace(/\.json$/, ".captions.json") : srtPath.replace(/\.srt$/i, ".captions.json"));
fs.writeFileSync(out, JSON.stringify(result, null, 2));
console.log(`${captions.length} palavras de ${(captions.at(-1).endMs / 1000).toFixed(1)}s. Gravado: ${path.resolve(out)}`);
