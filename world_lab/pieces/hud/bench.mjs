// bench.mjs: (a) format every meter, machine and quest of the real snapshot 200 times (the text layer),
// and (b) server-render the Hud.svelte panel for every region repeatedly, timing the render.
// Prints ONE JSON line: {"piece":"hud","lines":N,"ms":..,"regions":10,"server_render_ms_per_region":..,
//   "compile_ms":..,"warnings":0,"renders":200}
// Run: node pieces/hud/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { meterLine, machineLine, questLine } from './format.js';
import { compileHudSource, renderAllHudRegions } from './server.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
// Fixed reference clock (the snapshot's own cut time) so ages are stable run to run.
const nowIso = snap.at;
const REPS = 200;

const t0 = performance.now();
let lines = 0;
for (let r = 0; r < REPS; r += 1) {
  for (const m of snap.meters) { meterLine(snap, m.id, nowIso); lines += 1; }
  for (const m of snap.machines) { machineLine(snap, m.id, nowIso); lines += 1; }
  for (const q of snap.quests) { questLine(snap, q.id, nowIso); lines += 1; }
}
const ms = Math.round(performance.now() - t0);

// Server render: compile once (timed, warnings counted), then render all regions RENDER_REPS times.
// The bench refuses to print a rate for a panel that did not render every region with its name.
const RENDER_REPS = 20;
const tc0 = performance.now();
const compiled = compileHudSource();
const compileMs = performance.now() - tc0;
if (compiled.warnings.length > 0) {
  throw new Error(`Hud.svelte compiled with warnings: ${compiled.warnings.map((w) => w.code).join(', ')}`);
}
const tr0 = performance.now();
let renders = 0;
let regions = 0;
for (let r = 0; r < RENDER_REPS; r += 1) {
  const rendered = await renderAllHudRegions(snap, nowIso);
  regions = rendered.length;
  for (const { regionId, body } of rendered) {
    const region = snap.regions.find((x) => x.id === regionId);
    if (!body.includes(region.name)) throw new Error(`rendered panel for ${regionId} lacks its region name`);
    for (const tail of ['[src agent table,', '[src vitals,', '[src machines feed,', '[src board (open rows),']) {
      if (!body.includes(tail)) throw new Error(`rendered panel for ${regionId} lacks source tail ${tail}`);
    }
    renders += 1;
  }
}
const renderMsTotal = performance.now() - tr0;
const serverRenderMsPerRegion = Number((renderMsTotal / renders).toFixed(3));
const compileMsRounded = Number(compileMs.toFixed(3));

console.log(JSON.stringify({
  piece: 'hud',
  lines,
  ms,
  regions,
  server_render_ms_per_region: serverRenderMsPerRegion,
  compile_ms: compileMsRounded,
  warnings: compiled.warnings.length,
  renders,
}));
