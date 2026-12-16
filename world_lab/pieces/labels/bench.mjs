import { MAX_LABELS, rankLabels } from './labels.mjs';
import { firesFrom } from '../../src/feed/contract.js';
import { readFileSync } from 'node:fs';

// bench: rank 500 candidates (a 25x20 grid, tiers rotating fire/working/ready/rest) and report the
// median milliseconds per rank. Guard: refuses to print a rate unless all 500 were ranked and the
// cap held at exactly MAX_LABELS - the number is never measured on a shrunk workload.
// Prints ONE JSON line: {"piece":"labels","candidates":500,"labels":40,"rank_ms":...}
const TIERS = ['fire', 'working', 'ready', 'rest'];
const candidates = [];
for (let i = 0; i < 500; i += 1) {
  candidates.push({
    id: `c${i}`,
    text: `label ${i}`,
    tier: TIERS[i % 4],
    level: i % 8 === 0 ? 'RED' : i % 8 === 4 ? 'AMBER' : null,
    score: (i * 7) % 13,
    x: (i % 25) * 110,
    y: Math.floor(i / 25) * 30,
    w: 96,
    h: 22,
  });
}

function median(xs) {
  const s = [...xs].sort((a, b) => a - b);
  return s[Math.floor(s.length / 2)];
}

for (let i = 0; i < 20; i += 1) rankLabels(candidates); // warmup
const samples = [];
for (let r = 0; r < 9; r += 1) {
  const t0 = performance.now();
  const ranked = rankLabels(candidates);
  samples.push(performance.now() - t0);
  if (ranked.length > MAX_LABELS) throw new Error(`guard: ranked ${ranked.length} labels, cap is ${MAX_LABELS}`);
}
const rankMs = median(samples);
const ranked = rankLabels(candidates);
if (candidates.length !== 500) throw new Error(`guard: workload shrank to ${candidates.length} candidates`);
if (ranked.length !== MAX_LABELS) throw new Error(`guard: expected ${MAX_LABELS} labels, got ${ranked.length}`);
if (!(rankMs < 2)) throw new Error(`guard: median rank ${rankMs} ms is not under 2 ms`);

const snapshot = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
console.log(JSON.stringify({
  piece: 'labels',
  candidates: 500,
  labels: ranked.length,
  rank_ms: Math.round(rankMs * 1000) / 1000,
  max_labels: MAX_LABELS,
  snapshot_units: snapshot.units.length,
  snapshot_fires: firesFrom(snapshot).length,
}));
