// Bench for piece minimap-viewport: one JSON line {"piece": "minimap-viewport", ...}.
//
// Measured on deterministic camera presets (targets on a grid over the scene,
// radii and polars spanning the camera limits, azimuths spread around the
// circle — no random numbers, so the counts are exact and the timings are
// reproducible up to machine load):
//
// 1. presets_projected: every preset projected with cameraToMinimapRect, timed
//    over at least MIN_MS after a warmup round.
// 2. nearest_lookups: nearestPreset over repeated queries (each query is one
//    preset's own rect plus far misses), timed the same way.
// 3. ms_per_1000_projections: projection time per 1,000 camera->rect projections.
//
// Guards, all before any number prints (the bench throws `bench broken:`
// instead): every rect is finite, inside the canvas, with non-negative sizes;
// nearestPreset of a preset's own rect returns that preset at distance 0
// (round-trip identity); a far-outside query returns null with the nearest
// distance. A rate on a broken workload never prints.
//
// Run: node pieces/minimap-viewport/bench.mjs   (from world_lab/)
import { performance } from 'node:perf_hooks';
import { makeProjection } from '../minimap/minimap.mjs';
import {
  cameraToMinimapRect,
  nearestPreset,
  DEFAULT_TOLERANCE_PX,
} from './minimap-viewport.mjs';

const BOUNDS = { minX: -120, maxX: 120, minZ: -80, maxZ: 80 };
const SIZE = { width: 240, height: 160 };
const projection = makeProjection(BOUNDS, SIZE);

const PRESET_COUNT = 400;
const QUERY_COUNT = 3000;
const MIN_MS = 250;
const round3 = (x) => Math.round(x * 1000) / 1000;

// Deterministic presets: targets on a grid over the scene, radii and polars
// spanning the camera limits, azimuths spread around the circle.
const presets = [];
const cols = 20;
const rows = Math.ceil(PRESET_COUNT / cols);
for (let i = 0; i < PRESET_COUNT; i += 1) {
  const cx = BOUNDS.minX + ((i % cols) + 0.5) * (BOUNDS.maxX - BOUNDS.minX) / cols;
  const cz = BOUNDS.minZ + ((Math.floor(i / cols)) + 0.5) * (BOUNDS.maxZ - BOUNDS.minZ) / rows;
  presets.push({
    name: `preset-${i}`,
    camera: {
      target: { x: cx, y: 0, z: cz },
      azimuth: (i * 2.3) % (2 * Math.PI) - Math.PI,
      polar: 0.2 + (i % 7) * 0.18,
      radius: 8 + (i % 15) * 12,
    },
  });
}

// --- guards ------------------------------------------------------------------

// Every rect is finite, inside the canvas, with non-negative sizes.
for (const p of presets) {
  const r = cameraToMinimapRect(p.camera, projection);
  if (!Number.isFinite(r.x) || !Number.isFinite(r.y) || !Number.isFinite(r.w) || !Number.isFinite(r.h)) {
    throw new Error('bench broken: non-finite rect');
  }
  if (r.w < 0 || r.h < 0) throw new Error('bench broken: negative size');
  if (r.x < 0 || r.y < 0 || r.x + r.w > SIZE.width || r.y + r.h > SIZE.height) {
    throw new Error('bench broken: rect outside canvas');
  }
}

// Round-trip identity: nearestPreset of a preset's own rect returns some
// preset whose rect is identical (distance 0). Distinct presets may clamp to
// the same edge rect, so ties resolve to the first in array order.
for (const p of presets) {
  const r = cameraToMinimapRect(p.camera, projection);
  const found = nearestPreset(r, presets, { projection });
  if (found.distance !== 0 || found.rect === null
    || found.rect.x !== r.x || found.rect.y !== r.y || found.rect.w !== r.w || found.rect.h !== r.h) {
    throw new Error(`bench broken: round-trip failed for ${p.name} (distance ${found.distance})`);
  }
}

// Far outside tolerance: null plus the nearest distance, never a guessed preset.
const far = { x: -999, y: -999, w: 4, h: 4 };
const none = nearestPreset(far, presets, { projection });
if (none.preset !== null || none.distance === null || none.rect === null) {
  throw new Error('bench broken: far query must return null with the nearest distance');
}

// --- timing ------------------------------------------------------------------

function timeProjection() {
  let n = 0;
  const t0 = performance.now();
  let elapsed = 0;
  do {
    for (const p of presets) {
      cameraToMinimapRect(p.camera, projection);
      n += 1;
    }
    elapsed = performance.now() - t0;
  } while (elapsed < MIN_MS);
  return { n, elapsed };
}

function timeLookup() {
  let n = 0;
  const t0 = performance.now();
  let elapsed = 0;
  do {
    for (let q = 0; q < QUERY_COUNT; q += 1) {
      const p = presets[(q * 37) % presets.length];
      nearestPreset(cameraToMinimapRect(p.camera, projection), presets, { projection });
      n += 1;
    }
    elapsed = performance.now() - t0;
  } while (elapsed < MIN_MS);
  return { n, elapsed };
}

// Warmup (results discarded), then measure.
timeProjection();
timeLookup();

const proj = timeProjection();
const look = timeLookup();

console.log(JSON.stringify({
  piece: 'minimap-viewport',
  bounds: BOUNDS,
  size: SIZE,
  tolerance_px: DEFAULT_TOLERANCE_PX,
  presets: presets.length,
  presets_projected: proj.n,
  nearest_lookups: look.n,
  ms_per_1000_projections: round3(proj.elapsed / proj.n * 1000),
  ms_per_1000_nearest_lookups: round3(look.elapsed / look.n * 1000),
}));
