// Bench for piece scene-presets: one JSON line {"piece": "scene-presets", ...}.
//
// Measured on the real snapshot (regions from the layout piece):
// 1. presets_stored: one region preset per snapshot region (10), each built through
//    createPresetForRegion over the real layout rects.
// 2. ms_per_save_apply_cycle: one cycle is a store save (atomic overwrite of an existing name)
//    plus a pure applyPreset landing from a fixed different camera state, timed over at least
//    MIN_MS after a warmup round.
// 3. invalid_plants_refused: invalid preset plants (unknown region, zoom/polar/azimuth out of
//    bounds, unknown/missing layer, label budget out of range, malformed scrub), each required
//    to be refused with its field named.
//
// Guards, all before any number prints (the bench throws `bench broken:` instead): the stored
// presets survive a store serialise/load round-trip byte-identically; every preset applied from
// a different camera state lands exactly on its stored camera; and every refused apply against
// a counting host env (groups + label-budget hook) fires no adapter and changes no group.
// A rate on a broken workload never prints.
//
// Run: node pieces/scene-presets/bench.mjs   (from world_lab/)
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import {
  applyPreset,
  createPresetForRegion,
  createPresetStore,
} from './scene-presets.mjs';
import { createCameraState } from '../camera/camera.mjs';
import { layout } from '../layout/layout.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const laid = layout(snap);
if (laid.regions.length !== 10) throw new Error(`bench broken: expected 10 regions, got ${laid.regions.length}`);

const MIN_MS = 250;
const round3 = (x) => Math.round(x * 1000) / 1000;
const clone = (v) => JSON.parse(JSON.stringify(v));
const sameCamera = (a, b) => a.target.x === b.target.x && a.target.y === b.target.y && a.target.z === b.target.z
  && a.azimuth === b.azimuth && a.polar === b.polar && a.radius === b.radius;

// One preset per real region, deliberately varied so the round-trip guard covers the scrub
// shapes (live / timed / none), label budgets and layer sets.
const presets = laid.regions.map((rect, i) => createPresetForRegion(`region-${rect.id.toLowerCase()}`, rect.id, laid.regions, {
  azimuth: 0.15 * i - 0.6,
  polar: 0.5 + 0.07 * i,
  layers: { regions: true, units: i % 3 !== 0, fires: i % 2 === 0, quests: true },
  labels: { max: i * 4 },
  scrub: i % 3 === 0 ? { live: true, tMs: null }
    : i % 3 === 1 ? { live: false, tMs: Date.parse(snap.at) - i * 60000 }
      : null,
}));

const store = createPresetStore();
for (const p of presets) store.save(p);
if (store.size !== presets.length) throw new Error(`bench broken: stored ${store.size}, expected ${presets.length}`);

// Guard: serialise/load round-trips every preset exactly.
const restored = createPresetStore();
restored.load(store.serialize());
for (const p of presets) {
  if (JSON.stringify(restored.get(p.name)) !== JSON.stringify(p)) {
    throw new Error(`bench broken: preset ${p.name} changed across serialise/load`);
  }
}

// Guard: applying from a different camera state lands exactly on the stored camera.
const startState = createCameraState({ target: { x: 9999, y: 3, z: -9999 }, azimuth: -2.8, polar: 0.2, radius: 9000 });
for (const p of presets) {
  const resolved = applyPreset(p, { currentState: startState });
  if (!sameCamera(resolved.camera, p.camera)) {
    throw new Error(`bench broken: preset ${p.name} did not land exactly on its stored camera`);
  }
}

// Invalid plants: each must be refused with its field named, and a refused apply against a
// counting host env must fire nothing and change nothing.
const plants = [
  ['unknown region', (p) => { p.region = 'R99'; }, /region/],
  ['zoom above max', (p) => { p.camera.radius = 10001; }, /camera\.radius/],
  ['zoom below min', (p) => { p.camera.radius = 0.5; }, /camera\.radius/],
  ['polar out of bounds', (p) => { p.camera.polar = 1.41; }, /camera\.polar/],
  ['azimuth unwrapped', (p) => { p.camera.azimuth = Math.PI; }, /camera\.azimuth/],
  ['target coord not a number', (p) => { p.camera.target.x = 'centre'; }, /camera\.target\.x/],
  ['unknown layer', (p) => { p.layers.weather = true; }, /layers\.weather/],
  ['missing layer', (p) => { delete p.layers.fires; }, /layers\.fires/],
  ['label budget above cap', (p) => { p.labels.max = 41; }, /labels\.max/],
  ['label budget fractional', (p) => { p.labels.max = 2.5; }, /labels\.max/],
  ['scrub live with tMs', (p) => { p.scrub = { live: true, tMs: 5 }; }, /scrub\.tMs/],
  ['scrub negative tMs', (p) => { p.scrub = { live: false, tMs: -5 }; }, /scrub\.tMs/],
];

let refused = 0;
for (const [label, mutate, fieldRe] of plants) {
  const data = clone(presets[0]);
  mutate(data);
  let fired = 0;
  const groups = {
    regions: { visible: true }, units: { visible: true }, fires: { visible: false }, quests: { visible: false },
  };
  const groupsBefore = clone(groups);
  try {
    applyPreset(data, { groups, setLabelBudget: () => { fired += 1; } });
  } catch (err) {
    if (!fieldRe.test(err.message)) {
      throw new Error(`bench broken: plant ${label} refused without naming its field (${err.message})`);
    }
    refused += 1;
    if (fired !== 0 || JSON.stringify(groups) !== JSON.stringify(groupsBefore)) {
      throw new Error(`bench broken: plant ${label} partially applied before refusing`);
    }
    continue;
  }
  throw new Error(`bench broken: plant ${label} was not refused`);
}
if (refused !== plants.length) throw new Error(`bench broken: refused ${refused} of ${plants.length} plants`);

// Timed cycles: save (overwrite) + apply from the fixed start state.
function cycle(i) {
  const p = presets[i % presets.length];
  store.save(p);
  applyPreset(p, { currentState: startState });
}
for (let i = 0; i < presets.length; i++) cycle(i); // warmup, results discarded
let cycles = 0;
const t0 = performance.now();
let elapsed = 0;
while (elapsed < MIN_MS) {
  cycle(cycles);
  cycles += 1;
  elapsed = performance.now() - t0;
}

console.log(JSON.stringify({
  piece: 'scene-presets',
  presets_stored: store.size,
  regions: laid.regions.length,
  units: snap.units.length,
  invalid_plants_refused: refused,
  cycles,
  ms_per_save_apply_cycle: round3(elapsed / cycles),
}));
