// Benchmark for fire-history piece: build curves for all fires from the real snapshot.
// Prints ONE JSON line with piece, fires curved, events read, no-reader count, and ms.
// No real journal exists (measured 2026-12-16), so all 24 fires show no-reader.
import { readFileSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { firesFrom } from '../../src/feed/contract.js';
import { buildFireCurves } from './fire-history.mjs';

const snap = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));

const t0 = performance.now();

// No journal on disk, so all fires are "no reader yet"
const result = buildFireCurves(firesFrom(snap), [], { at: snap.at });

const ms = performance.now() - t0;

console.log(JSON.stringify({
  piece: 'fire-history',
  fires_curved: result.curves.size,
  events_read: result.eventsRead,
  no_reader_count: result.noReaderCount,
  ms: Number(ms.toFixed(2)),
}));