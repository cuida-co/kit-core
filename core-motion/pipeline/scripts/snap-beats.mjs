#!/usr/bin/env node
// Beat-matching: encaixa os cortes das cenas na grade de batidas de um BPM.
// Uso: node scripts/snap-beats.mjs --plan plan.json --bpm 120 [--div 1] [--out plan.snapped.json]
//   --div 1 = corta na batida, 2 = na meia batida, 0.5 = a cada 2 batidas.
import fs from "node:fs";
import path from "node:path";

const arg = (k, d) => {
  const i = process.argv.indexOf(`--${k}`);
  return i > -1 ? process.argv[i + 1] : d;
};
const planPath = arg("plan");
if (!planPath) {
  console.error("Uso: node scripts/snap-beats.mjs --plan plan.json --bpm 120 [--div 1] [--out saida.json]");
  process.exit(2);
}
const plan = JSON.parse(fs.readFileSync(planPath, "utf8"));
const bpm = Number(arg("bpm", plan.bpm));
const div = Number(arg("div", 1));
if (!bpm || bpm < 40 || bpm > 240) {
  console.error("Passe --bpm entre 40 e 240 (ou ponha bpm no plano).");
  process.exit(2);
}
const grid = 60 / bpm / div; // segundos por passo da grade
const snap = (t) => Math.max(grid, Math.round(t / grid) * grid);

let t = 0;
let prev = 0;
const report = [];
for (const s of plan.scenes) {
  t += s.dur;
  let edge = snap(t);
  if (edge <= prev) edge = prev + grid; // nenhuma cena some
  const nova = Number((edge - prev).toFixed(4));
  report.push(`${s.id}: ${s.dur.toFixed(2)}s -> ${nova.toFixed(2)}s (corte em ${edge.toFixed(2)}s)`);
  s.dur = nova;
  prev = edge;
  t = edge; // evita acumular erro
}
plan.bpm = bpm;
const out = arg("out", planPath.replace(/\.json$/, ".snapped.json"));
fs.writeFileSync(out, JSON.stringify(plan, null, 2));
console.log(`Grade: ${bpm} BPM, passo de ${grid.toFixed(3)}s`);
console.log(report.join("\n"));
console.log(`Gravado: ${path.resolve(out)}`);
