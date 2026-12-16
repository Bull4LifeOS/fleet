// Bench for piece feed: one JSON line {"piece": "feed", ...}.
// Measures (a) ms to serve one /snapshot over loopback HTTP on the REAL snapshot (median of 5 serves after a
// warm-up - a single sample is mostly jitter), and (b) server-side diff+emit throughput: N pre-written
// single-record edits pushed through load(). The loop still copies each pre-written file onto the watched path
// (that is how the server is driven in life), so the rate includes that copy + the re-read/parse of the real
// ~500-record snapshot per edit - stated, not hidden.
import { mkdtempSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { get } from 'node:http';
import { createFeedServer } from './server.mjs';

const real = JSON.parse(readFileSync(new URL('../../data/snapshot/world.json', import.meta.url), 'utf8'));
const dir = mkdtempSync(join(tmpdir(), 'feed-bench-'));
const path = join(dir, 'world.json');
writeFileSync(path, JSON.stringify(real));

const EDITS = 200;
const files = [];
for (let i = 1; i <= EDITS; i++) {
  const edited = structuredClone(real);
  edited.meters[0].why = `bench edit ${i}`;
  const f = join(dir, `edit-${i}.json`);
  writeFileSync(f, JSON.stringify(edited));
  files.push(f);
}

const serveOnce = (port) => new Promise((resolve, reject) => {
  const t0 = performance.now();
  get({ host: '127.0.0.1', port, path: '/snapshot' }, (res) => {
    res.resume();
    res.on('end', () => resolve(performance.now() - t0));
  }).on('error', reject);
});

const feed = await createFeedServer({ snapshotPath: path, pollMs: 60000 });
try {
  await serveOnce(feed.port); // warm-up: JIT/connection path, not the measure
  const samples = [];
  for (let i = 0; i < 5; i++) samples.push(await serveOnce(feed.port));
  samples.sort((a, b) => a - b);
  const snapshotMs = samples[Math.floor(samples.length / 2)]; // median serve

  const start = performance.now();
  for (const f of files) {
    writeFileSync(path, readFileSync(f, 'utf8'));
    await feed.emitNow();
  }
  const elapsed = (performance.now() - start) / 1000;
  const emitted = feed.seq;
  if (emitted !== EDITS) throw new Error(`bench broken: ${emitted} of ${EDITS} edits emitted - the rate would lie`);
  console.log(JSON.stringify({
    piece: 'feed',
    snapshot_ms: Math.round(snapshotMs * 100) / 100,
    edits: EDITS,
    deltas_emitted: emitted,
    deltas_per_second: Math.round((emitted / elapsed) * 100) / 100,
    elapsed_s: Math.round(elapsed * 1000) / 1000,
  }));
} finally {
  await feed.close();
}
